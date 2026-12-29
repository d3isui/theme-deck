import QtQuick
import "../code/parse.js" as P

// A green hillside of round-doored homes on a summer evening. Four round windows dug into the hill glow warm yellow as
// brightly as their readings — processor, memory, graphics load and video memory used / total (disk and swap without a
// graphics card); chimney smoke curls up and a plain gold ring turns and glints in the sky while idle. A wooden signpost
// at the lane gives the time and date, and a lane winds off east toward far blue mountains.
Item {
    id: h
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#2c281a"
    property color muted: "#767058"
    property color accent: "#3c783c"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Amarante"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 420
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: h.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var wins: [
        { n: "processor", f: v(d.cpu), s: P.pct(d.cpu) + "%" }, { n: "memory", f: v(d.mem), s: P.pct(d.mem) + "%" },
        gpu ? { n: "graphics", f: v(d.gpu), s: P.pct(d.gpu) + "%" } : { n: "disk", f: v(d.disk), s: P.pct(d.disk) + "%" },
        gpu ? { n: "video mem", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onTChanged: land.requestPaint()

    Canvas {
        id: land; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = h.t
            var sky = g.createLinearGradient(0, 0, 0, 220); sky.addColorStop(0, "#8cc4e6"); sky.addColorStop(1, "#f4e4b0"); g.fillStyle = sky; g.fillRect(0, 0, W, H)
            g.fillStyle = "#8aa4c4"; g.beginPath(); g.moveTo(W * 0.55, 200); g.lineTo(W * 0.68, 150); g.lineTo(W * 0.76, 176); g.lineTo(W * 0.86, 140); g.lineTo(W, 190); g.lineTo(W, 210); g.lineTo(W * 0.55, 210); g.closePath(); g.fill()
            g.fillStyle = "#8cbc5a"; g.beginPath(); g.moveTo(0, 230); g.quadraticCurveTo(W * 0.4, 180, W, 220); g.lineTo(W, H); g.lineTo(0, H); g.closePath(); g.fill()
            g.fillStyle = "#6ea044"; g.beginPath(); g.moveTo(0, H); g.lineTo(0, 210); g.quadraticCurveTo(W * 0.35, 120, W * 0.7, 260); g.quadraticCurveTo(W * 0.85, 300, W, 300); g.lineTo(W, H); g.closePath(); g.fill()
            g.strokeStyle = "#d8c08a"; g.lineWidth = 12; g.lineCap = "round"; g.beginPath(); g.moveTo(W * 0.3, H); g.quadraticCurveTo(W * 0.6, 340, W * 0.92, 250); g.stroke()
            var doors = [[70, 270], [150, 236], [236, 236], [312, 282]]
            for (var i = 0; i < 4; i++) { var dx = doors[i][0], dy = doors[i][1], f = h.wins[i].f / 100
                g.fillStyle = "#7a5030"; g.beginPath(); g.arc(dx, dy, 24, 0, 2 * Math.PI); g.fill()
                g.fillStyle = "rgba(255," + Math.round(200 + 30 * f) + "," + Math.round(90 + 40 * f) + "," + (0.25 + 0.75 * f) + ")"; g.beginPath(); g.arc(dx, dy, 19, 0, 2 * Math.PI); g.fill()
                g.strokeStyle = "#5a3820"; g.lineWidth = 2; g.beginPath(); g.moveTo(dx - 19, dy); g.lineTo(dx + 19, dy); g.moveTo(dx, dy - 19); g.lineTo(dx, dy + 19); g.stroke()
                g.fillStyle = "#5a4a3a"; g.fillRect(dx + 14, dy - 50, 7, 16)
                for (var p = 0; p < 4; p++) { var ph = (t * 0.4 + p * 0.25 + i * 0.13) % 1; g.fillStyle = "rgba(240,240,236," + (0.5 * (1 - ph)) + ")"; g.beginPath(); g.arc(dx + 17 + 10 * Math.sin(ph * 4 + i), dy - 54 - ph * 50, 4 + ph * 6, 0, 2 * Math.PI); g.fill() }
                g.fillStyle = "#3c2a18"; g.font = "14px '" + h.face + "'"; g.textAlign = "center"; g.fillText(h.wins[i].s, dx, dy + 42); g.fillStyle = "#5a5030"; g.font = "11px '" + h.face + "'"; g.fillText(h.wins[i].n, dx, dy + 56) }
            var rx = W * 0.82, ry = 58 + 6 * Math.sin(t), sq = Math.abs(Math.cos(t * 0.7))   // the ring
            var gl = g.createRadialGradient(rx, ry, 0, rx, ry, 30); gl.addColorStop(0, "rgba(255,230,140,0.5)"); gl.addColorStop(1, "rgba(255,230,140,0)"); g.fillStyle = gl; g.beginPath(); g.arc(rx, ry, 30, 0, 2 * Math.PI); g.fill()
            g.strokeStyle = "#e6be3c"; g.lineWidth = 4; g.beginPath(); g.ellipse(rx - 13 * Math.max(0.15, sq), ry - 13, 26 * Math.max(0.15, sq), 26); g.stroke()
            g.fillStyle = "#8a6a44"; g.fillRect(W - 70, 300, 6, 100); g.fillRect(W - 120, 312, 100, 24); g.fillStyle = "#f4ecd4"; g.font = "13px '" + h.face + "'"; g.textAlign = "center"; g.fillText("load " + String(h.d.load || "0").split(" ")[0], W - 70, 329)
        }
    }
    Text { x: 22; y: 14; text: Qt.formatTime(h.now, "h:mm"); color: "#2c281a"; font.family: h.face; font.pixelSize: 64 }
    Text { x: 26; y: 90; text: Qt.formatDate(h.now, "dddd, d MMMM"); color: "#4a4428"; font.family: h.face; font.pixelSize: 17 }
    Timer { interval: 70; running: h.motion; repeat: true; onTriggered: h.t += 0.04 }
}
