import QtQuick
import "../code/parse.js" as P

// A village notice board. The time is carved into the sign across its top; four parchment notices are nailed to the
// planks, one each for processor, memory, graphics load and video memory used / total (disk and swap without a graphics
// card), written in Almendra, with a red wax seal on the most pressing. Now and then a notice lifts in the wind.
Item {
    id: b
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#2c2018"
    property color muted: "#786450"
    property color accent: "#a8221e"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Almendra"
    property date now: new Date()
    property int flutter: -1
    implicitWidth: 460
    implicitHeight: 436
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: b.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var notes: [
        { n: "Processor", f: v(d.cpu), s: P.pct(d.cpu) + "%", r: -3 },
        { n: "Memory", f: v(d.mem), s: P.pct(d.mem) + "%", r: 2 },
        gpu ? { n: "Graphics", f: v(d.gpu), s: P.pct(d.gpu) + "%", r: 3 } : { n: "Disk", f: v(d.disk), s: P.pct(d.disk) + "%", r: 3 },
        gpu ? { n: "Video memory", f: v(P.vramPct(d)), s: P.vram(d), r: -2 }
            : { n: "Swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1), r: -2 }
    ]
    readonly property int worst: { var w = 0; for (var i = 1; i < 4; i++) if (notes[i].f > notes[w].f) w = i; return w }

    Rectangle {   // the carved sign
        x: 40; y: 0; width: parent.width - 80; height: 86; radius: 6; color: "#6a4a2e"; border.color: "#3a2414"; border.width: 3
        Rectangle { anchors.fill: parent; anchors.margins: 6; radius: 3; color: "transparent"; border.color: "#8a6a44"; border.width: 1 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: -4; text: Qt.formatTime(b.now, "h:mm"); color: "#f0dcb0"; font.family: b.face; font.pixelSize: 60; font.weight: Font.Bold
               style: Text.Sunken; styleColor: "#2a1808" }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 60; text: Qt.formatDate(b.now, "dddd, d MMMM"); color: "#e0c898"; font.family: b.face; font.pixelSize: 14 }
    }
    Rectangle { x: 70; y: 86; width: 10; height: 16; color: "#3a2414" }
    Rectangle { x: parent.width - 80; y: 86; width: 10; height: 16; color: "#3a2414" }

    Rectangle {   // the planks
        id: board
        x: 0; y: 100; width: parent.width; height: 336; radius: 4; color: "#4a3422"; border.color: "#2a1c10"; border.width: 3; clip: true
        Repeater { model: 6; Rectangle { x: index * board.width / 6; y: 0; width: 2; height: board.height; color: "#2a1c10"; opacity: 0.8 } }
        Canvas {   // wood grain
            anchors.fill: parent
            onPaint: { var g = getContext("2d"); g.reset(); g.strokeStyle = "rgba(20,10,4,0.25)"; g.lineWidth = 1
                       for (var k = 0; k < 40; k++) { var x = (k * 37) % width, y0 = (k * 53) % height
                           g.beginPath(); g.moveTo(x, y0); g.bezierCurveTo(x + 6, y0 + 40, x - 6, y0 + 80, x + 3, y0 + 120); g.stroke() } }
        }
        Grid {
            x: 18; y: 18; columns: 2; columnSpacing: 22; rowSpacing: 18
            Repeater {
                model: b.notes
                Item {
                    width: (board.width - 58) / 2; height: 140
                    Rectangle {
                        id: paper
                        anchors.fill: parent; color: "#ecdcb8"; border.color: "#b89c70"; border.width: 1
                        rotation: modelData.r + (b.flutter === index ? 4 : 0); transformOrigin: Item.Top
                        Behavior on rotation { NumberAnimation { duration: 500; easing.type: Easing.OutElastic } }
                        Canvas { anchors.fill: parent   // a torn-ish lower edge and some foxing
                                 onPaint: { var g = getContext("2d"); g.reset(); g.fillStyle = "rgba(120,80,30,0.10)"
                                            for (var i = 0; i < 6; i++) { g.beginPath(); g.ellipse((i * 47) % width, (i * 31) % height, 14, 10); g.fill() } } }
                        Text { x: 14; y: 14; text: modelData.n; color: "#3a2a1c"; font.family: b.face; font.pixelSize: 17; font.weight: Font.Bold }
                        Rectangle { x: 14; y: 40; width: parent.width - 28; height: 1; color: "#8a6e4a" }
                        Text { x: 14; y: 46; text: modelData.s; color: "#2a1c12"; font.family: b.face; font.pixelSize: modelData.s.length > 6 ? 22 : 40; font.weight: Font.Bold }
                        Text { x: 14; anchors.bottom: parent.bottom; anchors.bottomMargin: 10; text: modelData.f > 85 ? "urgent: well paid" : (modelData.f > 50 ? "reward offered" : "a quiet job")
                               color: "#7a6048"; font.family: b.face; font.pixelSize: 13; font.italic: true }
                        Rectangle {   // the red wax seal on the most pressing notice
                            visible: index === b.worst; anchors.right: parent.right; anchors.rightMargin: 12; anchors.bottom: parent.bottom; anchors.bottomMargin: 10
                            width: 34; height: 34; radius: 17; color: "#a8221e"; border.color: "#6a1410"; border.width: 2
                            Rectangle { anchors.centerIn: parent; width: 18; height: 18; radius: 9; color: "transparent"; border.color: "#d8584e"; border.width: 1.5 }
                        }
                        Rectangle { anchors.horizontalCenter: parent.horizontalCenter; y: 4; width: 9; height: 9; radius: 4.5; color: "#2a2624"   // the nail
                                    Rectangle { x: 2; y: 2; width: 3; height: 3; radius: 1.5; color: "#9a948c" } }
                    }
                }
            }
        }
    }
    Timer { interval: 6500; running: b.motion; repeat: true; onTriggered: { b.flutter = Math.floor(Math.random() * 4); settle.restart() } }
    Timer { id: settle; interval: 700; onTriggered: b.flutter = -1 }
}
