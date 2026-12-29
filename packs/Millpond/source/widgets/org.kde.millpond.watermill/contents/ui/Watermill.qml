import QtQuick
import "../code/parse.js" as P

// An old stone watermill beside a still black pond in a sickly pink-and-green tinted dusk. The mill wheel turns while idle,
// faster as the processor works, rain falls and mist creeps over the water. Four small windows in the mill glow as brightly
// as their readings — processor, memory, graphics load and video memory used / total (disk and swap without a graphics
// card) — and are mirrored in the pond. The time and date are carved on a weathered gatepost, with load and uptime.
Item {
    id: m
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#ecdce2"
    property color muted: "#a08892"
    property color accent: "#c8788c"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Junge"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: m.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var wins: [ { n: "processor", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                  { n: "memory", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                  gpu ? { n: "graphics", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                  gpu ? { n: "video mem.", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onTChanged: scene.requestPaint()

    Canvas {
        id: scene; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = m.t, spin = t * (0.3 + m.v(m.d.cpu) / 60)
            var sky = g.createLinearGradient(0, 0, 0, 250); sky.addColorStop(0, "#8a5a6e"); sky.addColorStop(0.6, "#c896a0"); sky.addColorStop(1, "#a8b48c"); g.fillStyle = sky; g.fillRect(0, 0, W, H)
            g.fillStyle = "#2a2a22"; for (var tr = 0; tr < 8; tr++) { g.beginPath(); g.ellipse(tr * 60 - 20, 120 + (tr % 3) * 10, 80, 140); g.fill() }
            g.fillStyle = "#5a524a"; g.fillRect(170, 110, 200, 140); g.fillStyle = "#3a322c"; g.beginPath(); g.moveTo(160, 112); g.lineTo(270, 60); g.lineTo(380, 112); g.closePath(); g.fill()
            for (var w = 0; w < 4; w++) { var wx = 190 + w * 44, f = m.wins[w].f / 100; g.fillStyle = "rgb(" + Math.round(40 + 210 * f) + "," + Math.round(30 + 170 * f) + "," + Math.round(30 + 90 * f) + ")"; g.fillRect(wx, 150, 22, 28)
                g.fillStyle = "rgba(" + Math.round(40 + 210 * f) + "," + Math.round(30 + 170 * f) + ",60,0.35)"; g.fillRect(wx, 300 + 26, 22, 24) }
            g.save(); g.translate(150, 210); g.rotate(spin); g.strokeStyle = "#2a241e"; g.lineWidth = 5; g.beginPath(); g.arc(0, 0, 50, 0, Math.PI * 2); g.stroke()
            for (var p = 0; p < 12; p++) { g.rotate(Math.PI / 6); g.fillStyle = "#3a322c"; g.fillRect(-4, -58, 8, 22); g.fillRect(-1.5, -40, 3, 40) } g.restore()
            g.fillStyle = "#141614"; g.fillRect(0, 260, W, H - 260)
            g.fillStyle = "rgba(200,150,160,0.12)"; g.fillRect(0, 262, W, 4)
            for (var mi = 0; mi < 4; mi++) { var mx = ((t * 10 + mi * 150) % (W + 200)) - 100; g.fillStyle = "rgba(220,210,200,0.12)"; g.beginPath(); g.ellipse(mx, 250 + mi * 10, 220, 30); g.fill() }
            g.fillStyle = "#6e5a3e"; for (var b = 0; b < 40; b++) { var bx = (b * 37) % W, by = 412 + (b * 23) % 20; g.beginPath(); g.moveTo(bx, by + 20); g.quadraticCurveTo(bx + 4, by, bx + 10, by - 4); g.lineTo(bx + 12, by); g.quadraticCurveTo(bx + 6, by + 6, bx + 3, by + 20); g.fill() }
            g.strokeStyle = "rgba(220,210,220,0.35)"; g.lineWidth = 1; for (var r = 0; r < 60; r++) { var rx = (r * 41 + t * 12) % W, ry = ((t * 200 + r * 53) % (H + 20)) - 10; g.beginPath(); g.moveTo(rx, ry); g.lineTo(rx - 2, ry + 10); g.stroke() }
        }
    }
    Repeater { model: m.wins
        Column { x: 18 + index * 108; y: 360; width: 100
            Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.n; color: "#c896a0"; font.family: m.face; font.pixelSize: 14 }
            Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.s; color: "#ecdce2"; font.family: m.face; font.pixelSize: modelData.s.length > 6 ? 16 : 22 } } }
    Rectangle {   // gatepost
        x: 14; y: 14; width: 150; height: 108; color: "#6e665c"; border.color: "#3a322c"; border.width: 2
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 0; text: Qt.formatTime(m.now, "h:mm"); color: "#f0e4e8"; font.family: m.face; font.pixelSize: 48 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 58; text: Qt.formatDate(m.now, "dddd d MMMM"); color: "#e0d0d6"; font.family: m.face; font.pixelSize: 13 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 80; text: "load " + String(m.d.load || "0").split(" ")[0] + " · " + P.uptime(m.d.uptime); color: "#cbbcc2"; font.family: m.face; font.pixelSize: 12 }
    }
    Timer { interval: 70; running: m.motion; repeat: true; onTriggered: m.t += 0.07 }
}
