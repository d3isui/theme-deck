import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A scrappy roadside candy stand, drawn in ink that never sits still (the lines re-wobble a few times a second, like
// hand-drawn animation). The time is on a hand-painted sign; each reading is a glass jar holding one jawbreaker for
// every ten percent.
Item {
    id: j
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#18141e"
    property color muted: "#606478"
    property color accent: "#e22828"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Gochi Hand"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: 330
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: j.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    property int boil: 0
    Timer { interval: 180; running: j.visible && j.motion; repeat: true; onTriggered: { j.boil = (j.boil + 1) % 3; art.requestPaint() } }
    onDChanged: art.requestPaint()
    onNowChanged: art.requestPaint()
    readonly property var jars: [
        { n: "CPU", s: P.pct(d.cpu) + "%", f: v(d.cpu) },
        { n: "MEMORY", s: P.pct(d.mem) + "%", f: v(d.mem) }
    ].concat(P.hasGpu(d) ? [
        { n: "GRAPHICS", s: P.pct(d.gpu) + "%", f: v(d.gpu) },
        { n: "VIDEO MEM", s: P.vram(d).replace(/\.0G/g, "G").replace(/G/g, "").replace(" / ", "/") + " GB", f: v(P.vramPct(d)) }] : [])

    Canvas {
        id: art
        anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, seed = 3 + j.boil * 101, first = true
            function r() { seed = (seed * 16807) % 2147483647; return seed / 2147483647 - 0.5 }
            function wl(x0, y0, x1, y1) { var n = Math.max(2, Math.round(Math.hypot(x1 - x0, y1 - y0) / 14)); if (first) g.moveTo(x0 + r() * 1.6, y0 + r() * 1.6); else g.lineTo(x0 + r() * 1.6, y0 + r() * 1.6); first = false
                for (var i = 1; i <= n; i++) g.lineTo(x0 + (x1 - x0) * i / n + r() * 1.6, y0 + (y1 - y0) * i / n + r() * 1.6) }
            g.lineWidth = 2.6; g.strokeStyle = "#18141e"; g.lineJoin = "round"; g.lineCap = "round"
            // the sign
            g.fillStyle = "#f4d9a0"; g.beginPath(); first = true; wl(20, 12, W - 20, 8); wl(W - 20, 8, W - 24, 96); wl(W - 24, 96, 24, 100); wl(24, 100, 20, 12); g.fill(); g.stroke()
            g.font = "72px '" + j.face + "'"; g.fillStyle = "#e22828"; g.textAlign = "center"; g.fillText(Qt.formatTime(j.now, "h:mm"), W / 2 - 40 + r() * 2, 80)
            g.font = "22px '" + j.face + "'"; g.fillStyle = "#18141e"; g.fillText("25¢", W - 68, 46); g.fillText(Qt.formatDate(j.now, "ddd d"), W - 68, 76)
            g.strokeStyle = j.text   // the jars
            var n = j.jars.length, jw = Math.min(88, (W - 40) / n - 14), cols = ["#e22828", "#ffd628", "#78c83c", "#5aa0f0", "#c86ae6", "#ff8c32"]
            for (var k = 0; k < n; k++) {
                var x = 20 + k * ((W - 40) / n) + ((W - 40) / n - jw) / 2, y = 128, h = 120
                g.fillStyle = "rgba(200,230,255,0.35)"; g.beginPath(); first = true; wl(x, y, x + jw, y); wl(x + jw, y, x + jw, y + h); wl(x + jw, y + h, x, y + h); wl(x, y + h, x, y); g.fill(); g.stroke()
                g.fillStyle = "#8a8ca8"; g.beginPath(); first = true; wl(x - 4, y - 12, x + jw + 4, y - 12); wl(x + jw + 4, y - 12, x + jw + 4, y); wl(x + jw + 4, y, x - 4, y); wl(x - 4, y, x - 4, y - 12); g.fill(); g.stroke()
                var balls = Math.round(j.jars[k].f / 10), br = jw / 6.5
                for (var b = 0; b < balls; b++) {
                    var bx = x + br + 4 + (b % 3) * (br * 2 + 1) + (Math.floor(b / 3) % 2 ? br * 0.5 : 0), by = y + h - br - 4 - Math.floor(b / 3) * (br * 1.8)
                    if (bx + br > x + jw - 2) bx -= br
                    g.fillStyle = cols[(b + k) % cols.length]; g.beginPath(); g.arc(bx + r(), by + r(), br, 0, 2 * Math.PI); g.fill(); g.lineWidth = 1.6; g.stroke(); g.lineWidth = 2.6
                    g.fillStyle = "rgba(255,255,255,0.8)"; g.beginPath(); g.arc(bx - br * 0.35, by - br * 0.4, br * 0.2, 0, 2 * Math.PI); g.fill()
                }
                g.font = "20px '" + j.face + "'"; g.fillStyle = j.text; g.fillText(j.jars[k].n, x + jw / 2, y + h + 24)
                g.font = "18px '" + j.face + "'"; g.fillStyle = j.accent; g.fillText(j.jars[k].s, x + jw / 2, y + h + 44)
            }
        }
    }
}
