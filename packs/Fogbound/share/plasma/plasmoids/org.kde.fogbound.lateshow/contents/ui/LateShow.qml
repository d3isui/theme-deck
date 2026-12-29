import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// An old CRT set. The static on screen thickens with processor load (test-card bars when it's quiet), the channel is
// the hour, and underneath runs tonight's forecast: fog (memory), signal (graphics) and its tape (video memory).
Item {
    id: s
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#100e0a"
    property color muted: "#6e6446"
    property color accent: "#e8ba00"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Archivo Black"
    property date now: new Date()
    readonly property color yel: "#ffd600"
    readonly property color ink: "#100e0a"
    readonly property var bars: ["#e2e2e2", "#f0dc00", "#00d2e6", "#00c83c", "#e628c8", "#e61e28", "#1e3ce6"]
    implicitWidth: 420
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: s.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property real cpu: v(d.cpu)
    property int frame: 0
    Timer { interval: 120; running: s.visible && s.motion; repeat: true; onTriggered: { s.frame++; screen.requestPaint() } }
    function fogWord(m) { return m < 30 ? "CLEAR" : m < 60 ? "PATCHY FOG" : m < 85 ? "THICK FOG" : "PEA SOUP" }

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 8
        Rectangle {   // the set
            Layout.fillWidth: true; implicitHeight: 230; radius: 18
            color: "#2a2620"; border.color: s.ink; border.width: 3
            Canvas {
                id: screen
                x: 14; y: 14; width: parent.width - 96; height: parent.height - 28
                onPaint: {
                    var g = getContext("2d"); g.reset()
                    var W = width, H = height
                    g.save(); g.beginPath(); g.moveTo(14, 0); g.lineTo(W - 14, 0); g.quadraticCurveTo(W, 0, W, 14); g.lineTo(W, H - 14); g.quadraticCurveTo(W, H, W - 14, H)
                    g.lineTo(14, H); g.quadraticCurveTo(0, H, 0, H - 14); g.lineTo(0, 14); g.quadraticCurveTo(0, 0, 14, 0); g.closePath(); g.clip()
                    var bw = W / 7
                    for (var i = 0; i < 7; i++) { g.fillStyle = s.bars[i]; g.fillRect(i * bw, 0, bw + 1, H * 0.72) }
                    g.fillStyle = "#141414"; g.fillRect(0, H * 0.72, W, H * 0.28)
                    // static: more snow the busier the processor
                    var dots = Math.round(40 + s.cpu * 22), seed = s.frame * 7919
                    for (var k = 0; k < dots; k++) {
                        seed = (seed * 1103515245 + 12345) % 2147483648
                        var x = seed % W; seed = (seed * 1103515245 + 12345) % 2147483648
                        var y = seed % H; var c = (seed >> 8) % 255
                        g.fillStyle = "rgb(" + c + "," + c + "," + c + ")"; g.fillRect(x, y, 3, 2)
                    }
                    g.globalAlpha = 0.18 + s.cpu / 200; g.fillStyle = "#888"; g.fillRect(0, 0, W, H); g.globalAlpha = 1
                    g.restore()
                }
                Text { x: 12; y: parent.height - 30; text: "CH " + s.now.getHours(); color: s.yel; font.family: s.face; font.pixelSize: 18 }
                Text { anchors.right: parent.right; anchors.rightMargin: 12; y: parent.height - 30; text: Qt.formatTime(s.now, "hh:mm"); color: "white"; font.family: s.face; font.pixelSize: 18 }
            }
            Column {   // knobs and the speaker grille
                x: parent.width - 66; y: 20; spacing: 14
                Repeater { model: 2
                    Rectangle { width: 40; height: 40; radius: 20; color: s.yel; border.color: s.ink; border.width: 3
                        Rectangle { x: 18; y: 4; width: 4; height: 14; radius: 2; color: s.ink; rotation: index ? s.v(s.d.mem) * 2.7 : s.cpu * 2.7; transformOrigin: Item.Bottom } } }
                Repeater { model: 5; Rectangle { width: 40; height: 4; radius: 2; color: "#14120e" } }
            }
        }
        Text { text: "TONIGHT'S FORECAST"; color: s.text; font.family: s.face; font.pixelSize: 18 }
        GridLayout {
            Layout.fillWidth: true
            columns: 3; columnSpacing: 10; rowSpacing: 4
            Text { text: "FOG"; color: s.muted; font.family: s.face; font.pixelSize: 14 }
            Text { text: s.fogWord(s.v(s.d.mem)); color: s.text; font.family: s.face; font.pixelSize: 14; Layout.fillWidth: true }
            Text { text: P.pct(s.d.mem) + "%"; color: s.text; font.family: s.face; font.pixelSize: 14 }
            Text { text: "STATIC"; color: s.muted; font.family: s.face; font.pixelSize: 14 }
            Text { text: s.cpu < 20 ? "TEST CARD" : s.cpu < 60 ? "SNOWY" : "BLIZZARD"; color: s.text; font.family: s.face; font.pixelSize: 14 }
            Text { text: P.pct(s.d.cpu) + "%"; color: s.text; font.family: s.face; font.pixelSize: 14 }
            Text { visible: P.hasGpu(s.d); text: "SIGNAL"; color: s.muted; font.family: s.face; font.pixelSize: 14 }
            Text { visible: P.hasGpu(s.d); text: "GRAPHICS CARD"; color: s.text; font.family: s.face; font.pixelSize: 14 }
            Text { visible: P.hasGpu(s.d); text: P.pct(s.d.gpu) + "%"; color: s.text; font.family: s.face; font.pixelSize: 14 }
            Text { visible: P.hasGpu(s.d); text: "TAPE"; color: s.muted; font.family: s.face; font.pixelSize: 14 }
            Text { visible: P.hasGpu(s.d); text: "VIDEO MEMORY"; color: s.text; font.family: s.face; font.pixelSize: 14 }
            Text { visible: P.hasGpu(s.d); text: P.vram(s.d); color: s.text; font.family: s.face; font.pixelSize: 14 }
        }
    }
}
