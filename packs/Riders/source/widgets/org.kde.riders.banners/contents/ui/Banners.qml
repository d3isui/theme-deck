import QtQuick
import "../code/parse.js" as P

// A golden-roofed hall on a green hill at dawn, its gable crossed with carved horse heads. Four green banners with a white
// running horse fly from tall poles in front, each hoisted as high as a reading — processor, memory, graphics load and
// video memory used / total (disk and swap without a graphics card) — and they ripple in the wind while idle. A line of
// riders' spears crests the far ridge, one for each busy core. The time is carved into the lintel.
Item {
    id: r
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#2c2214"
    property color muted: "#78684c"
    property color accent: "#286432"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Eagle Lake"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 420
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: r.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var cores: (d.cores && d.cores.length) ? d.cores.slice(0, 16) : [v(d.cpu)]
    readonly property var flags: [
        { n: "CPU", f: v(d.cpu), s: P.pct(d.cpu) + "%" }, { n: "MEM", f: v(d.mem), s: P.pct(d.mem) + "%" },
        gpu ? { n: "GPU", f: v(d.gpu), s: P.pct(d.gpu) + "%" } : { n: "DISK", f: v(d.disk), s: P.pct(d.disk) + "%" },
        gpu ? { n: "VRAM", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onTChanged: scene.requestPaint()

    Canvas {
        id: scene; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = r.t
            var sky = g.createLinearGradient(0, 0, 0, 200); sky.addColorStop(0, "#9cb8d0"); sky.addColorStop(1, "#f0d8a0"); g.fillStyle = sky; g.fillRect(0, 0, W, H)
            g.fillStyle = "#7a9a5a"; g.beginPath(); g.moveTo(0, 180); g.quadraticCurveTo(W / 2, 150, W, 175); g.lineTo(W, H); g.lineTo(0, H); g.closePath(); g.fill()
            var busy = r.cores.filter(function (c) { return r.v(c) > 20 }).length
            g.strokeStyle = "#3a3020"; g.lineWidth = 1.4; for (var s = 0; s < busy; s++) { var sx = 40 + s * 24; g.beginPath(); g.moveTo(sx, 176); g.lineTo(sx + 2, 150); g.stroke(); g.fillStyle = "#c8ccd0"; g.beginPath(); g.moveTo(sx + 1, 148); g.lineTo(sx + 4, 152); g.lineTo(sx, 153); g.closePath(); g.fill() }
            g.fillStyle = "#5a8a40"; g.beginPath(); g.moveTo(0, 260); g.quadraticCurveTo(W * 0.4, 190, W, 250); g.lineTo(W, H); g.lineTo(0, H); g.closePath(); g.fill()
            var hx = W * 0.62   // the hall
            g.fillStyle = "#7a4e28"; g.fillRect(hx - 80, 190, 160, 50)
            g.fillStyle = "#d6b05a"; g.beginPath(); g.moveTo(hx - 96, 194); g.lineTo(hx, 130); g.lineTo(hx + 96, 194); g.closePath(); g.fill()
            g.strokeStyle = "#5a3818"; g.lineWidth = 4; g.beginPath(); g.moveTo(hx - 14, 120); g.lineTo(hx + 10, 146); g.moveTo(hx + 14, 120); g.lineTo(hx - 10, 146); g.stroke()
            g.fillStyle = "#5a3818"; g.beginPath(); g.arc(hx - 16, 118, 5, 0, 2 * Math.PI); g.arc(hx + 16, 118, 5, 0, 2 * Math.PI); g.fill()
            g.fillStyle = "#3a2410"; g.fillRect(hx - 16, 206, 32, 34)
            for (var b = 0; b < 4; b++) { var px = 24 + b * 66, f = r.flags[b].f / 100, top = 270 - 30, fy = 326 - 100 * f
                g.fillStyle = "#4a3018"; g.fillRect(px, 230, 4, 170)
                g.fillStyle = "#286432"; g.beginPath(); g.moveTo(px + 4, fy)
                for (var k = 0; k <= 8; k++) { var xx = px + 4 + k * 5, yy = fy + (r.motion ? 2.4 * Math.sin(t * 4 - k * 0.7) : 0); g.lineTo(xx, yy) }
                for (var k2 = 8; k2 >= 0; k2--) { var xx2 = px + 4 + k2 * 5, yy2 = fy + 46 + (r.motion ? 2.4 * Math.sin(t * 4 - k2 * 0.7) : 0); g.lineTo(xx2, yy2) }
                g.closePath(); g.fill()
                g.fillStyle = "#f0ece0"; g.beginPath(); g.ellipse(px + 14, fy + 18, 20, 9); g.fill(); g.fillRect(px + 30, fy + 12, 4, 6)
                g.fillStyle = "#2c2214"; g.font = "13px '" + r.face + "'"; g.textAlign = "left"; g.fillText(r.flags[b].s, px + 8, fy + 62); g.fillStyle = "#4a4028"; g.fillText(r.flags[b].n, px + 8, fy + 76) }
        }
    }
    Rectangle { anchors.right: parent.right; anchors.rightMargin: 16; y: 14; width: 200; height: 88; color: "#6a4224"; border.color: "#3a2410"; border.width: 2
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 0; text: Qt.formatTime(r.now, "h:mm"); color: "#f0d690"; font.family: r.face; font.pixelSize: 46 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 62; text: Qt.formatDate(r.now, "dddd d MMMM"); color: "#e6c880"; font.family: r.face; font.pixelSize: 12 } }
    Text { anchors.right: parent.right; anchors.rightMargin: 18; y: 106; text: "load " + String(r.d.load || "0").split(" ")[0] + " · up " + P.uptime(r.d.uptime); color: "#2c2214"; font.family: r.face; font.pixelSize: 13 }
    Timer { interval: 70; running: r.motion; repeat: true; onTriggered: r.t += 0.06 }
}
