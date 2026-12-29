import QtQuick
import "../code/parse.js" as P

// A summer meadow in northern France, quiet and wide: poppies nodding in the breeze while idle, a lark climbing and
// hovering high in the blue, a line of poplars along a river. Four rows of the field bloom with poppies — more of them open
// the higher the reading — for processor, memory, graphics load and video memory used / total (disk and swap without a
// graphics card). A folded letter in the grass carries the time, date, load and uptime.
Item {
    id: p
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#24281e"
    property color muted: "#6e7260"
    property color accent: "#d22824"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Arapey"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: p.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var rows: [ { n: "processor", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                  { n: "memory", f: v(d.mem), s: P.bytes(d.memUsed, 1) + " / " + P.bytes(d.memTotal, 0) },
                                  gpu ? { n: "graphics", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                  gpu ? { n: "video memory", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onTChanged: field.requestPaint()

    Canvas {
        id: field; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = p.t
            var sky = g.createLinearGradient(0, 0, 0, 150); sky.addColorStop(0, "#94b8d4"); sky.addColorStop(1, "#e8eee8"); g.fillStyle = sky; g.fillRect(0, 0, W, H)
            g.fillStyle = "#5a7046"; for (var q = 0; q < 10; q++) { var qx = 20 + q * 46; g.beginPath(); g.ellipse(qx - 8, 70 + (q % 2) * 6, 16, 70); g.fill() }
            g.fillStyle = "#8ca064"; g.fillRect(0, 140, W, H - 140)
            var lx = 300 + Math.sin(t * 0.3) * 40, ly = 40 + Math.sin(t * 1.7) * 6, fl = Math.sin(t * 14) * 4
            g.strokeStyle = "#5a4a3a"; g.lineWidth = 1.6; g.beginPath(); g.moveTo(lx - 8, ly + fl); g.lineTo(lx, ly); g.lineTo(lx + 8, ly + fl); g.stroke()
            for (var r = 0; r < 4; r++) { var n = Math.max(2, Math.round(p.rows[r].f / 100 * 22)), y = 172 + r * 62
                for (var i = 0; i < 22; i++) { var x = 30 + i * 18 + (r % 2) * 9, sw = p.motion ? Math.sin(t * 1.6 + i * 0.5 + r) * 3 : 0
                    g.strokeStyle = "#4a6a34"; g.lineWidth = 1; g.beginPath(); g.moveTo(x, y + 30); g.quadraticCurveTo(x, y + 14, x + sw, y); g.stroke()
                    if (i < n) { g.fillStyle = "#d22824"; g.beginPath(); g.arc(x + sw - 3, y, 4.2, 0, Math.PI * 2); g.arc(x + sw + 3, y, 4.2, 0, Math.PI * 2); g.arc(x + sw, y - 3, 4.2, 0, Math.PI * 2); g.fill()
                        g.fillStyle = "#1a1410"; g.beginPath(); g.arc(x + sw, y - 0.5, 1.6, 0, Math.PI * 2); g.fill() }
                    else { g.fillStyle = "#6a8a46"; g.beginPath(); g.ellipse(x + sw - 2, y - 4, 4, 7); g.fill() } } }
        }
    }
    Repeater { model: p.rows
        Rectangle { x: 14; y: 196 + index * 62; width: lab.width + 16; height: 20; radius: 3; color: "#f6f2e4"; opacity: 0.9
            Text { id: lab; x: 8; anchors.verticalCenter: parent.verticalCenter; text: modelData.n + "  " + modelData.s; color: "#24281e"; font.family: p.face; font.pixelSize: 14 } } }
    Rectangle {   // the letter
        x: 16; y: 14; width: 220; height: 116; color: "#f8f4e8"; rotation: -2; border.color: "#d8ceb4"
        Text { x: 14; y: 2; text: Qt.formatTime(p.now, "h:mm"); color: "#24281e"; font.family: p.face; font.pixelSize: 54 }
        Text { x: 14; y: 62; text: Qt.formatDate(p.now, "dddd d MMMM"); color: "#4a4e3e"; font.family: p.face; font.italic: true; font.pixelSize: 16 }
        Text { x: 14; y: 86; text: "load " + String(p.d.load || "0").split(" ")[0] + "  ·  " + P.uptime(p.d.uptime) + " since I wrote"; color: "#6e7260"; font.family: p.face; font.italic: true; font.pixelSize: 13 }
    }
    Timer { interval: 70; running: p.motion; repeat: true; onTriggered: p.t += 0.07 }
}
