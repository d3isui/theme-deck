import QtQuick
import "../code/parse.js" as P

// Fine-line tattoo flash on wet slate. A moth rests on a curling fern, drawn in black ink with pale wing dust; each of its
// four wing panels fills with soft colour as a reading climbs — processor, memory, graphics load and video memory used /
// total (disk and swap without a graphics card). Six guitar strings run across the bottom and shiver with the load. Rain
// slides down the glass and the strings tremble while idle. The time is set thin and wide in Work Sans.
Item {
    id: m
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#dce0da"
    property color muted: "#848e88"
    property color accent: "#96b482"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Work Sans"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: m.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property real cores: (d.cores && d.cores.length) ? d.cores.length : 1
    readonly property real loadF: Math.min(100, 100 * parseFloat(String(d.load || "0").split(" ")[0]) / cores)
    readonly property var wings: [ v(d.cpu), v(d.mem), gpu ? v(d.gpu) : v(d.disk), gpu ? v(P.vramPct(d)) : (Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0) ]
    onTChanged: art.requestPaint()
    onWingsChanged: art.requestPaint()

    Rectangle { anchors.fill: parent; radius: 4; gradient: Gradient { GradientStop { position: 0; color: "#2a3232" } GradientStop { position: 1; color: "#1a1e1e" } } }
    Canvas {
        id: art; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = m.t
            g.strokeStyle = "rgba(200,220,220,0.18)"; g.lineWidth = 1
            for (var r = 0; r < 30; r++) { var rx = (r * 71) % W, ry = ((r * 53 + t * 50 * (1 + r % 3)) % (H + 40)) - 20; g.beginPath(); g.moveTo(rx, ry); g.lineTo(rx - 2, ry + 14); g.stroke() }
            g.save(); g.translate(44, 16)
            g.strokeStyle = "#dcd6c4"; g.lineWidth = 2.2; g.lineCap = "round"   // the fern
            g.beginPath(); g.moveTo(120, 330); g.bezierCurveTo(160, 260, 200, 230, 250, 220); g.bezierCurveTo(300, 210, 330, 180, 340, 150); g.stroke()
            g.lineWidth = 1.3
            for (var k = 0; k < 16; k++) { var u = k / 16, x = 120 + 230 * u, y = 330 - 180 * u + 30 * Math.sin(u * 3)
                var len = 26 * (1 - u * 0.6); g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x - 4, y - len * 0.6, x - 2 + len * 0.3, y - len); g.stroke()
                g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + len * 0.7, y + 2, x + len, y - len * 0.3); g.stroke() }
            var cx = 270, cy = 150   // the moth
            var cols = ["rgba(150,200,210,", "rgba(200,190,150,", "rgba(190,150,180,", "rgba(150,190,140,"]
            var wing = [[-1, -1], [1, -1], [-1, 1], [1, 1]]
            for (var w = 0; w < 4; w++) { var sx = wing[w][0], sy = wing[w][1], up = sy < 0, f = m.wings[w] / 100
                g.beginPath(); g.moveTo(cx, cy)
                if (up) g.bezierCurveTo(cx + sx * 30, cy - 70, cx + sx * 96, cy - 64, cx + sx * 90, cy - 10)
                else g.bezierCurveTo(cx + sx * 70, cy + 8, cx + sx * 64, cy + 60, cx + sx * 20, cy + 50)
                g.closePath(); g.fillStyle = cols[w] + (0.12 + 0.75 * f) + ")"; g.fill(); g.strokeStyle = "#dcd6c4"; g.lineWidth = 1.8; g.stroke()
                g.lineWidth = 0.8; g.beginPath(); g.moveTo(cx, cy); g.lineTo(cx + sx * (up ? 70 : 44), cy + (up ? -40 : 34)); g.stroke()
                g.fillStyle = "rgba(230,226,210,0.8)"; g.beginPath(); g.arc(cx + sx * (up ? 54 : 36), cy + (up ? -30 : 26), up ? 6 : 4, 0, 2 * Math.PI); g.fill(); g.stroke() }
            g.fillStyle = "#dcd6c4"; g.beginPath(); g.ellipse(cx - 5, cy - 22, 10, 64); g.fill()
            g.strokeStyle = "#dcd6c4"; g.lineWidth = 1; g.beginPath(); g.moveTo(cx - 2, cy - 22); g.quadraticCurveTo(cx - 14, cy - 44, cx - 22, cy - 42); g.moveTo(cx + 2, cy - 22); g.quadraticCurveTo(cx + 14, cy - 44, cx + 22, cy - 42); g.stroke()
            g.restore()
            var amp = 0.5 + 4 * m.loadF / 100   // guitar strings
            for (var s = 0; s < 6; s++) { var sy0 = H - 70 + s * 9; g.strokeStyle = "rgba(210,200,170," + (0.5 + s * 0.06) + ")"; g.lineWidth = 0.8 + s * 0.3
                g.beginPath(); g.moveTo(0, sy0); for (var xx = 0; xx <= W; xx += 8) g.lineTo(xx, sy0 + amp * Math.sin(xx / 40 + t * 9 + s) * Math.sin(Math.PI * xx / W)); g.stroke() }
            g.fillStyle = "#aa1e1e"; g.fillRect(W - 40, H - 76, 3, 56)
        }
    }
    Text { x: 24; y: 18; text: Qt.formatTime(m.now, "h:mm"); color: "#e4e8e2"; font.family: m.face; font.weight: Font.Light; font.pixelSize: 64; font.letterSpacing: 2 }
    Text { x: 28; y: 94; text: Qt.formatDate(m.now, "dddd d MMMM").toLowerCase(); color: "#8a948e"; font.family: m.face; font.pixelSize: 14; font.letterSpacing: 3 }
    Column { x: 24; y: 140; spacing: 6
        Repeater { model: [ ["processor", P.pct(m.d.cpu) + "%"], ["memory", P.pct(m.d.mem) + "%"], m.gpu ? ["graphics", P.pct(m.d.gpu) + "%"] : ["disk", P.pct(m.d.disk) + "%"],
                            m.gpu ? ["video mem", P.vram(m.d)] : ["swap", P.bytes(m.d.swapUsed, 1)] ]
            Row { spacing: 8; Text { width: 78; text: modelData[0]; color: "#848e88"; font.family: m.face; font.pixelSize: 12; font.letterSpacing: 1 }
                  Text { text: modelData[1]; color: "#dce0da"; font.family: m.face; font.weight: Font.Medium; font.pixelSize: 14 } } } }
    Text { anchors.right: parent.right; anchors.rightMargin: 50; y: parent.height - 92; text: "load " + String(m.d.load || "0").split(" ")[0]; color: "#848e88"; font.family: m.face; font.pixelSize: 12; font.letterSpacing: 1 }
    Timer { interval: 60; running: m.motion; repeat: true; onTriggered: m.t += 0.03 }
}
