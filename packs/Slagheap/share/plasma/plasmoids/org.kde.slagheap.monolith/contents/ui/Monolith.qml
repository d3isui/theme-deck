import QtQuick
import "../code/parse.js" as P

// A grey slag heap in a mining valley under a flat, moving overcast sky. Four tall concrete pillars stand on it, each as
// high as its reading — processor, memory, graphics load and video memory used / total (disk and swap without a graphics
// card) — with streaks of rain-stain down them; clouds drift and the puddles in the cinders ripple while idle, and a loop of
// synth blips ticks along the bottom. The time and date are stencilled on a concrete slab, with load and uptime.
Item {
    id: m
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#1e2022"
    property color muted: "#686c6e"
    property color accent: "#505a64"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Hind"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: m.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var posts: [ { n: "CPU", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                   { n: "MEM", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                   gpu ? { n: "GPU", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "DISK", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                   gpu ? { n: "VRAM", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onTChanged: valley.requestPaint()

    Canvas {
        id: valley; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = m.t
            var sky = g.createLinearGradient(0, 0, 0, 250); sky.addColorStop(0, "#9ea2a6"); sky.addColorStop(1, "#d4d6d8"); g.fillStyle = sky; g.fillRect(0, 0, W, H)
            g.fillStyle = "rgba(130,134,140,0.5)"; for (var c = 0; c < 6; c++) { var cx = ((t * 6 + c * 110) % (W + 240)) - 120; g.beginPath(); g.ellipse(cx, 10 + (c % 3) * 26, 220, 46); g.fill() }
            g.fillStyle = "#7e827a"; g.beginPath(); g.moveTo(0, 200); g.quadraticCurveTo(100, 160, 200, 190); g.quadraticCurveTo(300, 150, W, 186); g.lineTo(W, 260); g.lineTo(0, 260); g.closePath(); g.fill()
            g.fillStyle = "#4a4846"; g.beginPath(); g.moveTo(0, H); g.lineTo(0, 300); g.quadraticCurveTo(140, 230, 240, 250); g.quadraticCurveTo(360, 230, W, 300); g.lineTo(W, H); g.closePath(); g.fill()
            g.fillStyle = "rgba(0,0,0,0.25)"; for (var s = 0; s < 120; s++) g.fillRect((s * 53) % W, 260 + (s * 31) % 160, 3, 2)
            for (var p = 0; p < 3; p++) { var px = 60 + p * 150, py = 370 + (p % 2) * 20; g.fillStyle = "rgba(140,160,180,0.7)"; g.beginPath(); g.ellipse(px - 30, py - 6, 60, 12); g.fill()
                var ph = (t * 0.6 + p * 0.3) % 1; g.strokeStyle = "rgba(230,236,240," + (0.6 * (1 - ph)).toFixed(2) + ")"; g.lineWidth = 1; g.beginPath(); g.ellipse(px - 30 * ph, py - 6 * ph, 60 * ph, 12 * ph); g.stroke() }
            for (var q = 0; q < 4; q++) { var f = m.posts[q].f / 100, bx = 110 + q * 80, h = 60 + 170 * f, top = 260 - h
                g.fillStyle = "#b8b6ae"; g.fillRect(bx, top, 30, h); g.fillStyle = "#a09e96"; g.fillRect(bx + 22, top, 8, h)
                g.fillStyle = "rgba(90,86,80,0.35)"; for (var r = 0; r < 4; r++) g.fillRect(bx + 4 + r * 6, top, 2, h * (0.2 + (r % 3) * 0.2))
                g.fillStyle = "rgba(0,0,0,0.2)"; g.beginPath(); g.ellipse(bx - 6, 256, 46, 10); g.fill() }
            var step = Math.floor(t * 4) % 16; for (var k = 0; k < 16; k++) { g.fillStyle = k === step ? "#e8eaec" : (k % 4 === 0 ? "#6a6e72" : "#3a3c3e"); g.fillRect(14 + k * 27, H - 14, 20, 6) }
        }
    }
    Repeater { model: m.posts
        Column { x: 110 + index * 80 - 10; y: 266; width: 50
            Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.n; color: "#e8eaec"; font.family: m.face; font.weight: Font.DemiBold; font.pixelSize: 12 }
            Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.s; color: "#ffffff"; font.family: m.face; font.weight: Font.DemiBold; font.pixelSize: modelData.s.length > 6 ? 11 : 15 } } }
    Rectangle {   // slab
        x: 14; y: 14; width: 190; height: 92; color: "#c4c2ba"; border.color: "#8a8880"
        Text { x: 12; y: 0; text: Qt.formatTime(m.now, "HH:mm"); color: "#2a2c2e"; font.family: m.face; font.weight: Font.DemiBold; font.pixelSize: 46 }
        Text { x: 12; y: 50; text: Qt.formatDate(m.now, "dddd d MMMM").toUpperCase(); color: "#2a2c2e"; font.family: m.face; font.weight: Font.DemiBold; font.pixelSize: 11; font.letterSpacing: 2 }
        Text { x: 12; y: 68; text: "LOAD " + String(m.d.load || "0").split(" ")[0] + "  ·  " + P.uptime(m.d.uptime).toUpperCase(); color: "#5a5c5e"; font.family: m.face; font.pixelSize: 11; font.letterSpacing: 1 }
    }
    Timer { interval: 80; running: m.motion; repeat: true; onTriggered: m.t += 0.08 }
}
