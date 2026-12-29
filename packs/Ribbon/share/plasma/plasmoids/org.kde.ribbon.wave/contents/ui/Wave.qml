import QtQuick
import "../code/parse.js" as P

// A slow ribbon of light over deep blue, a bar of four categories under it — processor, memory, graphics load and video
// memory (disk and swap without a graphics card) — with the busiest one lifted and lit, and the date and time small in the
// top-right corner, the way the ribbon menu kept them. The ribbon swells with the processor and flows gently while idle.
Item {
    id: r
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#eef0f6"
    property color muted: "#969aa6"
    property color accent: "#82aafa"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Comfortaa"
    property date now: new Date()
    property real phase: 0
    implicitWidth: 460
    implicitHeight: 372
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: r.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var cats: [
        { n: "processor", f: v(d.cpu), s: P.pct(d.cpu) + "%" },
        { n: "memory", f: v(d.mem), s: P.pct(d.mem) + "%" },
        gpu ? { n: "graphics", f: v(d.gpu), s: P.pct(d.gpu) + "%" } : { n: "disk", f: v(d.disk), s: P.pct(d.disk) + "%" },
        gpu ? { n: "video memory", f: v(P.vramPct(d)), s: P.vram(d) }
            : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) }
    ]
    readonly property int busiest: { var b = 0; for (var i = 1; i < 4; i++) if (cats[i].f > cats[b].f) b = i; return b }
    property real swell: v(d.cpu)
    Behavior on swell { enabled: r.motion; NumberAnimation { duration: 1200; easing.type: Easing.InOutSine } }
    onSwellChanged: sky.requestPaint()
    onPhaseChanged: sky.requestPaint()

    Rectangle {
        id: panel
        anchors.fill: parent; radius: 10; clip: true
        gradient: Gradient { GradientStop { position: 0; color: "#081636" } GradientStop { position: 0.6; color: "#0b1f4a" } GradientStop { position: 1; color: "#18337a" } }
        Canvas {   // the ribbon: a sheaf of fine lines, a few brighter, flowing together
            id: sky
            anchors.fill: parent
            onPaint: {
                var g = getContext("2d"); g.reset(); var W = width, mid = 196, amp = 22 + 30 * r.swell / 100
                for (var k = 0; k < 14; k++) {
                    var o = (k - 7) * 2.6, a = (k % 5 === 0) ? 0.75 : 0.18
                    g.strokeStyle = "rgba(255,255,255," + a + ")"; g.lineWidth = (k % 5 === 0) ? 1.6 : 1
                    g.beginPath()
                    for (var x = -10; x <= W + 10; x += 6) {
                        var y = mid + o * (1 + 0.5 * Math.sin(x / 90 + r.phase * 0.7)) + amp * Math.sin(x / 120 + r.phase + k * 0.05) * Math.cos(x / 310 - r.phase * 0.3)
                        if (x === -10) g.moveTo(x, y); else g.lineTo(x, y)
                    }
                    g.stroke()
                }
            }
        }
        Text { anchors.right: parent.right; anchors.rightMargin: 16; y: 12; text: Qt.formatDate(r.now, "M/d") + "  " + Qt.formatTime(r.now, "H:mm")
               color: "#ffffff"; font.family: r.face; font.pixelSize: 18; font.weight: Font.DemiBold }
        Text { x: 18; y: 12; text: Qt.formatTime(r.now, "H:mm"); color: "#ffffff"; font.family: r.face; font.pixelSize: 64; font.weight: Font.Light; opacity: 0.95 }
        Text { x: 22; y: 88; text: Qt.formatDate(r.now, "dddd, d MMMM"); color: "#c8d4f0"; font.family: r.face; font.pixelSize: 15 }

        Row {   // the cross bar
            x: 18; y: 262; spacing: 0
            Repeater {
                model: r.cats
                Item {
                    width: (r.width - 36) / 4; height: 96
                    property bool lit: index === r.busiest
                    Rectangle { anchors.horizontalCenter: parent.horizontalCenter; y: lit ? -8 : 0; width: 54; height: 54; radius: 27
                                color: lit ? "#40ffffff" : "#14ffffff"; border.color: lit ? "#d0e0ff" : "#40ffffff"; border.width: 1.2
                                Behavior on y { NumberAnimation { duration: 300 } }
                                Text { anchors.centerIn: parent; text: modelData.s.split(" / ")[0]; color: "#ffffff"; font.family: r.face
                                       font.pixelSize: modelData.s.length > 6 ? 12 : 15; font.weight: Font.Bold } }
                    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 62; text: modelData.n; color: lit ? "#ffffff" : "#b8c4e0"
                           font.family: r.face; font.pixelSize: lit ? 14 : 12; font.weight: lit ? Font.Bold : Font.Normal }
                    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 80; text: modelData.s.indexOf(" / ") > 0 ? "of " + modelData.s.split(" / ")[1] : ""
                           color: "#9fb0d8"; font.family: r.face; font.pixelSize: 11 }
                }
            }
        }
    }
    Timer { interval: 100; running: r.motion; repeat: true; onTriggered: r.phase += 0.035 }   // idle: the ribbon flows
}
