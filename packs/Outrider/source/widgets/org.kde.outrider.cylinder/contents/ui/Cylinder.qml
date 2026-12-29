import QtQuick
import "../code/parse.js" as P

// Deep space with a violet nebula and a dusty frontier moon. In front, a big six-chamber revolver cylinder seen end-on turns
// slowly while idle; each chamber holds a round that glows teal as brightly as its reading — processor, memory, graphics
// load, video memory used / total (disk and swap without a graphics card), load and disk or processes. The time is set in
// a leaning sci-fi face over the stars, with the date and uptime on a wanted-style bounty strip.
Item {
    id: o
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#e6eaf4"
    property color muted: "#828ca6"
    property color accent: "#3cdcd2"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Contrail One"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: o.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property int ncore: (d.cores && d.cores.length) ? d.cores.length : 1
    readonly property var rounds: [ { n: "CPU", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                    { n: "MEM", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                    gpu ? { n: "GPU", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "DISK", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                    gpu ? { n: "VRAM", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) },
                                    { n: "LOAD", f: v(100 * Number(String(d.load || "0").split(" ")[0]) / ncore), s: String(d.load || "0").split(" ")[0] },
                                    gpu ? { n: "DISK", f: v(d.disk), s: Math.round(v(d.disk)) + "%" } : { n: "PROCS", f: v(Number(d.procs || 0) / 6), s: String(d.procs || 0) } ]
    onTChanged: space.requestPaint()

    Canvas {
        id: space; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = o.t
            g.fillStyle = "#090b16"; g.fillRect(0, 0, W, H)
            var neb = g.createRadialGradient(330, 110, 10, 330, 110, 220); neb.addColorStop(0, "rgba(140,80,200,0.55)"); neb.addColorStop(0.5, "rgba(70,40,120,0.35)"); neb.addColorStop(1, "rgba(9,11,22,0)")
            g.fillStyle = neb; g.fillRect(0, 0, W, H)
            for (var s = 0; s < 90; s++) { var sx = (s * 97) % W, sy = (s * 57) % H, tw = 0.4 + 0.6 * Math.abs(Math.sin(t * 0.7 + s)); g.fillStyle = "rgba(255,255,255," + tw.toFixed(2) + ")"; g.fillRect(sx, sy, s % 7 ? 1 : 2, s % 7 ? 1 : 2) }
            var mg = g.createRadialGradient(60, 400, 10, 90, 430, 170); mg.addColorStop(0, "#c8a678"); mg.addColorStop(1, "#5a4030"); g.fillStyle = mg; g.beginPath(); g.arc(90, 440, 160, 0, Math.PI * 2); g.fill()
            g.fillStyle = "rgba(90,64,48,0.6)"; for (var c = 0; c < 5; c++) { g.beginPath(); g.arc(40 + c * 34, 330 + (c % 2) * 30, 6 + c % 3 * 4, 0, Math.PI * 2); g.fill() }
            var cx = 300, cy = 250, rot = o.motion ? t * 0.15 : 0
            g.fillStyle = "#5a606e"; g.beginPath(); g.arc(cx, cy, 112, 0, Math.PI * 2); g.fill()
            for (var f = 0; f < 6; f++) { var fa = rot + f * Math.PI / 3 + Math.PI / 6; g.fillStyle = "#3e434e"; g.beginPath(); g.arc(cx + 112 * Math.cos(fa), cy + 112 * Math.sin(fa), 16, 0, Math.PI * 2); g.fill() }
            g.fillStyle = "#8a90a0"; g.beginPath(); g.arc(cx, cy, 100, 0, Math.PI * 2); g.fill(); g.fillStyle = "#6a7080"; g.beginPath(); g.arc(cx, cy, 92, 0, Math.PI * 2); g.fill()
            for (var k = 0; k < 6; k++) { var a = rot + k * Math.PI / 3 - Math.PI / 2, hx = cx + 58 * Math.cos(a), hy = cy + 58 * Math.sin(a), fr = o.rounds[k].f / 100
                g.fillStyle = "#14161c"; g.beginPath(); g.arc(hx, hy, 26, 0, Math.PI * 2); g.fill()
                g.fillStyle = "#c8a050"; g.beginPath(); g.arc(hx, hy, 20, 0, Math.PI * 2); g.fill()
                var gl = g.createRadialGradient(hx, hy, 2, hx, hy, 18); gl.addColorStop(0, "rgba(160,255,250," + (0.3 + 0.7 * fr).toFixed(2) + ")"); gl.addColorStop(1, "rgba(60,220,210," + (0.15 + 0.6 * fr).toFixed(2) + ")")
                g.fillStyle = gl; g.beginPath(); g.arc(hx, hy, 15, 0, Math.PI * 2); g.fill() }
            g.fillStyle = "#2a2e36"; g.beginPath(); g.arc(cx, cy, 12, 0, Math.PI * 2); g.fill()
        }
    }
    Repeater { model: o.rounds
        Item { property real a: (o.motion ? o.t * 0.15 : 0) + index * Math.PI / 3 - Math.PI / 2
            x: 300 + 58 * Math.cos(a) - 22; y: 250 + 58 * Math.sin(a) - 12; width: 44; height: 24
            Text { anchors.horizontalCenter: parent.horizontalCenter; y: -1; text: modelData.n; color: "#0c1418"; font.family: o.face; font.pixelSize: 9 }
            Text { anchors.horizontalCenter: parent.horizontalCenter; y: 9; text: modelData.s; color: "#06100f"; font.family: o.face; font.pixelSize: modelData.s.length > 6 ? 8 : 11 } } }
    Text { x: 18; y: 6; text: Qt.formatTime(o.now, "HH:mm"); color: "#e6eaf4"; font.family: o.face; font.pixelSize: 66; font.italic: true }
    Text { x: 22; y: 84; text: Qt.formatDate(o.now, "dddd d MMMM").toUpperCase(); color: "#3cdcd2"; font.family: o.face; font.pixelSize: 14; font.letterSpacing: 2 }
    Rectangle { x: 18; y: 110; width: 150; height: 30; color: "#c8322e"; rotation: -3
        Text { anchors.centerIn: parent; text: "ADRIFT " + P.uptime(o.d.uptime).toUpperCase(); color: "#fff2e0"; font.family: o.face; font.pixelSize: 13; font.letterSpacing: 1 } }
    Timer { interval: 60; running: o.motion; repeat: true; onTriggered: o.t += 0.06 }
}
