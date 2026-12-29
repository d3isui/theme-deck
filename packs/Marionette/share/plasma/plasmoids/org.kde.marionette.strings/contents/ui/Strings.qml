import QtQuick
import "../code/parse.js" as P

// A black poster. At the top a hand holds a wooden puppet control, and five strings drop from it; each string ends in a
// small weight that is pulled up as high as its reading — processor, memory, graphics load, video memory used / total
// (disk and swap without a graphics card) and the load. The strings sway gently while idle. Below, the time in white
// serif capitals, a red rose, and an orange on the table.
Item {
    id: m
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#e8e2d6"
    property color muted: "#8c8478"
    property color accent: "#d23c3c"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Gloock"
    property date now: new Date()
    property real t: 0
    implicitWidth: 440
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: m.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property real cores: (d.cores && d.cores.length) ? d.cores.length : 1
    readonly property var pulls: [
        { n: "cpu", f: v(d.cpu), s: P.pct(d.cpu) + "%" }, { n: "mem", f: v(d.mem), s: P.pct(d.mem) + "%" },
        gpu ? { n: "gpu", f: v(d.gpu), s: P.pct(d.gpu) + "%" } : { n: "disk", f: v(d.disk), s: P.pct(d.disk) + "%" },
        gpu ? { n: "vram", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) },
        { n: "load", f: Math.min(100, 100 * parseFloat(String(d.load || "0").split(" ")[0]) / cores), s: String(d.load || "0").split(" ")[0] } ]
    onTChanged: art.requestPaint()
    onPullsChanged: art.requestPaint()

    Rectangle { anchors.fill: parent; color: "#060606" }
    Canvas {
        id: art; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, cx = W / 2, sw = m.motion ? Math.sin(m.t) * 3 : 0
            g.fillStyle = "#e8e2d6"   // the hand, in silhouette
            g.beginPath(); g.moveTo(cx - 70, 0); g.lineTo(cx + 40, 0); g.quadraticCurveTo(cx + 46, 20, cx + 30, 34); g.lineTo(cx - 10, 40); g.quadraticCurveTo(cx - 40, 34, cx - 70, 22); g.closePath(); g.fill()
            for (var f = 0; f < 4; f++) { g.beginPath(); g.ellipse(cx - 34 + f * 16 + sw * 0.3, 32 + (f % 2) * 4, 10, 20); g.fill() }
            g.save(); g.translate(cx + sw, 70); g.rotate(sw * 0.01)   // the control bar
            g.fillStyle = "#8a6a44"; g.fillRect(-120, -4, 240, 8); g.fillRect(-4, -30, 8, 44); g.restore()
            for (var k = 0; k < 5; k++) {
                var sx = cx - 112 + k * 56 + sw, f2 = m.pulls[k].f / 100, by = 286 - 180 * f2 + (m.motion ? Math.sin(m.t * 1.4 + k) * 2 : 0)
                g.strokeStyle = "rgba(232,226,214,0.7)"; g.lineWidth = 1; g.beginPath(); g.moveTo(sx, 72); g.lineTo(sx + sw * 0.6, by - 10); g.stroke()
                g.fillStyle = k === 0 ? "#a8141e" : "#e8e2d6"; g.beginPath(); g.moveTo(sx + sw * 0.6 - 10, by - 10); g.lineTo(sx + sw * 0.6 + 10, by - 10); g.lineTo(sx + sw * 0.6 + 7, by + 14); g.lineTo(sx + sw * 0.6 - 7, by + 14); g.closePath(); g.fill()
                g.fillStyle = "#e8e2d6"; g.font = "13px '" + m.face + "'"; g.textAlign = "center"
                g.fillText(m.pulls[k].s, sx + sw * 0.6, by + 32); g.fillStyle = "#8c8478"; g.fillText(m.pulls[k].n.toUpperCase(), sx + sw * 0.6, by + 48) }
            g.fillStyle = "#e6821e"; g.beginPath(); g.arc(W - 46, 420, 16, 0, 2 * Math.PI); g.fill(); g.fillStyle = "#3c6a2a"; g.beginPath(); g.ellipse(W - 46, 400, 10, 6); g.fill()
            g.fillStyle = "#a8141e"; g.beginPath(); g.arc(40, 412, 12, 0, 2 * Math.PI); g.fill(); g.strokeStyle = "#5a0a10"; g.lineWidth = 1.4
            g.beginPath(); g.arc(40, 412, 7, 0.4, 4.6); g.stroke(); g.beginPath(); g.arc(41, 411, 3, 2, 6); g.stroke()
            g.strokeStyle = "#3c6a2a"; g.lineWidth = 2; g.beginPath(); g.moveTo(40, 424); g.lineTo(46, 440); g.stroke()
        }
    }
    Text { anchors.horizontalCenter: parent.horizontalCenter; y: parent.height - 76; text: Qt.formatTime(m.now, "h:mm"); color: "#f4f0e6"; font.family: m.face; font.pixelSize: 44; font.letterSpacing: 4 }
    Text { anchors.horizontalCenter: parent.horizontalCenter; y: parent.height - 26; text: Qt.formatDate(m.now, "dddd d MMMM").toUpperCase(); color: "#8c8478"; font.family: m.face; font.pixelSize: 12; font.letterSpacing: 3 }
    Timer { interval: 60; running: m.motion; repeat: true; onTriggered: m.t += 0.03 }
}
