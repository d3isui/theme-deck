import QtQuick
import "../code/parse.js" as P

// A worn pulp paperback lying on a diner counter. The yellowed cover is creased and scuffed at the corners; a fat red box
// across the top carries the time; the cover painting shows an open briefcase glowing gold from inside, brighter the busier
// the processor, with the glow pulsing while idle. A round price sticker gives the load, a story number in the corner the
// uptime, and the blurb along the bottom the other readings — memory, graphics load and video memory used / total (disk and
// swap without a graphics card).
Item {
    id: c
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#181412"
    property color muted: "#78603c"
    property color accent: "#c4241e"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Bevan"
    property date now: new Date()
    property real t: 0
    implicitWidth: 420
    implicitHeight: 460
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: c.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property real cpu: v(d.cpu)
    onTChanged: art.requestPaint()

    Rectangle { anchors.fill: parent; color: "#7a1218"
        Repeater { model: 8; Rectangle { y: index * 60; width: parent.width; height: 2; color: "#5a0c10" } } }
    Rectangle {   // the paperback
        x: 22; y: 12; width: parent.width - 44; height: parent.height - 24; rotation: 1.5; antialiasing: true; color: "#e6c86e"
        Canvas { anchors.fill: parent   // wear and creases
            onPaint: { var g = getContext("2d"); g.reset(); var W = width, H = height
                for (var i = 0; i < 40; i++) { g.fillStyle = "rgba(120,80,20," + (0.04 + (i % 4) * 0.02) + ")"; g.beginPath(); g.arc((i * 89) % W, (i * 137) % H, 6 + (i * 5) % 18, 0, 2 * Math.PI); g.fill() }
                g.strokeStyle = "rgba(255,248,220,0.6)"; g.lineWidth = 1.4; g.beginPath(); g.moveTo(0, H * 0.62); g.lineTo(W, H * 0.58); g.stroke()
                g.beginPath(); g.moveTo(W * 0.14, 0); g.lineTo(W * 0.2, H); g.stroke()
                g.fillStyle = "rgba(255,248,230,0.7)"; g.beginPath(); g.moveTo(W, H); g.lineTo(W - 26, H); g.lineTo(W, H - 20); g.closePath(); g.fill() } }
        Rectangle { x: 14; y: 14; width: parent.width - 28; height: 92; color: "#c4241e"; border.color: "#181412"; border.width: 3
            Text { anchors.centerIn: parent; anchors.verticalCenterOffset: -8; text: Qt.formatTime(c.now, "h:mm"); color: "#f4e6c4"; font.family: c.face; font.pixelSize: 54; style: Text.Outline; styleColor: "#181412" }
            Text { anchors.horizontalCenter: parent.horizontalCenter; anchors.bottom: parent.bottom; anchors.bottomMargin: 4; text: Qt.formatDate(c.now, "dddd · d MMMM").toUpperCase(); color: "#f4e6c4"; font.family: c.face; font.pixelSize: 11 } }
        Canvas {
            id: art; x: 14; y: 118; width: parent.width - 28; height: 200
            onPaint: { var g = getContext("2d"); g.reset(); var W = width, H = height, f = c.cpu / 100, pulse = c.motion ? 0.85 + 0.15 * Math.sin(c.t * 3) : 1
                g.fillStyle = "#1e1612"; g.fillRect(0, 0, W, H)
                var glow = g.createRadialGradient(W / 2, H * 0.6, 0, W / 2, H * 0.6, 150); glow.addColorStop(0, "rgba(250,210,90," + (0.35 + 0.6 * f) * pulse + ")"); glow.addColorStop(1, "rgba(250,210,90,0)")
                g.fillStyle = glow; g.fillRect(0, 0, W, H)
                g.fillStyle = "#2a1e16"; g.beginPath(); g.moveTo(W / 2 - 80, H * 0.62); g.lineTo(W / 2 + 80, H * 0.62); g.lineTo(W / 2 + 70, H * 0.92); g.lineTo(W / 2 - 70, H * 0.92); g.closePath(); g.fill()
                g.fillStyle = "#3a2a1e"; g.beginPath(); g.moveTo(W / 2 - 80, H * 0.62); g.lineTo(W / 2 + 80, H * 0.62); g.lineTo(W / 2 + 64, H * 0.3); g.lineTo(W / 2 - 64, H * 0.3); g.closePath(); g.fill()
                g.fillStyle = "rgba(255,236,150," + (0.5 + 0.5 * f) * pulse + ")"; g.fillRect(W / 2 - 70, H * 0.58, 140, 8)
                g.strokeStyle = "#c8a860"; g.lineWidth = 2; g.strokeRect(W / 2 - 80, H * 0.62, 160, 6)
                for (var k = 0; k < 6; k++) { var a = -Math.PI / 2 + (k - 2.5) * 0.25; g.strokeStyle = "rgba(255,230,140," + 0.25 * pulse * (0.3 + f) + ")"; g.lineWidth = 6
                    g.beginPath(); g.moveTo(W / 2, H * 0.58); g.lineTo(W / 2 + 200 * Math.cos(a), H * 0.58 + 200 * Math.sin(a)); g.stroke() }
                g.fillStyle = "#e6c86e"; g.font = "12px '" + c.face + "'"; g.fillText("CPU " + P.pct(c.d.cpu) + "%", 10, H - 10) } }
        Rectangle { x: parent.width - 78; y: 296; width: 64; height: 64; radius: 32; color: "#f4e6c4"; border.color: "#181412"; border.width: 2; rotation: -12
            Column { anchors.centerIn: parent
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: String(c.d.load || "0").split(" ")[0]; color: "#c4241e"; font.family: c.face; font.pixelSize: 16 }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: "LOAD"; color: "#181412"; font.family: c.face; font.pixelSize: 9 } } }
        Text { x: 16; y: 330; width: parent.width - 110; wrapMode: Text.WordWrap; color: "#181412"; font.family: c.face; font.pixelSize: 13; lineHeight: 1.1
               text: "MEMORY " + P.pct(c.d.mem) + "% · " + (c.gpu ? "GRAPHICS " + P.pct(c.d.gpu) + "% · " + P.vram(c.d) : "DISK " + P.pct(c.d.disk) + "% · SWAP " + P.bytes(c.d.swapUsed, 1)) }
        Text { x: 16; anchors.bottom: parent.bottom; anchors.bottomMargin: 10; text: "UP " + P.uptime(c.d.uptime).toUpperCase(); color: "#78603c"; font.family: c.face; font.pixelSize: 11 }
    }
    Timer { interval: 60; running: c.motion; repeat: true; onTriggered: c.t += 0.03 }
}
