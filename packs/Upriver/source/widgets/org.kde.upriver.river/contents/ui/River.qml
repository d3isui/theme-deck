import QtQuick
import "../code/parse.js" as P

// A jungle river at dusk: a huge low sun, black palms on both banks, the water catching orange. A small patrol boat noses
// upstream while idle and helicopters cross the sky in silhouette — one for each busy processor core. Coloured smoke drifts
// up from the trees. Along the bottom, the boat's plate of instruments: processor, memory, graphics load and video memory
// used / total (disk and swap without a graphics card), with the time stencilled large above and load and uptime beside it.
Item {
    id: r
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#fadebe"
    property color muted: "#b48260"
    property color accent: "#faaa3c"
    property color link; property color neutral; property color negative; property color positive
    property string face: "League Gothic"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: r.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var cores: (d.cores && d.cores.length) ? d.cores : [v(d.cpu)]
    readonly property var plate: [ { n: "CPU", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                   { n: "MEM", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                   gpu ? { n: "GPU", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "DISK", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                   gpu ? { n: "VRAM", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onTChanged: scene.requestPaint()

    Canvas {
        id: scene; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = r.t
            var sky = g.createLinearGradient(0, 0, 0, 260); sky.addColorStop(0, "#5a1a0c"); sky.addColorStop(0.55, "#d85a1e"); sky.addColorStop(1, "#f8a83c"); g.fillStyle = sky; g.fillRect(0, 0, W, 260)
            g.fillStyle = "rgba(255,200,110,0.9)"; g.beginPath(); g.arc(W / 2 + 40, 200, 70, 0, Math.PI * 2); g.fill()
            for (var s = 0; s < 3; s++) { var sx = 80 + s * 130, sy = 190 - ((t * 6 + s * 40) % 140), al = 0.25 * (1 - ((t * 6 + s * 40) % 140) / 140)
                g.fillStyle = "rgba(" + ["190,120,160", "150,170,120", "200,150,90"][s] + "," + al.toFixed(2) + ")"; g.beginPath(); g.arc(sx + Math.sin(t + s) * 10, sy, 26 + (190 - sy) * 0.3, 0, Math.PI * 2); g.fill() }
            g.fillStyle = "#3a1a0a"; g.fillRect(0, 250, W, 70)
            var wv = g.createLinearGradient(0, 250, 0, 320); wv.addColorStop(0, "rgba(248,168,60,0.6)"); wv.addColorStop(1, "rgba(120,40,10,0.2)"); g.fillStyle = wv; g.fillRect(0, 250, W, 70)
            g.fillStyle = "#100a06"
            g.beginPath(); g.moveTo(0, 262); for (var x = 0; x <= W; x += 20) g.lineTo(x, 236 + Math.sin(x * 0.07) * 8 + (x % 40 ? 6 : 0)); g.lineTo(W, 262); g.closePath(); g.fill()
            function palm(px, py, h, lean) { g.strokeStyle = "#100a06"; g.lineWidth = 4; g.beginPath(); g.moveTo(px, py); g.quadraticCurveTo(px + lean * 0.4, py - h * 0.6, px + lean, py - h); g.stroke()
                g.lineWidth = 3; for (var f = 0; f < 6; f++) { var a = -Math.PI / 2 + (f - 2.5) * 0.55; g.beginPath(); g.moveTo(px + lean, py - h); g.quadraticCurveTo(px + lean + Math.cos(a) * 20, py - h + Math.sin(a) * 14 - 6, px + lean + Math.cos(a) * 36, py - h + Math.sin(a) * 20 + 14); g.stroke() } }
            palm(30, 250, 130, 20); palm(70, 252, 90, -10); palm(400, 250, 140, -24); palm(440, 252, 100, 10)
            var busy = Math.max(1, r.cores.filter(function (c) { return r.v(c) > 20 }).length)
            g.fillStyle = "#100a06"
            for (var h = 0; h < Math.min(busy, 5); h++) { var hx = ((t * 18 + h * 110 + 120) % (W + 120)) - 60, hy = 50 + h * 26
                g.beginPath(); g.ellipse(hx - 14, hy - 5, 28, 11); g.fill(); g.fillRect(hx + 10, hy - 2, 26, 3); g.fillRect(hx - 22, hy - 10, 44, 1.6); g.fillRect(hx - 8, hy + 7, 18, 1.4) }
            var bx = ((t * 3) % (W + 100)) - 50   // the boat
            g.fillStyle = "#1a120a"; g.beginPath(); g.moveTo(bx - 30, 290); g.lineTo(bx + 34, 290); g.lineTo(bx + 26, 300); g.lineTo(bx - 26, 300); g.closePath(); g.fill(); g.fillRect(bx - 10, 280, 20, 10)
            g.strokeStyle = "rgba(255,200,120,0.6)"; g.lineWidth = 1; g.beginPath(); g.moveTo(bx - 30, 302); g.lineTo(bx - 70, 306); g.stroke()
        }
    }
    Text { x: 18; y: 2; text: Qt.formatTime(r.now, "HH:mm"); color: "#fff0d8"; font.family: r.face; font.pixelSize: 96; style: Text.Raised; styleColor: "#3a1206" }
    Column { x: 22; y: 108; spacing: 0
        Text { text: Qt.formatDate(r.now, "dddd d MMMM").toUpperCase(); color: "#ffe6c0"; font.family: r.face; font.pixelSize: 20; font.letterSpacing: 2 }
        Text { text: "LOAD " + String(r.d.load || "0").split(" ")[0] + "   UP RIVER " + P.uptime(r.d.uptime).toUpperCase(); color: "#ffd8a8"; font.family: r.face; font.pixelSize: 16; font.letterSpacing: 2 } }
    Rectangle {
        x: 0; y: 322; width: parent.width; height: 118; color: "#2a2216"; border.color: "#0e0a06"
        Row { x: 14; y: 12; spacing: 14
            Repeater { model: r.plate
                Rectangle { width: 98; height: 94; radius: 3; color: "#4a4030"; border.color: "#1a140c"
                    Text { x: 8; y: 4; text: modelData.n; color: "#e8c890"; font.family: r.face; font.pixelSize: 18; font.letterSpacing: 2 }
                    Text { x: 8; y: 26; text: modelData.s; color: "#fff0d8"; font.family: r.face; font.pixelSize: modelData.s.length > 8 ? 18 : 30 }
                    Rectangle { x: 8; y: 74; width: 82; height: 8; color: "#1a140c"
                        Rectangle { width: parent.width * modelData.f / 100; height: parent.height; color: modelData.f > 85 ? "#f03c1e" : "#faaa3c"
                            Behavior on width { enabled: r.motion; NumberAnimation { duration: 600 } } } } } } }
    }
    Timer { interval: 60; running: r.motion; repeat: true; onTriggered: r.t += 0.06 }
}
