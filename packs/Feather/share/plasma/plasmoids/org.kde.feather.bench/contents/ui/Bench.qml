import QtQuick
import "../code/parse.js" as P

// A park bench under a soft blue sky. A white feather drifts and spins on the breeze while idle. On the bench sits an open
// box of chocolates: of its twelve, as many have been eaten as the processor is busy, and a little card in the lid lists
// the other readings — memory, graphics load, video memory used / total (disk and swap without a graphics card), load and
// uptime. A pair of worn running shoes waits under the bench, and the time is printed on a bus-stop sign.
Item {
    id: f
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#1c2428"
    property color muted: "#647074"
    property color accent: "#326eaa"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Domine"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 420
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: f.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property int eaten: Math.round(12 * v(d.cpu) / 100)
    onTChanged: park.requestPaint()
    onEatenChanged: park.requestPaint()

    Canvas {
        id: park; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = f.t
            var sky = g.createLinearGradient(0, 0, 0, 260); sky.addColorStop(0, "#7ab4e4"); sky.addColorStop(1, "#d8ecf6"); g.fillStyle = sky; g.fillRect(0, 0, W, H)
            g.fillStyle = "rgba(255,255,255,0.8)"; g.beginPath(); g.ellipse(60, 40, 90, 26); g.fill(); g.beginPath(); g.ellipse(300, 70, 110, 30); g.fill()
            g.fillStyle = "#5a9a4a"; g.fillRect(0, 260, W, H - 260); g.fillStyle = "#4a8a3a"; for (var tr = 0; tr < 5; tr++) { g.beginPath(); g.arc(30 + tr * 100, 260, 40, Math.PI, 0); g.fill() }
            g.fillStyle = "#c8c0b0"; g.fillRect(0, 300, W, 26)
            var bx = 120, by = 260   // the bench
            g.fillStyle = "#2a5a3a"; for (var sl = 0; sl < 3; sl++) g.fillRect(bx, by - 50 + sl * 14, 260, 9); g.fillRect(bx, by + 2, 260, 10)
            g.fillStyle = "#1e1e1e"; g.fillRect(bx + 14, by + 12, 6, 30); g.fillRect(bx + 240, by + 12, 6, 30)
            g.fillStyle = "#e8e8e4"; g.fillRect(bx + 60, by + 34, 22, 8); g.fillRect(bx + 86, by + 34, 22, 8); g.fillStyle = "#c8282a"; g.fillRect(bx + 60, by + 38, 22, 2); g.fillRect(bx + 86, by + 38, 22, 2)
            var cx0 = bx + 150, cy0 = by - 22   // the chocolate box
            g.fillStyle = "#f4e8d4"; g.fillRect(cx0, cy0 - 42, 92, 40); g.strokeStyle = "#a87850"; g.strokeRect(cx0, cy0 - 42, 92, 40)
            g.fillStyle = "#8a5030"; g.fillRect(cx0, cy0, 92, 24)
            for (var k = 0; k < 12; k++) { var kx = cx0 + 8 + (k % 6) * 14, ky = cy0 + 6 + Math.floor(k / 6) * 11
                g.fillStyle = "#f0e2c8"; g.fillRect(kx - 5, ky - 4, 10, 9)
                if (k >= f.eaten) { g.fillStyle = k % 3 === 0 ? "#c83232" : "#543220"; g.beginPath(); g.arc(kx, ky, 4, 0, 2 * Math.PI); g.fill() } }
            var fx = 60 + 280 * ((t * 0.03) % 1), fy = 150 + 50 * Math.sin(t * 0.7), fa = Math.sin(t * 1.3) * 0.8   // the feather
            g.save(); g.translate(fx, fy); g.rotate(fa); g.fillStyle = "#fafaf8"; g.beginPath(); g.moveTo(-26, 4); g.quadraticCurveTo(-4, -16, 24, -6); g.quadraticCurveTo(4, 12, -26, 4); g.closePath(); g.fill()
            g.strokeStyle = "#b4b8bc"; g.lineWidth = 1; g.beginPath(); g.moveTo(-30, 6); g.lineTo(24, -5); g.stroke(); g.restore()
        }
    }
    Rectangle { x: 18; y: 16; width: 150; height: 96; radius: 4; color: "#1e5aa0"; border.color: "#f0f0ec"; border.width: 3
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 6; text: Qt.formatTime(f.now, "h:mm"); color: "white"; font.family: f.face; font.weight: Font.DemiBold; font.pixelSize: 44 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 62; text: Qt.formatDate(f.now, "ddd d MMM"); color: "#dce8f4"; font.family: f.face; font.pixelSize: 15 } }
    Column { x: 22; y: 334; spacing: 2
        Text { text: f.eaten + " of 12 eaten · processor " + P.pct(f.d.cpu) + "%"; color: "#1c2428"; font.family: f.face; font.weight: Font.DemiBold; font.pixelSize: 14 }
        Text { text: "memory " + P.pct(f.d.mem) + "%  ·  " + (f.gpu ? "graphics " + P.pct(f.d.gpu) + "%  ·  " + P.vram(f.d) : "disk " + P.pct(f.d.disk) + "%  ·  swap " + P.bytes(f.d.swapUsed, 1)); color: "#1c2428"; font.family: f.face; font.pixelSize: 13 }
        Text { text: "load " + String(f.d.load || "0").split(" ")[0] + "  ·  up " + P.uptime(f.d.uptime); color: "#2c3438"; font.family: f.face; font.pixelSize: 13 } }
    Timer { interval: 60; running: f.motion; repeat: true; onTriggered: f.t += 0.05 }
}
