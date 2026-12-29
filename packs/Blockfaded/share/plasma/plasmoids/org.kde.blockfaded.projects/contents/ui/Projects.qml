import QtQuick
import "../code/parse.js" as P

// Identical brick tower blocks in faded sepia with a bridge hazy behind them, the whole picture slowly fading in and out of
// a double exposure while idle. Four of the towers stand taller than the rest, each as high as its reading — processor,
// memory, graphics load and video memory used / total (disk and swap without a graphics card) — and lit windows fill the
// blocks as memory is used. A cassette tape in the corner carries the time and date on its label, with load and uptime.
Item {
    id: p
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#322418"
    property color muted: "#7c6854"
    property color accent: "#8c5a32"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Schibsted Grotesk"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: p.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var towers: [ { n: "CPU", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                    { n: "MEM", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                    gpu ? { n: "GPU", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "DISK", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                    gpu ? { n: "VRAM", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onTowersChanged: city.requestPaint()

    Canvas {
        id: city; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height
            var gr = g.createLinearGradient(0, 0, 0, H); gr.addColorStop(0, "#e8d8bc"); gr.addColorStop(1, "#b49674"); g.fillStyle = gr; g.fillRect(0, 0, W, H)
            g.strokeStyle = "rgba(120,96,70,0.4)"; g.lineWidth = 3; g.beginPath(); g.moveTo(0, 150); g.quadraticCurveTo(W / 2, 90, W, 150); g.stroke()
            for (var c = 0; c < 9; c++) { g.lineWidth = 1; g.beginPath(); g.moveTo(c * 56, 150 - Math.sin(c / 8 * Math.PI) * 44); g.lineTo(c * 56, 170); g.stroke() }
            var lit = p.v(p.d.mem) / 100
            for (var b = 0; b < 8; b++) { var bx = 10 + b * 56, mi = [1, 3, 5, 7].indexOf(b), h = mi >= 0 ? 110 + 160 * p.towers[mi].f / 100 : 130, by = 330 - h
                g.fillStyle = mi >= 0 ? "#7a5038" : "#8c664c"; g.fillRect(bx, by, 46, h)
                for (var r = 0; r < Math.floor(h / 14); r++) for (var cc = 0; cc < 3; cc++) { var on = ((r * 3 + cc + b * 7) % 10) / 10 < lit
                    g.fillStyle = on ? "rgba(250,220,150,0.9)" : "rgba(60,40,28,0.6)"; g.fillRect(bx + 6 + cc * 13, by + 6 + r * 14, 8, 8) } }
            g.fillStyle = "#9a7c5c"; g.fillRect(0, 330, W, H - 330)
            g.fillStyle = "rgba(255,240,210,0.25)"; g.beginPath(); g.arc(W * 0.6, 160, 170, 0, Math.PI * 2); g.fill()
            for (var n = 0; n < 400; n++) { g.fillStyle = "rgba(60,40,20,0.08)"; g.fillRect((n * 97) % W, (n * 61) % H, 2, 2) }
        }
    }
    Rectangle { anchors.fill: parent; color: "#f0e0c4"; opacity: p.motion ? 0.12 + 0.1 * Math.sin(p.t * 0.4) : 0.15 }
    Repeater { model: p.towers
        Column { x: 10 + [1, 3, 5, 7][index] * 56; y: 336; width: 46
            Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.n; color: "#f6ecda"; font.family: p.face; font.weight: Font.Bold; font.pixelSize: 11 }
            Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.s; color: "#f6ecda"; font.family: p.face; font.weight: Font.Bold; font.pixelSize: modelData.s.length > 6 ? 10 : 13 } } }
    Rectangle {   // cassette
        x: 14; y: 14; width: 200; height: 120; radius: 6; color: "#282422"; border.color: "#141210"; border.width: 2
        Rectangle { x: 10; y: 10; width: 180; height: 62; radius: 3; color: "#ece2cc"
            Text { x: 8; y: 0; text: Qt.formatTime(p.now, "HH:mm"); color: "#322418"; font.family: p.face; font.weight: Font.Black; font.pixelSize: 38 }
            Text { x: 8; y: 42; text: Qt.formatDate(p.now, "ddd d MMM").toUpperCase() + " · SIDE A"; color: "#8c5a32"; font.family: p.face; font.weight: Font.Bold; font.pixelSize: 11 } }
        Rectangle { x: 44; y: 80; width: 112; height: 28; radius: 14; color: "#141210"
            Rectangle { x: 8; y: 4; width: 20; height: 20; radius: 10; color: "#ece2cc"; rotation: p.motion ? p.t * 60 : 0; Rectangle { anchors.centerIn: parent; width: 3; height: 14; color: "#141210" } }
            Rectangle { x: 84; y: 4; width: 20; height: 20; radius: 10; color: "#ece2cc"; rotation: p.motion ? p.t * 60 : 0; Rectangle { anchors.centerIn: parent; width: 3; height: 14; color: "#141210" } } }
    }
    Text { x: 228; y: 20; text: "LOAD " + String(p.d.load || "0").split(" ")[0]; color: "#322418"; font.family: p.face; font.weight: Font.Bold; font.pixelSize: 13 }
    Text { x: 228; y: 38; text: "ON " + P.uptime(p.d.uptime).toUpperCase(); color: "#322418"; font.family: p.face; font.weight: Font.Bold; font.pixelSize: 13 }
    Timer { interval: 100; running: p.motion; repeat: true; onTriggered: p.t += 0.1 }
}
