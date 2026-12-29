import QtQuick
import "../code/parse.js" as P

// Four stacks of chunky cubes in red, green, blue and yellow, one cube for every tenth of the reading: processor,
// memory, graphics load and video memory used / total (disk and swap without a graphics card). The clock in round,
// heavy Rammetto One. Now and then the top cube of a stack hops.
Item {
    id: t
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#ececf0"
    property color muted: "#9c9ca4"
    property color accent: "#ffc20e"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Rammetto One"
    property date now: new Date()
    property int hop: -1
    property real hopY: 0
    implicitWidth: 440
    implicitHeight: 392
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: t.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var stacks: [
        { n: "proc", c: ["#e1261c", "#ff6a5e", "#9a140c"], f: v(d.cpu), s: P.pct(d.cpu) + "%" },
        { n: "mem", c: ["#009a44", "#3cd47c", "#006a2c"], f: v(d.mem), s: P.pct(d.mem) + "%" },
        gpu ? { n: "gpu", c: ["#0b4ea2", "#4a8ae6", "#062e66"], f: v(d.gpu), s: P.pct(d.gpu) + "%" }
            : { n: "disk", c: ["#0b4ea2", "#4a8ae6", "#062e66"], f: v(d.disk), s: P.pct(d.disk) + "%" },
        gpu ? { n: "vram", c: ["#ffc20e", "#ffe07a", "#b88600"], f: v(P.vramPct(d)), s: P.bytes(d.vramUsed) }
            : { n: "swap", c: ["#ffc20e", "#ffe07a", "#b88600"], f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) }
    ]
    onStacksChanged: pile.requestPaint()
    onHopYChanged: pile.requestPaint()

    Text { x: 2; y: -6; text: Qt.formatTime(t.now, "h:mm"); color: t.text; font.family: t.face; font.pixelSize: 50 }
    Column {
        anchors.right: parent.right; anchors.rightMargin: 2; y: 4; spacing: 2
        Text { anchors.right: parent.right; text: Qt.formatDate(t.now, "dddd"); color: "#ffc20e"; font.family: t.face; font.pixelSize: 15 }
        Text { anchors.right: parent.right; text: Qt.formatDate(t.now, "d MMMM"); color: t.muted; font.family: t.face; font.pixelSize: 13 }
    }

    Canvas {   // the stacks, drawn as isometric cubes from the bottom up
        id: pile
        x: 0; y: 70; width: parent.width; height: 258
        onPaint: {
            var g = getContext("2d"); g.reset()
            var s = 20, base = height - 22
            function cube(cx, cy, c) {   // a cube whose top face is centred at (cx, cy)
                g.fillStyle = c[1]; g.beginPath(); g.moveTo(cx, cy - s * 0.5); g.lineTo(cx + s, cy); g.lineTo(cx, cy + s * 0.5); g.lineTo(cx - s, cy); g.closePath(); g.fill()
                g.fillStyle = c[0]; g.beginPath(); g.moveTo(cx - s, cy); g.lineTo(cx, cy + s * 0.5); g.lineTo(cx, cy + s * 1.5); g.lineTo(cx - s, cy + s); g.closePath(); g.fill()
                g.fillStyle = c[2]; g.beginPath(); g.moveTo(cx + s, cy); g.lineTo(cx, cy + s * 0.5); g.lineTo(cx, cy + s * 1.5); g.lineTo(cx + s, cy + s); g.closePath(); g.fill()
                g.strokeStyle = "rgba(0,0,0,0.35)"; g.lineWidth = 1
                g.beginPath(); g.moveTo(cx - s, cy); g.lineTo(cx, cy - s * 0.5); g.lineTo(cx + s, cy); g.lineTo(cx + s, cy + s); g.lineTo(cx, cy + s * 1.5); g.lineTo(cx - s, cy + s); g.closePath(); g.stroke()
            }
            for (var i = 0; i < 4; i++) {
                var st = t.stacks[i], n = Math.max(1, Math.ceil(st.f / 10)), cx = 64 + i * 104
                g.fillStyle = "rgba(0,0,0,0.25)"; g.beginPath(); g.moveTo(cx - s - 6, base + s); g.lineTo(cx, base + s * 1.5 + 4); g.lineTo(cx + s + 6, base + s); g.lineTo(cx, base + s * 0.5 - 4); g.closePath(); g.fill()
                for (var k = 0; k < n; k++) cube(cx, base - k * s - (k === n - 1 && t.hop === i ? t.hopY : 0), st.c)
            }
        }
    }
    Row {
        x: 0; y: 332; width: parent.width
        Repeater {
            model: t.stacks
            Column {
                width: 104; x: 0
                Text { width: 128; horizontalAlignment: Text.AlignHCenter; text: modelData.s; color: t.text; font.family: t.face; font.pixelSize: modelData.s.length > 5 ? 14 : 18 }
                Text { width: 128; horizontalAlignment: Text.AlignHCenter; text: modelData.n; color: modelData.c[0]; font.family: t.face; font.pixelSize: 12 }
            }
        }
    }
    SequentialAnimation {   // idle: a top cube hops
        id: hopAnim
        NumberAnimation { target: t; property: "hopY"; to: 10; duration: 160; easing.type: Easing.OutQuad }
        NumberAnimation { target: t; property: "hopY"; to: 0; duration: 220; easing.type: Easing.OutBounce }
        PropertyAction { target: t; property: "hop"; value: -1 }
    }
    Timer { interval: 4200; running: t.motion; repeat: true; onTriggered: { t.hop = Math.floor(Math.random() * 4); hopAnim.restart() } }
}
