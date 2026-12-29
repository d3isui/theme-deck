import QtQuick
import "../code/parse.js" as P

// A round-backed mandolin lying on a whitewashed sill above a glittering blue bay, an olive branch beside it. Its four
// pairs of strings belong to processor, memory, graphics load and video memory used / total (disk and swap without a
// graphics card); each pair shimmers while idle, vibrating harder the higher its reading. The sea sparkles and a little
// boat crosses the bay. The time and date are painted on a blue shutter, with load and uptime.
Item {
    id: m
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#182432"
    property color muted: "#64707c"
    property color accent: "#1e6eaa"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Caudex"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: m.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var strings: [ { n: "processor", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                     { n: "memory", f: v(d.mem), s: P.bytes(d.memUsed, 1) + " / " + P.bytes(d.memTotal, 0) },
                                     gpu ? { n: "graphics", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                     gpu ? { n: "video memory", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onTChanged: scene.requestPaint()

    Canvas {
        id: scene; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = m.t
            var sky = g.createLinearGradient(0, 0, 0, 120); sky.addColorStop(0, "#5aa0d8"); sky.addColorStop(1, "#cfe6f4"); g.fillStyle = sky; g.fillRect(0, 0, W, 120)
            g.fillStyle = "#8a9a72"; g.beginPath(); g.moveTo(0, 110); g.quadraticCurveTo(80, 70, 170, 104); g.lineTo(170, 130); g.lineTo(0, 130); g.closePath(); g.fill()
            g.fillStyle = "#1e6eaa"; g.fillRect(0, 118, W, 110)
            g.fillStyle = "rgba(255,255,255,0.8)"; for (var s = 0; s < 40; s++) { var sx = (s * 53) % W, sy = 124 + (s * 29) % 100; if (Math.sin(t * 3 + s * 1.7) > 0.6) g.fillRect(sx, sy, 6, 1.4) }
            var bx = ((t * 10) % (W + 60)) - 30; g.fillStyle = "#f6f2e8"; g.beginPath(); g.moveTo(bx - 14, 170); g.lineTo(bx + 14, 170); g.lineTo(bx + 10, 176); g.lineTo(bx - 10, 176); g.closePath(); g.fill()
            g.fillStyle = "#c83c32"; g.beginPath(); g.moveTo(bx, 152); g.lineTo(bx, 170); g.lineTo(bx + 10, 168); g.closePath(); g.fill()
            g.fillStyle = "#f8f6f0"; g.fillRect(0, 228, W, H - 228)
            g.save(); g.translate(330, 330); g.rotate(-0.35)
            g.fillStyle = "#a8743e"; g.beginPath(); g.ellipse(-90, -66, 180, 132); g.fill()
            g.fillStyle = "#d8b07a"; g.beginPath(); g.ellipse(-80, -58, 160, 116); g.fill()
            g.fillStyle = "#2a1c12"; g.beginPath(); g.arc(-10, 0, 22, 0, Math.PI * 2); g.fill()
            g.strokeStyle = "#1e6eaa"; g.lineWidth = 3; g.beginPath(); g.arc(-10, 0, 27, 0, Math.PI * 2); g.stroke()
            g.fillStyle = "#5a3a20"; g.fillRect(-230, -10, 150, 20); g.fillRect(-262, -14, 36, 28)
            for (var k = 0; k < 4; k++) { var f = m.strings[k].f / 100, amp = m.motion ? (0.5 + f * 3.5) * Math.sin(t * 30 + k * 1.3) : 0
                for (var p = 0; p < 2; p++) { var y = -7.5 + k * 5 + p * 1.6
                    g.strokeStyle = f > 0.85 ? "#d84a3a" : "#e8e4dc"; g.lineWidth = 0.9; g.beginPath(); g.moveTo(-250, y); g.quadraticCurveTo(-90, y + amp, 60, y); g.stroke() } }
            g.fillStyle = "#3a2618"; g.fillRect(54, -12, 6, 24); g.restore()
            g.strokeStyle = "#6a7a42"; g.lineWidth = 2; g.beginPath(); g.moveTo(20, 420); g.quadraticCurveTo(80, 380, 150, 390); g.stroke()
            g.fillStyle = "#8a9a62"; for (var l = 0; l < 9; l++) { g.save(); g.translate(30 + l * 14, 412 - l * 3); g.rotate(-0.6 + (l % 2) * 1.1); g.beginPath(); g.ellipse(0, -3, 16, 6); g.fill(); g.restore() }
        }
    }
    Rectangle {   // shutter
        x: 300; y: 12; width: 146; height: 96; color: "#1e6eaa"; border.color: "#14507e"; border.width: 2
        Repeater { model: 7; Rectangle { x: 4; y: 6 + index * 12; width: 138; height: 2; color: "#14507e" } }
        Rectangle { x: 10; y: 10; width: 126; height: 76; color: "#f8f6f0"; opacity: 0.94 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 10; text: Qt.formatTime(m.now, "HH:mm"); color: "#182432"; font.family: m.face; font.pixelSize: 34 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 52; text: Qt.formatDate(m.now, "ddd d MMMM"); color: "#1e6eaa"; font.family: m.face; font.pixelSize: 13 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 68; text: "load " + String(m.d.load || "0").split(" ")[0] + " · " + P.uptime(m.d.uptime); color: "#64707c"; font.family: m.face; font.pixelSize: 11 }
    }
    Column { x: 18; y: 240; spacing: 4
        Repeater { model: m.strings
            Row { spacing: 8
                Rectangle { width: 14; height: 3; y: 8; color: modelData.f > 85 ? "#d84a3a" : "#1e6eaa" }
                Text { text: modelData.n; color: "#182432"; font.family: m.face; font.pixelSize: 14; width: 100 }
                Text { text: modelData.s; color: "#1e6eaa"; font.family: m.face; font.pixelSize: 14 } } } }
    Timer { interval: 50; running: m.motion; repeat: true; onTriggered: m.t += 0.05 }
}
