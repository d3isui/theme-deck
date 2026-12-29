import QtQuick
import "../code/parse.js" as P

// A visor HUD over a ring world. The ring arcs up out of the horizon into the sky behind; a segmented blue shield bar
// along the top drains with memory (and flashes red when it's nearly gone); a round motion tracker paints a red contact
// for each busy processor core and pulses outward while idle; an ammo counter of bullet ticks reads graphics load, with
// video memory used / total (disk and swap without a graphics card) and the load beside it.
Item {
    id: h
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#d6e8f0"
    property color muted: "#7892a0"
    property color accent: "#5aaaff"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Rajdhani"
    property date now: new Date()
    property real pulse: 0
    implicitWidth: 460
    implicitHeight: 420
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: h.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var cores: (d.cores && d.cores.length) ? d.cores : [v(d.cpu)]
    readonly property real shield: 100 - v(d.mem)
    readonly property real ammoF: gpu ? v(d.gpu) : v(d.disk)
    onPulseChanged: tracker.requestPaint()

    Rectangle {
        anchors.fill: parent; radius: 6; clip: true
        gradient: Gradient { GradientStop { position: 0; color: "#203858" } GradientStop { position: 0.6; color: "#5a8ca0" } GradientStop { position: 1; color: "#a8c8c0" } }
        Canvas {   // the ring rising from the horizon, and the land
            anchors.fill: parent
            onPaint: {
                var g = getContext("2d"); g.reset(); var W = width, H = height
                for (var i = 0; i < 40; i++) { g.fillStyle = "rgba(255,255,255," + (0.2 + (i % 4) * 0.1) + ")"; g.fillRect((i * 113) % W, (i * 37) % 120, 1.5, 1.5) }
                g.lineWidth = 16; g.strokeStyle = "rgba(220,236,240,0.55)"
                g.beginPath(); g.ellipse(-W * 0.3, 40, W * 1.6, H * 1.6); g.stroke()
                g.lineWidth = 4; g.strokeStyle = "rgba(120,150,110,0.6)"; g.beginPath(); g.ellipse(-W * 0.3 + 6, 46, W * 1.6 - 12, H * 1.6 - 12); g.stroke()
                g.fillStyle = "#5c6e44"; g.beginPath(); g.moveTo(0, H); g.lineTo(0, H * 0.78)
                for (var x = 0; x <= W; x += 16) g.lineTo(x, H * 0.76 - 14 * Math.sin(x / 50) - 6 * Math.sin(x / 13)); g.lineTo(W, H); g.closePath(); g.fill()
                g.fillStyle = "rgba(40,52,30,0.6)"; g.fillRect(0, H * 0.86, W, H * 0.14)
            }
        }
    }
    Column {   // shield
        anchors.horizontalCenter: parent.horizontalCenter; y: 14; spacing: 3
        Row { spacing: 3
            Repeater { model: 20
                Rectangle { width: 17; height: 12; color: index < Math.round(h.shield / 5) ? (h.shield < 15 ? "#e6463c" : "#5aaaff") : "rgba(10,20,40,0.5)"
                            border.color: "#a8e0ff"; border.width: 1; opacity: index < Math.round(h.shield / 5) ? 0.9 : 0.6
                            transform: Matrix4x4 { matrix: Qt.matrix4x4(1, -0.35, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1) } } } }
        Text { anchors.horizontalCenter: parent.horizontalCenter; text: "SHIELD " + Math.round(h.shield) + "%  ·  MEMORY " + P.pct(h.d.mem) + "%"; color: "#e8f6ff"; font.family: h.face; font.weight: Font.DemiBold; font.pixelSize: 12 }
    }
    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 54; text: Qt.formatTime(h.now, "HH:mm"); color: "white"; font.family: h.face; font.weight: Font.Bold; font.pixelSize: 60
           style: Text.Raised; styleColor: "#1a3a5a" }
    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 120; text: Qt.formatDate(h.now, "dddd d MMMM").toUpperCase(); color: "#d6eef8"; font.family: h.face; font.weight: Font.DemiBold; font.pixelSize: 14; font.letterSpacing: 2 }
    Canvas {   // motion tracker
        id: tracker; x: 20; y: parent.height - 206; width: 164; height: 164
        onPaint: {
            var g = getContext("2d"); g.reset(); var cx = width / 2, cy = height / 2, R = width / 2 - 4
            g.fillStyle = "rgba(8,20,36,0.75)"; g.beginPath(); g.arc(cx, cy, R, 0, 2 * Math.PI); g.fill()
            g.strokeStyle = "rgba(120,230,240,0.7)"; g.lineWidth = 2; g.beginPath(); g.arc(cx, cy, R, 0, 2 * Math.PI); g.stroke()
            g.lineWidth = 1; g.strokeStyle = "rgba(120,230,240,0.3)"; g.beginPath(); g.arc(cx, cy, R / 2, 0, 2 * Math.PI); g.stroke()
            g.beginPath(); g.moveTo(cx - R, cy); g.lineTo(cx + R, cy); g.moveTo(cx, cy - R); g.lineTo(cx, cy + R); g.stroke()
            var pr = R * (h.pulse % 1)
            g.strokeStyle = "rgba(120,230,240," + (0.5 * (1 - h.pulse % 1)) + ")"; g.lineWidth = 2; g.beginPath(); g.arc(cx, cy, pr, 0, 2 * Math.PI); g.stroke()
            for (var i = 0; i < h.cores.length; i++) {
                var f = h.v(h.cores[i]) / 100; if (f < 0.08) continue
                var a = i / h.cores.length * 2 * Math.PI - Math.PI / 2, rr = R * (0.95 - 0.7 * f)
                var gl = g.createRadialGradient(cx + rr * Math.cos(a), cy + rr * Math.sin(a), 0, cx + rr * Math.cos(a), cy + rr * Math.sin(a), 10)
                gl.addColorStop(0, "rgba(255,90,70,0.95)"); gl.addColorStop(1, "rgba(255,90,70,0)")
                g.fillStyle = gl; g.beginPath(); g.arc(cx + rr * Math.cos(a), cy + rr * Math.sin(a), 10, 0, 2 * Math.PI); g.fill() }
            g.fillStyle = "#7ae6f0"; g.beginPath(); g.moveTo(cx, cy - 6); g.lineTo(cx + 5, cy + 5); g.lineTo(cx - 5, cy + 5); g.closePath(); g.fill()
        }
    }
    Text { x: 24; y: parent.height - 32; text: "CPU " + P.pct(h.d.cpu) + "% · " + h.cores.length + " cores"; color: "#e8f6ff"; font.family: h.face; font.weight: Font.DemiBold; font.pixelSize: 13 }
    Rectangle {   // ammo counter
        x: 204; y: parent.height - 186; width: parent.width - 220; height: 170; radius: 4; color: "#a0081424"; border.color: "#7ae6f0"; border.width: 1
        Text { x: 14; y: 6; text: Math.round(100 - h.ammoF); color: "white"; font.family: h.face; font.weight: Font.Bold; font.pixelSize: 44 }
        Text { x: 80; y: 24; text: (h.gpu ? "GRAPHICS " : "DISK ") + Math.round(h.ammoF) + "%"; color: "#a8dcec"; font.family: h.face; font.weight: Font.DemiBold; font.pixelSize: 13 }
        Grid { x: 14; y: 62; columns: 30; spacing: 2
            Repeater { model: 60
                Rectangle { width: 5; height: 14; radius: 1; color: index < Math.round(60 * (100 - h.ammoF) / 100) ? "#e8f6ff" : "#2a4050" } } }
        Row { x: 14; y: 104; spacing: 22
            Column { Text { text: h.gpu ? "VIDEO MEM" : "SWAP"; color: "#7ab0c0"; font.family: h.face; font.weight: Font.DemiBold; font.pixelSize: 11 }
                     Text { text: h.gpu ? P.vram(h.d) : P.bytes(h.d.swapUsed, 1); color: "white"; font.family: h.face; font.weight: Font.Bold; font.pixelSize: 18 } }
            Column { Text { text: "LOAD"; color: "#7ab0c0"; font.family: h.face; font.weight: Font.DemiBold; font.pixelSize: 11 }
                     Text { text: String(h.d.load || "0").split(" ")[0]; color: "white"; font.family: h.face; font.weight: Font.Bold; font.pixelSize: 18 } } }
    }
    Timer { interval: 50; running: h.motion; repeat: true; onTriggered: h.pulse += 0.012 }
}
