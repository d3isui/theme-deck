import QtQuick
import "../code/parse.js" as P

// The pad's face as gauges: the big green button fills with the processor, the small red one with memory, and the two
// grey kidney keys curled round them with graphics load and video memory used / total (disk and swap without a graphics
// card). The clock in round, heavy Baloo 2. Now and then a little indigo cube rolls along the bottom.
Item {
    id: g_
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#f0eefc"
    property color muted: "#aaa4ce"
    property color accent: "#f6a028"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Baloo 2"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: 408
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: g_.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var keys: [
        { n: "processor", f: v(d.cpu), s: P.pct(d.cpu) + "%" },
        { n: "memory", f: v(d.mem), s: P.pct(d.mem) + "%" },
        gpu ? { n: "graphics", f: v(d.gpu), s: P.pct(d.gpu) + "%" } : { n: "disk", f: v(d.disk), s: P.pct(d.disk) + "%" },
        gpu ? { n: "video memory", f: v(P.vramPct(d)), s: P.vram(d) }
            : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) }
    ]
    onKeysChanged: pad.requestPaint()

    Text { x: 2; y: -14; text: Qt.formatTime(g_.now, "h:mm"); color: g_.text; font.family: g_.face; font.pixelSize: 66; font.weight: Font.ExtraBold }
    Column {
        anchors.right: parent.right; anchors.rightMargin: 2; y: 6; spacing: -2
        Text { anchors.right: parent.right; text: Qt.formatDate(g_.now, "dddd"); color: "#f6a028"; font.family: g_.face; font.pixelSize: 20; font.weight: Font.Bold }
        Text { anchors.right: parent.right; text: Qt.formatDate(g_.now, "d MMMM"); color: g_.muted; font.family: g_.face; font.pixelSize: 17 }
    }

    Canvas {
        id: pad
        x: 0; y: 74; width: parent.width; height: 270
        onPaint: {
            var c = getContext("2d"); c.reset()
            function kidney(cx, cy, s, rot) {   // the same bean as on the window buttons, larger
                c.save(); c.translate(cx, cy); c.rotate(rot); c.beginPath()
                c.moveTo(-8 * s, 2 * s); c.bezierCurveTo(-9 * s, -6 * s, 6 * s, -8 * s, 8 * s, -2 * s)
                c.bezierCurveTo(9 * s, 2 * s, 5 * s, 3 * s, 3 * s, 1 * s); c.bezierCurveTo(1 * s, -1 * s, -3 * s, 0, -4 * s, 4 * s)
                c.bezierCurveTo(-5 * s, 7 * s, -8 * s, 6 * s, -8 * s, 2 * s); c.closePath(); c.restore()
            }
            function gauge(shape, top, bot, base, fill, f) {   // the shape in a pale tone, filled from the bottom as far as f
                shape(); c.fillStyle = base; c.fill()
                c.save(); shape(); c.clip(); c.fillStyle = fill; var y = bot - (bot - top) * f / 100; c.fillRect(0, y, width, bot - y + 2); c.restore()
                shape(); c.lineWidth = 2; c.strokeStyle = "rgba(0,0,0,0.35)"; c.stroke()
            }
            var A = [214, 150, 66], B = [104, 222, 34]
            gauge(function () { c.beginPath(); c.arc(A[0], A[1], A[2], 0, 2 * Math.PI) }, A[1] - A[2], A[1] + A[2], "rgba(63,180,91,0.28)", "#3fb45b", g_.keys[0].f)
            gauge(function () { c.beginPath(); c.arc(B[0], B[1], B[2], 0, 2 * Math.PI) }, B[1] - B[2], B[1] + B[2], "rgba(226,59,59,0.28)", "#e23b3b", g_.keys[1].f)
            gauge(function () { kidney(318, 150, 6.2, 1.25) }, 98, 204, "rgba(172,172,182,0.25)", "#acacb6", g_.keys[2].f)
            gauge(function () { kidney(230, 50, 6.0, 0.05) }, 6, 92, "rgba(172,172,182,0.25)", "#acacb6", g_.keys[3].f)
            c.fillStyle = "rgba(255,255,255,0.35)"; c.beginPath(); c.ellipse(A[0] - 36, A[1] - 48, 36, 18); c.fill()   // the big button's shine
        }
    }
    Text { x: 214 - 60; y: 74 + 150 - 22; width: 120; horizontalAlignment: Text.AlignHCenter; text: g_.keys[0].s; color: "white"; font.family: g_.face; font.pixelSize: 30; font.weight: Font.ExtraBold }
    Text { x: 214 - 60; y: 74 + 150 + 12; width: 120; horizontalAlignment: Text.AlignHCenter; text: g_.keys[0].n; color: "white"; font.family: g_.face; font.pixelSize: 13; opacity: 0.9 }
    Text { x: 104 - 34; y: 74 + 222 - 13; width: 68; horizontalAlignment: Text.AlignHCenter; text: g_.keys[1].s; color: "white"; font.family: g_.face; font.pixelSize: 16; font.weight: Font.Bold }
    Text { x: 30; y: 74 + 168; text: g_.keys[1].n; color: g_.muted; font.family: g_.face; font.pixelSize: 14 }
    Column { x: 352; y: 74 + 176; spacing: -3
        Text { text: g_.keys[2].s; color: g_.text; font.family: g_.face; font.pixelSize: 20; font.weight: Font.Bold }
        Text { text: g_.keys[2].n; color: g_.muted; font.family: g_.face; font.pixelSize: 14 } }
    Column { x: 290; y: 74 + 8; spacing: -3
        Text { text: g_.keys[3].s; color: g_.text; font.family: g_.face; font.pixelSize: g_.keys[3].s.length > 6 ? 16 : 20; font.weight: Font.Bold }
        Text { text: g_.keys[3].n; color: g_.muted; font.family: g_.face; font.pixelSize: 14 } }

    Text { x: 2; y: 352; text: "up " + P.uptime(g_.d.uptime) + "   ·   load " + String(g_.d.load || "0").split(" ")[0]; color: g_.muted; font.family: g_.face; font.pixelSize: 15 }
    Rectangle {   // idle: a little cube rolls by
        id: cube; width: 22; height: 22; radius: 3; color: "#4c3f91"; border.color: "#2e2560"; border.width: 2
        x: -40; y: parent.height - 30; transformOrigin: Item.Center
        Rectangle { anchors.centerIn: parent; width: 8; height: 8; radius: 2; color: "#7a6cd8" }
        SequentialAnimation {
            id: roll
            PropertyAction { target: cube; property: "x"; value: -40 }
            ParallelAnimation {
                NumberAnimation { target: cube; property: "x"; to: g_.width + 30; duration: 4200; easing.type: Easing.InOutSine }
                NumberAnimation { target: cube; property: "rotation"; from: 0; to: 1080; duration: 4200; easing.type: Easing.InOutSine }
            }
        }
        Timer { interval: 16000; running: g_.motion; repeat: true; triggeredOnStart: false; onTriggered: roll.restart() }
    }
}
