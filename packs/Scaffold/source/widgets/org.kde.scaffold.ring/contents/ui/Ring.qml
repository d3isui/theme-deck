import QtQuick
import "../code/parse.js" as P

// The finale, in black and white. A giant steel launch-tower scaffold stands against a pale sky; at its foot a circus ring
// where a parade of small figures in white walk round hand in hand while idle — one figure for each processor core, the
// busy ones in black. A lone drummer boy leads them. Five pennants on the tower's guy-wires are hoisted as high as the
// readings — processor, memory, graphics load, video memory used / total (disk and swap without a graphics card) and load.
// The time is set in a big didone serif along the top.
Item {
    id: s
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#101010"
    property color muted: "#686866"
    property color accent: "#1e1e1e"
    property color link; property color neutral; property color negative; property color positive
    property string face: "DM Serif Display"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: s.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var cores: (d.cores && d.cores.length) ? d.cores.slice(0, 12) : [v(d.cpu)]
    readonly property real ncores: (d.cores && d.cores.length) ? d.cores.length : 1
    readonly property var flags: [ v(d.cpu), v(d.mem), gpu ? v(d.gpu) : v(d.disk), gpu ? v(P.vramPct(d)) : (Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0), Math.min(100, 100 * parseFloat(String(d.load || "0").split(" ")[0]) / ncores) ]
    onTChanged: scene.requestPaint()

    Canvas {
        id: scene; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = s.t
            var sky = g.createLinearGradient(0, 0, 0, H); sky.addColorStop(0, "#f4f4f2"); sky.addColorStop(1, "#c8c8c6"); g.fillStyle = sky; g.fillRect(0, 0, W, H)
            var tx = W * 0.6, tw = 80, top = 90, bot = 330
            g.strokeStyle = "#2a2a2a"; g.lineWidth = 2
            g.beginPath(); g.moveTo(tx - tw / 2, bot); g.lineTo(tx - 16, top); g.moveTo(tx + tw / 2, bot); g.lineTo(tx + 16, top); g.stroke()
            for (var k = 0; k < 12; k++) { var y1 = bot - k * 20, y2 = y1 - 20, f1 = (bot - y1) / (bot - top), f2 = (bot - y2) / (bot - top)
                var l1 = tx - tw / 2 + (tw / 2 - 16) * f1, r1 = tx + tw / 2 - (tw / 2 - 16) * f1, l2 = tx - tw / 2 + (tw / 2 - 16) * f2, r2 = tx + tw / 2 - (tw / 2 - 16) * f2
                g.lineWidth = 1; g.beginPath(); g.moveTo(l1, y1); g.lineTo(r1, y1); g.moveTo(l1, y1); g.lineTo(r2, y2); g.moveTo(r1, y1); g.lineTo(l2, y2); g.stroke() }
            g.fillStyle = "#2a2a2a"; g.fillRect(tx - 20, top - 10, 40, 10)
            for (var p = 0; p < 5; p++) { var gx = 20 + p * 46, f = s.flags[p] / 100, py = top + 200 - 170 * f
                g.strokeStyle = "rgba(40,40,40,0.5)"; g.lineWidth = 0.8; g.beginPath(); g.moveTo(tx - 10, top); g.lineTo(gx, bot); g.stroke()
                var px = gx + (tx - 10 - gx) * (bot - py) / (bot - top)
                g.fillStyle = p === 0 ? "#b41e1e" : "#101010"; g.beginPath(); g.moveTo(px, py); g.lineTo(px - 16, py + 5 + (s.motion ? Math.sin(t * 5 + p) : 0)); g.lineTo(px, py + 10); g.closePath(); g.fill() }
            var cx = W * 0.4, cy = 370, rx = 150, ry = 34
            g.fillStyle = "#e0e0dc"; g.beginPath(); g.ellipse(cx - rx, cy - ry, rx * 2, ry * 2); g.fill(); g.strokeStyle = "#101010"; g.lineWidth = 3; g.stroke()
            var n = Math.max(6, s.cores.length)
            for (var i = 0; i < n; i++) { var a = t * 0.6 + i / n * 2 * Math.PI, fx = cx + (rx - 14) * Math.cos(a), fy = cy + (ry - 6) * Math.sin(a), busy = i < s.cores.length && s.v(s.cores[i]) > 25
                var col = busy ? "#101010" : "#fafaf8"
                g.fillStyle = col; g.strokeStyle = "#101010"; g.lineWidth = 1; g.beginPath(); g.arc(fx, fy - 22, 4, 0, 2 * Math.PI); g.fill(); g.stroke()
                g.beginPath(); g.moveTo(fx - 5, fy); g.lineTo(fx + 5, fy); g.lineTo(fx + 3, fy - 18); g.lineTo(fx - 3, fy - 18); g.closePath(); g.fill(); g.stroke()
                g.beginPath(); g.moveTo(fx - 3, fy - 14); g.lineTo(fx - 9, fy - 8); g.moveTo(fx + 3, fy - 14); g.lineTo(fx + 9, fy - 8); g.stroke() }
            var dx = cx + (rx - 14) * Math.cos(t * 0.6 - 0.35), dy = cy + (ry - 6) * Math.sin(t * 0.6 - 0.35)
            g.fillStyle = "#b41e1e"; g.fillRect(dx - 5, dy - 10, 10, 8); g.fillStyle = "#fafaf8"; g.beginPath(); g.ellipse(dx - 5, dy - 12, 10, 3); g.fill()
        }
    }
    Text { x: 20; y: 4; text: Qt.formatTime(s.now, "h:mm"); color: "#101010"; font.family: s.face; font.pixelSize: 72 }
    Text { x: 22; y: 86; text: Qt.formatDate(s.now, "dddd d MMMM"); color: "#4a4a48"; font.family: s.face; font.italic: true; font.pixelSize: 17 }
    Column { x: parent.width - 96; y: 120; spacing: 1
        Repeater { model: [ ["cpu", P.pct(s.d.cpu) + "%"], ["mem", P.pct(s.d.mem) + "%"], s.gpu ? ["gpu", P.pct(s.d.gpu) + "%"] : ["disk", P.pct(s.d.disk) + "%"], s.gpu ? ["vram", P.vram(s.d)] : ["swap", P.bytes(s.d.swapUsed, 1)], ["load", String(s.d.load || "0").split(" ")[0]] ]
            Text { text: modelData[0] + "  " + modelData[1]; color: index === 0 ? "#b41e1e" : "#202020"; font.family: s.face; font.pixelSize: 15 } } }
    Timer { interval: 60; running: s.motion; repeat: true; onTriggered: s.t += 0.03 }
}
