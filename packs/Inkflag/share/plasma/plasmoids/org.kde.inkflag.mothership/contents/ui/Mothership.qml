import QtQuick
import "../code/parse.js" as P

// A sky of bold black-and-white stripes, and a chrome funk mothership hovering in it, its lights chasing and a red tractor
// beam pulsing down while idle. On the ground below, a row of four subwoofers in a car trunk pump in and out — processor,
// memory, graphics load and video memory used / total (disk and swap without a graphics card) — each cone thumping harder
// the higher its reading. The time is stencilled big in white on black, with the date, load and uptime.
Item {
    id: m
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#f0f0ec"
    property color muted: "#8c8c88"
    property color accent: "#e62832"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Familjen Grotesk"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: m.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var subs: [ { n: "CPU", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                  { n: "MEM", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                  gpu ? { n: "GPU", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "DISK", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                  gpu ? { n: "VRAM", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onTChanged: sky.requestPaint()

    Canvas {
        id: sky; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = m.t
            for (var k = 0; k < 13; k++) { g.fillStyle = k % 2 ? "#f4f4f0" : "#101010"; g.fillRect(0, k * 22, W, 22) }
            var sx = 270 + Math.sin(t * 0.5) * 40, sy = 90 + Math.sin(t * 0.9) * 8
            var pulse = m.motion ? 0.3 + 0.25 * Math.sin(t * 4) : 0.4
            g.fillStyle = "rgba(230,40,50," + pulse.toFixed(2) + ")"; g.beginPath(); g.moveTo(sx - 20, sy + 16); g.lineTo(sx + 20, sy + 16); g.lineTo(sx + 70, 290); g.lineTo(sx - 70, 290); g.closePath(); g.fill()
            var cg = g.createLinearGradient(0, sy - 30, 0, sy + 20); cg.addColorStop(0, "#f8f8fa"); cg.addColorStop(0.5, "#8a9098"); cg.addColorStop(1, "#c8ccd2"); g.fillStyle = cg
            g.beginPath(); g.ellipse(sx - 90, sy - 14, 180, 36); g.fill(); g.beginPath(); g.ellipse(sx - 36, sy - 34, 72, 40); g.fill()
            for (var l = 0; l < 9; l++) { g.fillStyle = (l + Math.floor(t * 5)) % 3 === 0 ? "#e62832" : "#ffe08a"; g.beginPath(); g.arc(sx - 72 + l * 18, sy + 6, 3, 0, Math.PI * 2); g.fill() }
            g.fillStyle = "#101010"; g.fillRect(0, 286, W, H - 286)
        }
    }
    Rectangle { x: 14; y: 14; width: 168; height: 92; color: "#101010"
        Text { x: 10; y: -4; text: Qt.formatTime(m.now, "HH:mm"); color: "#f4f4f0"; font.family: m.face; font.weight: Font.Black; font.pixelSize: 56 }
        Text { x: 10; y: 60; text: Qt.formatDate(m.now, "ddd d MMM").toUpperCase(); color: "#e62832"; font.family: m.face; font.weight: Font.Bold; font.pixelSize: 14; font.letterSpacing: 2 } }
    Row { x: 16; y: 296; spacing: 12
        Repeater { model: m.subs
            Column { spacing: 4; width: 98
                Rectangle { width: 98; height: 98; radius: 6; color: "#2a2a2c"; border.color: "#5a5a5c"
                    Rectangle { anchors.centerIn: parent; width: 84; height: 84; radius: 42; color: "#c0c4cc" }
                    Rectangle { anchors.centerIn: parent; width: 74; height: 74; radius: 37; color: "#141414"; scale: 1 + (m.motion ? Math.max(0, Math.sin(m.t * 8 + index)) * 0.08 * (0.2 + modelData.f / 100) : 0)
                        Repeater { model: 3; Rectangle { anchors.centerIn: parent; width: 60 - index * 14; height: width; radius: width / 2; color: "transparent"; border.color: "#2e2e30" } }
                        Rectangle { anchors.centerIn: parent; width: 22; height: 22; radius: 11; color: modelData.f > 85 ? "#e62832" : "#3c3c40" } } }
                Text { text: modelData.n + "  " + modelData.s; color: "#f4f4f0"; font.family: m.face; font.weight: Font.Bold; font.pixelSize: modelData.s.length > 6 ? 11 : 13 } } } }
    Text { x: 16; y: 418; text: "LOAD " + String(m.d.load || "0").split(" ")[0] + "   UP " + P.uptime(m.d.uptime).toUpperCase(); color: "#8c8c88"; font.family: m.face; font.weight: Font.Bold; font.pixelSize: 11; font.letterSpacing: 2 }
    Timer { interval: 60; running: m.motion; repeat: true; onTriggered: m.t += 0.06 }
}
