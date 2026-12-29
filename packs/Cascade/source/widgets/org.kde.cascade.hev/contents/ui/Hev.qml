import QtQuick
import "../code/parse.js" as P

// A wall-mounted facility monitor in beige plastic. Its screen shows a sample-analysis chamber: a green beam rises from an
// emitter into a crystal, brighter and wider the higher the load, and pulses while idle. Along the bottom runs the hazard
// suit's amber HUD — a health cross with memory headroom, a suit-battery with processor headroom, and ammo-style counters
// for graphics load and video memory used / total (disk and swap without a graphics card). A tram-line map lights a station
// per busy core, and the time sits on a stencilled sector sign.
Item {
    id: h
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#1e2022"
    property color muted: "#686a6a"
    property color accent: "#c85a14"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Sarpanch"
    property date now: new Date()
    property real t: 0
    implicitWidth: 480
    implicitHeight: 420
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: h.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var cores: (d.cores && d.cores.length) ? d.cores.slice(0, 8) : [v(d.cpu)]
    readonly property real loadF: Math.min(100, 100 * parseFloat(String(d.load || "0").split(" ")[0]) / Math.max(1, (d.cores && d.cores.length) ? d.cores.length : 1))
    onTChanged: screen.requestPaint()

    Rectangle { anchors.fill: parent; radius: 6; color: "#d6cebc"; border.color: "#7a766c"; border.width: 2 }
    Rectangle {   // sector sign
        x: 16; y: 14; width: 200; height: 92; color: "#6e7e8c"; border.color: "#3a4048"; border.width: 2
        Text { x: 12; y: 0; text: Qt.formatTime(h.now, "HH:mm"); color: "white"; font.family: h.face; font.weight: Font.Bold; font.pixelSize: 56 }
        Text { x: 14; y: 64; text: "SECTOR " + Qt.formatDate(h.now, "ddd d MMM").toUpperCase(); color: "#e6eaee"; font.family: h.face; font.weight: Font.DemiBold; font.pixelSize: 13 }
    }
    Canvas {   // tram map
        x: 230; y: 14; width: 234; height: 92; property var c: h.cores; onCChanged: requestPaint()
        onPaint: { var g = getContext("2d"); g.reset(); g.fillStyle = "#ece6d6"; g.fillRect(0, 0, width, height); g.strokeStyle = "#3a4048"; g.lineWidth = 2; g.strokeRect(1, 1, width - 2, height - 2)
            g.strokeStyle = "#e26e1e"; g.lineWidth = 4; g.beginPath(); g.moveTo(16, 60); g.lineTo(80, 60); g.lineTo(110, 30); g.lineTo(220, 30); g.stroke()
            var n = h.cores.length
            for (var i = 0; i < n; i++) { var f = i / Math.max(1, n - 1), x, y
                if (f < 0.35) { x = 16 + f / 0.35 * 64; y = 60 } else if (f < 0.5) { var k = (f - 0.35) / 0.15; x = 80 + 30 * k; y = 60 - 30 * k } else { x = 110 + (f - 0.5) / 0.5 * 110; y = 30 }
                var busy = h.v(h.cores[i]) > 25; g.fillStyle = busy ? "#e26e1e" : "#ece6d6"; g.strokeStyle = "#3a4048"; g.lineWidth = 2; g.beginPath(); g.arc(x, y, 6, 0, 2 * Math.PI); g.fill(); g.stroke() }
            g.fillStyle = "#3a4048"; g.font = "bold 11px '" + h.face + "'"; g.fillText("TRANSIT · " + n + " STATIONS", 12, 84) } }
    Canvas {
        id: screen; x: 16; y: 118; width: parent.width - 32; height: 170
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height
            g.fillStyle = "#0c1410"; g.fillRect(0, 0, W, H)
            g.strokeStyle = "rgba(120,230,120,0.12)"; g.lineWidth = 1; for (var y = 0; y < H; y += 4) { g.beginPath(); g.moveTo(0, y); g.lineTo(W, y); g.stroke() }
            var cx = W / 2, f = h.loadF / 100, pulse = h.motion ? 0.75 + 0.25 * Math.sin(h.t * 6) : 1
            g.fillStyle = "#4a5056"; g.fillRect(cx - 30, H - 26, 60, 20); g.fillRect(cx - 12, H - 36, 24, 12)
            var bw = 4 + 26 * f, beam = g.createLinearGradient(cx - bw, 0, cx + bw, 0)
            beam.addColorStop(0, "rgba(120,230,120,0)"); beam.addColorStop(0.5, "rgba(170,255,170," + (0.35 + 0.6 * f) * pulse + ")"); beam.addColorStop(1, "rgba(120,230,120,0)")
            g.fillStyle = beam; g.fillRect(cx - bw, 30, bw * 2, H - 66)
            g.fillStyle = "rgba(190,240,170,0.95)"; g.beginPath(); g.moveTo(cx, 10); g.lineTo(cx + 12, 30); g.lineTo(cx, 50); g.lineTo(cx - 12, 30); g.closePath(); g.fill()
            g.fillStyle = "#4a5056"; g.fillRect(cx - 60, 4, 30, 12); g.fillRect(cx + 30, 4, 30, 12)
            g.fillStyle = "#78e678"; g.font = "12px '" + h.face + "'"; g.fillText("SAMPLE · LOAD " + String(h.d.load || "0").split(" ")[0] + " · " + Math.round(h.loadF) + "%", 12, H - 10)
            g.strokeStyle = "#3a4048"; g.lineWidth = 4; g.strokeRect(2, 2, W - 4, H - 4)
        }
    }
    Row {   // amber HUD
        x: 20; y: parent.height - 116; spacing: 24
        Row { spacing: 8
            Canvas { width: 30; height: 30; anchors.verticalCenter: parent.verticalCenter; onPaint: { var g = getContext("2d"); g.reset(); g.fillStyle = "#faaa28"; g.fillRect(10, 2, 10, 26); g.fillRect(2, 10, 26, 10) } }
            Column { Text { text: Math.round(100 - h.v(h.d.mem)); color: "#e68a14"; font.family: h.face; font.weight: Font.Bold; font.pixelSize: 40 }
                     Text { text: "HEALTH · MEM " + P.pct(h.d.mem) + "%"; color: "#686a6a"; font.family: h.face; font.weight: Font.DemiBold; font.pixelSize: 10 } } }
        Row { spacing: 8
            Canvas { width: 24; height: 34; anchors.verticalCenter: parent.verticalCenter; onPaint: { var g = getContext("2d"); g.reset(); g.strokeStyle = "#faaa28"; g.lineWidth = 3; g.strokeRect(3, 6, 18, 26); g.fillStyle = "#faaa28"; g.fillRect(8, 1, 8, 5); g.beginPath(); g.moveTo(14, 10); g.lineTo(8, 20); g.lineTo(13, 20); g.lineTo(10, 28); g.lineTo(17, 17); g.lineTo(12, 17); g.closePath(); g.fill() } }
            Column { Text { text: Math.round(100 - h.v(h.d.cpu)); color: "#e68a14"; font.family: h.face; font.weight: Font.Bold; font.pixelSize: 40 }
                     Text { text: "SUIT · CPU " + P.pct(h.d.cpu) + "%"; color: "#686a6a"; font.family: h.face; font.weight: Font.DemiBold; font.pixelSize: 10 } } }
        Column { Text { text: (h.gpu ? P.pct(h.d.gpu) : P.pct(h.d.disk)) + " | " + (h.gpu ? P.vram(h.d) : P.bytes(h.d.swapUsed, 1)); color: "#e68a14"; font.family: h.face; font.weight: Font.Bold; font.pixelSize: 22 }
                 Text { text: h.gpu ? "GRAPHICS | VIDEO MEM" : "DISK | SWAP"; color: "#686a6a"; font.family: h.face; font.weight: Font.DemiBold; font.pixelSize: 10 } }
    }
    Rectangle { x: 12; y: parent.height - 34; width: parent.width - 24; height: 20
        Repeater { model: 40; Rectangle { x: index * 12; width: 6; height: 20; color: "#1a1a1a"; transform: Matrix4x4 { matrix: Qt.matrix4x4(1, -0.4, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1) } } }
        color: "#f0c828"; clip: true }
    Timer { interval: 60; running: h.motion; repeat: true; onTriggered: h.t += 0.03 }
}
