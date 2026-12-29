import QtQuick
import "../code/parse.js" as P

// A city at night from a rooftop. Five towers stand against low clouds, each lit with as many windows as its reading —
// processor, memory, graphics load, video memory used / total (disk and swap without a graphics card) and the load. One
// building in the middle burns, its fire as fierce as the processor is busy, and a searchlight sweeps the clouds while idle.
// The time is set in tall condensed capitals over the skyline.
Item {
    id: s
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#d6dee8"
    property color muted: "#748292"
    property color accent: "#f06e1e"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Big Shoulders Display"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: s.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property real cores: (d.cores && d.cores.length) ? d.cores.length : 1
    readonly property var towers: [
        { n: "CPU", f: v(d.cpu), s: P.pct(d.cpu) + "%" }, { n: "MEM", f: v(d.mem), s: P.pct(d.mem) + "%" },
        gpu ? { n: "GPU", f: v(d.gpu), s: P.pct(d.gpu) + "%" } : { n: "DISK", f: v(d.disk), s: P.pct(d.disk) + "%" },
        gpu ? { n: "VRAM", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) },
        { n: "LOAD", f: Math.min(100, 100 * parseFloat(String(d.load || "0").split(" ")[0]) / cores), s: String(d.load || "0").split(" ")[0] } ]
    onTChanged: city.requestPaint()

    Canvas {
        id: city; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = s.t
            var sky = g.createLinearGradient(0, 0, 0, H); sky.addColorStop(0, "#0a0e16"); sky.addColorStop(0.6, "#1a2434"); sky.addColorStop(1, "#2a2420"); g.fillStyle = sky; g.fillRect(0, 0, W, H)
            var ang = -Math.PI / 2 + 0.6 * Math.sin(t * 0.5), lx = W * 0.82, ly = H   // searchlight
            var beam = g.createLinearGradient(lx, ly, lx + 500 * Math.cos(ang), ly + 500 * Math.sin(ang)); beam.addColorStop(0, "rgba(220,230,240,0.35)"); beam.addColorStop(1, "rgba(220,230,240,0)")
            g.fillStyle = beam; g.beginPath(); g.moveTo(lx, ly); g.lineTo(lx + 520 * Math.cos(ang - 0.06), ly + 520 * Math.sin(ang - 0.06)); g.lineTo(lx + 520 * Math.cos(ang + 0.06), ly + 520 * Math.sin(ang + 0.06)); g.closePath(); g.fill()
            g.fillStyle = "rgba(90,100,116,0.35)"; for (var c = 0; c < 5; c++) { g.beginPath(); g.ellipse((c * 120 + t * 6) % (W + 160) - 120, 20 + c * 12, 160, 36); g.fill() }
            var fx = W / 2, fy = 250, fire = s.towers[0].f / 100
            var glow = g.createRadialGradient(fx, fy, 0, fx, fy, 160); glow.addColorStop(0, "rgba(240,110,30," + (0.2 + 0.5 * fire) + ")"); glow.addColorStop(1, "rgba(240,110,30,0)"); g.fillStyle = glow; g.fillRect(0, 0, W, H)
            var bw = 70, xs = [20, 100, 0, 300, 380]
            for (var i = 0; i < 5; i++) { if (i === 2) continue
                var x = xs[i], h = 150 + (i * 37) % 70, top = H - 60 - h
                g.fillStyle = "#121822"; g.fillRect(x, top, bw, h + 60)
                var rows = Math.floor(h / 14), cols = 4, lit = Math.round(rows * cols * s.towers[i].f / 100)
                for (var r = 0; r < rows; r++) for (var q = 0; q < cols; q++) { var idx = r * cols + q, on = (rows * cols - 1 - idx) < lit
                    g.fillStyle = on ? "rgba(255,200,110,0.9)" : "rgba(60,74,92,0.6)"; g.fillRect(x + 8 + q * 15, top + 8 + r * 14, 8, 6) }
                g.fillStyle = "#8a96a6"; g.font = "bold 14px '" + s.face + "'"; g.textAlign = "center"; g.fillText(s.towers[i].n + " " + s.towers[i].s, x + bw / 2, top - 8) }
            g.fillStyle = "#121822"; g.fillRect(fx - 44, fy - 30, 88, H)   // the burning building
            for (var k = 0; k < 7; k++) { var hgt = (30 + 70 * fire) * (0.6 + 0.4 * Math.abs(Math.sin(t * (3 + k) + k))), xx = fx - 36 + k * 12
                var fg = g.createLinearGradient(0, fy - 30 - hgt, 0, fy - 20); fg.addColorStop(0, "rgba(255,210,120,0)"); fg.addColorStop(0.5, "rgba(250,140,40,0.9)"); fg.addColorStop(1, "rgba(220,70,20,0.95)")
                g.fillStyle = fg; g.beginPath(); g.moveTo(xx - 9, fy - 20); g.quadraticCurveTo(xx - 3, fy - 30 - hgt * 0.5, xx + 3 * Math.sin(t * 5 + k), fy - 30 - hgt); g.quadraticCurveTo(xx + 6, fy - 30 - hgt * 0.4, xx + 9, fy - 20); g.closePath(); g.fill() }
            for (var w = 0; w < 6; w++) { g.fillStyle = "rgba(255,150,60," + (0.4 + 0.5 * fire) + ")"; g.fillRect(fx - 30 + (w % 3) * 24, fy + 10 + Math.floor(w / 3) * 26, 12, 14) }
            g.fillStyle = "#e6eef6"; g.font = "bold 14px '" + s.face + "'"; g.textAlign = "center"; g.fillText("CPU " + s.towers[0].s, fx, H - 70)
            g.fillStyle = "#0a0e16"; g.fillRect(0, H - 48, W, 48)
        }
    }
    Text { x: 22; y: 10; text: Qt.formatTime(s.now, "HH:mm"); color: "#eef2f6"; font.family: s.face; font.weight: Font.ExtraBold; font.pixelSize: 86 }
    Text { x: 26; y: 104; text: Qt.formatDate(s.now, "dddd d MMMM").toUpperCase(); color: "#8a96a6"; font.family: s.face; font.weight: Font.Bold; font.pixelSize: 16; font.letterSpacing: 3 }
    Timer { interval: 60; running: s.motion; repeat: true; onTriggered: s.t += 0.03 }
}
