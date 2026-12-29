import QtQuick
import "../code/parse.js" as P

// Underwater in a sunlit pool: nets of light ripple across the deep blue while idle, and a striped swim ring floats on the
// surface overhead, bobbing gently. Four columns of bubbles rise from the pool floor, each reaching as high as
// its reading — processor, memory, graphics load and video memory used / total (disk and swap without a graphics card).
// The time and date are tiled into the pool wall like depth markers, with load and uptime beneath.
Item {
    id: p
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#deeefa"
    property color muted: "#78a0c4"
    property color accent: "#3caadc"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Hanken Grotesk"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: p.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var cols: [ { n: "CPU", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                  { n: "MEM", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                  gpu ? { n: "GPU", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "DISK", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                  gpu ? { n: "VRAM", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onTChanged: water.requestPaint()

    Canvas {
        id: water; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = p.t
            var gr = g.createLinearGradient(0, 0, 0, H); gr.addColorStop(0, "#3ca0d8"); gr.addColorStop(1, "#06305e"); g.fillStyle = gr; g.fillRect(0, 0, W, H)
            g.strokeStyle = "rgba(210,240,255,0.22)"; g.lineWidth = 2
            for (var k = 0; k < 14; k++) { g.beginPath(); for (var x = 0; x <= W; x += 12) g.lineTo(x, k * 30 + Math.sin(x * 0.05 + t * 1.3 + k) * 8 + Math.sin(x * 0.11 - t) * 4); g.stroke() }
            for (var k2 = 0; k2 < 16; k2++) { g.beginPath(); for (var y = 0; y <= H; y += 12) g.lineTo(k2 * 30 + Math.sin(y * 0.05 + t * 1.1 + k2) * 8, y); g.stroke() }
            g.fillStyle = "#e8f4f8"; g.fillRect(0, H - 24, W, 24); g.strokeStyle = "rgba(10,50,90,0.3)"; g.lineWidth = 1; for (var tx = 0; tx < W; tx += 24) { g.beginPath(); g.moveTo(tx, H - 24); g.lineTo(tx, H); g.stroke() }
            for (var c = 0; c < 4; c++) { var bx = 160 + c * 74, top = (H - 30) - (H - 140) * p.cols[c].f / 100
                for (var b = 0; b < 12; b++) { var ph = ((t * 0.4 + b / 12 + c * 0.13) % 1), by = (H - 30) - ph * ((H - 30) - top), r = 3 + (b % 3) * 2
                    if (by < top) continue; g.strokeStyle = "rgba(230,248,255,0.8)"; g.lineWidth = 1.2; g.beginPath(); g.arc(bx + Math.sin(t * 2 + b) * 4, by, r, 0, Math.PI * 2); g.stroke() } }
            var rx = 110 + Math.sin(t * 0.5) * 10, ry = 34 + Math.sin(t * 0.8) * 4
            g.fillStyle = "rgba(255,255,255,0.18)"; g.beginPath(); g.ellipse(rx - 70, ry - 10, 140, 30); g.fill()
            for (var s2 = 0; s2 < 8; s2++) { g.strokeStyle = s2 % 2 ? "#f4f4f0" : "#e04a3a"; g.lineWidth = 14; g.beginPath(); g.ellipse(rx - 46, ry - 14, 92, 28)
                g.save(); g.beginPath(); g.moveTo(rx, ry); g.arc(rx, ry, 80, s2 * Math.PI / 4, (s2 + 1) * Math.PI / 4); g.closePath(); g.clip(); g.beginPath(); g.ellipse(rx - 46, ry - 14, 92, 28); g.stroke(); g.restore() }
            g.strokeStyle = "rgba(220,240,255,0.5)"; g.lineWidth = 1; g.beginPath(); g.moveTo(rx - 50, ry + 18); g.quadraticCurveTo(rx, ry + 30, rx + 50, ry + 18); g.stroke()
        }
    }
    Rectangle {   // depth tiles
        x: 16; y: 230; width: 128; height: 108; color: "#e8f4f8"; border.color: "#0a3c6e"; border.width: 2
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 0; text: Qt.formatTime(p.now, "HH:mm"); color: "#0a3c6e"; font.family: p.face; font.weight: Font.Black; font.pixelSize: 40 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 50; text: Qt.formatDate(p.now, "ddd d MMM").toUpperCase(); color: "#0a3c6e"; font.family: p.face; font.weight: Font.Bold; font.pixelSize: 13 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 70; text: "LOAD " + String(p.d.load || "0").split(" ")[0]; color: "#3c6e9a"; font.family: p.face; font.weight: Font.Bold; font.pixelSize: 11 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 86; text: P.uptime(p.d.uptime).toUpperCase(); color: "#3c6e9a"; font.family: p.face; font.weight: Font.Bold; font.pixelSize: 11 }
    }
    Repeater { model: p.cols
        Column { x: 160 + index * 74 - 30; y: 360; width: 60
            Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.n; color: "#deeefa"; font.family: p.face; font.weight: Font.Bold; font.pixelSize: 12 }
            Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.s; color: "#ffffff"; font.family: p.face; font.weight: Font.Bold; font.pixelSize: modelData.s.length > 6 ? 11 : 15 } } }
    Timer { interval: 60; running: p.motion; repeat: true; onTriggered: p.t += 0.06 }
}
