import QtQuick
import "../code/parse.js" as P

// A black hole in a starfield, its accretion disk drawn as a flat ring in front and a bright lensed arc bending over the top;
// the disk's streaks turn slowly while idle, faster as the processor works. A ring-shaped ship orbits it. Beside it a crew
// readout: the time, the date, and four meters — processor, memory, graphics load and video memory used / total (disk and
// swap without a graphics card) — as thin orbit arcs, plus load and uptime.
Item {
    id: h
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#e8e6e2"
    property color muted: "#8c8a86"
    property color accent: "#f0aa5a"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Sora"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: h.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var meters: [ { n: "CPU", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                    { n: "MEMORY", f: v(d.mem), s: P.bytes(d.memUsed, 1) + " / " + P.bytes(d.memTotal, 0) },
                                    gpu ? { n: "GPU", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "DISK", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                    gpu ? { n: "VRAM", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onTChanged: sky.requestPaint()

    Rectangle { anchors.fill: parent; color: "#060607"; radius: 10 }
    Canvas {
        id: sky; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var t = h.t, W = width
            for (var i = 0; i < 90; i++) { g.fillStyle = "rgba(255,255,255," + (0.2 + (i % 5) * 0.12) + ")"; g.fillRect((i * 97) % W, (i * 61) % 250, 1.2, 1.2) }
            var cx = W / 2, cy = 120, R = 46
            var glow = g.createRadialGradient(cx, cy, R, cx, cy, R * 3); glow.addColorStop(0, "rgba(255,190,110,0.35)"); glow.addColorStop(1, "rgba(255,190,110,0)")
            g.fillStyle = glow; g.fillRect(0, 0, W, 260)
            g.save(); g.translate(cx, cy)   // lensed back of the disk, arching over the top
            g.lineWidth = 9; g.strokeStyle = "rgba(255,200,130,0.85)"; g.beginPath(); g.ellipse(-R - 22, -R - 30, (R + 22) * 2, (R + 26) * 2); g.stroke()
            g.lineWidth = 3; g.strokeStyle = "rgba(255,240,210,0.9)"; g.beginPath(); g.ellipse(-R - 16, -R - 24, (R + 16) * 2, (R + 20) * 2); g.stroke()
            g.fillStyle = "#000000"; g.beginPath(); g.arc(0, 0, R, 0, Math.PI * 2); g.fill()
            g.scale(1, 0.16)   // the flat disk in front
            var spin = t * (0.4 + h.v(h.d.cpu) / 60)
            for (var k = 0; k < 6; k++) { var rr = R + 18 + k * 12; g.lineWidth = 10; g.strokeStyle = "rgba(255," + (170 + k * 12) + "," + (90 + k * 20) + "," + (0.85 - k * 0.12) + ")"
                g.beginPath(); g.arc(0, 0, rr, 0, Math.PI * 2); g.stroke()
                g.lineWidth = 4; g.strokeStyle = "rgba(255,250,235,0.6)"; g.beginPath(); g.arc(0, 0, rr, spin * (1 + k * 0.2) + k, spin * (1 + k * 0.2) + k + 0.6); g.stroke() }
            g.restore()
            var a = t * 0.3, sx = cx + Math.cos(a) * 170, sy = cy + Math.sin(a) * 36   // the ring ship
            g.strokeStyle = "#d0d0cc"; g.lineWidth = 2; g.beginPath(); g.ellipse(sx - 9, sy - 4, 18, 8); g.stroke()
        }
    }
    Column {
        x: 22; y: 244; spacing: 2
        Text { text: Qt.formatTime(h.now, "HH:mm"); color: "#f0eee8"; font.family: h.face; font.weight: Font.Light; font.pixelSize: 64 }
        Text { text: Qt.formatDate(h.now, "dddd d MMMM").toUpperCase(); color: "#f0aa5a"; font.family: h.face; font.weight: Font.Medium; font.pixelSize: 12; font.letterSpacing: 3 }
        Item { width: 1; height: 10 }
        Text { text: "LOAD  " + String(h.d.load || "0").split(" ")[0]; color: "#8c8a86"; font.family: h.face; font.pixelSize: 11; font.letterSpacing: 2 }
        Text { text: "MISSION  " + P.uptime(h.d.uptime).toUpperCase(); color: "#8c8a86"; font.family: h.face; font.pixelSize: 11; font.letterSpacing: 2 }
    }
    Column {
        x: 250; y: 252; spacing: 10
        Repeater { model: h.meters
            Item { width: 190; height: 36
                Text { text: modelData.n; color: "#8c8a86"; font.family: h.face; font.weight: Font.Medium; font.pixelSize: 10; font.letterSpacing: 2 }
                Text { anchors.right: parent.right; text: modelData.s; color: "#f0eee8"; font.family: h.face; font.pixelSize: 13 }
                Rectangle { y: 22; width: 190; height: 2; radius: 1; color: "#2a2a2c" }
                Rectangle { y: 22; width: 190 * modelData.f / 100; height: 2; radius: 1; color: modelData.f > 85 ? "#ff7a5a" : "#f0aa5a"
                    Behavior on width { enabled: h.motion; NumberAnimation { duration: 800; easing.type: Easing.OutCubic } } }
                Rectangle { x: 190 * modelData.f / 100 - 4; y: 19; width: 8; height: 8; radius: 4; color: "#fff0d8" } } }
    }
    Timer { interval: 50; running: h.motion; repeat: true; onTriggered: h.t += 0.05 }
}
