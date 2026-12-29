import QtQuick
import "../code/parse.js" as P

// A little wooden footbridge over a slow stream in a pencil-and-watercolour wood. Sticks drift under the bridge and out
// the other side while idle — a new one for each busy processor core — and a red balloon bobs above the trees. On the
// bank sit four honey pots, filled to their readings: processor, memory, graphics load and video memory used / total (disk
// and swap without a graphics card). The time and date are pencilled on a wooden sign, with load and uptime.
Item {
    id: h
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#3c362e"
    property color muted: "#827a6c"
    property color accent: "#c8821e"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Short Stack"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: h.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var cores: (d.cores && d.cores.length) ? d.cores : [v(d.cpu)]
    readonly property var pots: [ { n: "processor", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                  { n: "memory", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                  gpu ? { n: "graphics", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                  gpu ? { n: "video mem.", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onTChanged: wood.requestPaint()

    Canvas {
        id: wood; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = h.t
            g.fillStyle = "#faf4e4"; g.fillRect(0, 0, W, H)
            g.fillStyle = "rgba(150,180,110,0.35)"; for (var k = 0; k < 9; k++) { g.beginPath(); g.arc(30 + k * 52, 70 + (k % 3) * 14, 46, 0, Math.PI * 2); g.fill() }
            g.strokeStyle = "rgba(90,84,76,0.6)"; g.lineWidth = 1; for (var tr = 0; tr < 9; tr++) { g.beginPath(); g.moveTo(30 + tr * 52, 110); g.lineTo(32 + tr * 52, 190); g.stroke() }
            g.fillStyle = "rgba(170,200,220,0.55)"; g.beginPath(); g.moveTo(0, 210); g.quadraticCurveTo(W / 2, 190, W, 214); g.lineTo(W, 270); g.quadraticCurveTo(W / 2, 250, 0, 274); g.closePath(); g.fill()
            var busy = Math.max(1, h.cores.filter(function (c) { return h.v(c) > 20 }).length)
            g.strokeStyle = "#8a6a44"; g.lineWidth = 3
            for (var s = 0; s < Math.min(busy, 6); s++) { var sx = ((t * 12 + s * 90) % (W + 60)) - 30, sy = 226 + (s % 3) * 12 + Math.sin(t + s) * 2; g.beginPath(); g.moveTo(sx - 12, sy); g.lineTo(sx + 12, sy - 2); g.stroke() }
            g.fillStyle = "#c8a878"; g.fillRect(150, 196, 170, 12); g.strokeStyle = "rgba(90,84,76,0.8)"; g.lineWidth = 1.2; g.strokeRect(150, 196, 170, 12)
            for (var r = 0; r < 8; r++) { g.beginPath(); g.moveTo(156 + r * 22, 196); g.lineTo(156 + r * 22, 170); g.stroke() }
            g.beginPath(); g.moveTo(150, 172); g.lineTo(320, 172); g.stroke(); g.beginPath(); g.moveTo(150, 208); g.lineTo(150, 240); g.moveTo(320, 208); g.lineTo(320, 240); g.stroke()
            var bx = 380 + Math.sin(t * 0.5) * 14, by = 40 + Math.sin(t * 0.8) * 8
            g.fillStyle = "rgba(220,70,60,0.85)"; g.beginPath(); g.ellipse(bx - 14, by - 18, 28, 34); g.fill(); g.strokeStyle = "rgba(90,84,76,0.7)"; g.beginPath(); g.moveTo(bx, by + 16); g.quadraticCurveTo(bx - 8, by + 50, bx + 4, by + 80); g.stroke()
        }
    }
    Rectangle {   // the sign
        x: 18; y: 16; width: 200; height: 100; radius: 4; color: "#d8b888"; border.color: "#8a6a44"; border.width: 2; rotation: -2
        Text { x: 12; y: 0; text: Qt.formatTime(h.now, "h:mm"); color: "#3c362e"; font.family: h.face; font.pixelSize: 48 }
        Text { x: 12; y: 58; text: Qt.formatDate(h.now, "dddd d MMMM"); color: "#5a4c3a"; font.family: h.face; font.pixelSize: 13 }
        Text { x: 12; y: 76; text: "load " + String(h.d.load || "0").split(" ")[0] + " · up " + P.uptime(h.d.uptime); color: "#6e5e48"; font.family: h.face; font.pixelSize: 11 }
    }
    Row {
        x: 24; y: 290; spacing: 22
        Repeater { model: h.pots
            Column { spacing: 2
                Canvas { width: 86; height: 96; property real f: modelData.f; onFChanged: requestPaint()
                    onPaint: { var g = getContext("2d"); g.reset()
                        g.beginPath(); g.moveTo(16, 14); g.quadraticCurveTo(0, 54, 14, 92); g.lineTo(72, 92); g.quadraticCurveTo(86, 54, 70, 14); g.closePath()
                        g.fillStyle = "#e8d2a8"; g.fill(); g.save(); g.clip(); g.fillStyle = f > 85 ? "#d8781c" : "#ecaa32"; g.fillRect(0, 92 - 78 * f / 100, 86, 78 * f / 100); g.restore()
                        g.strokeStyle = "rgba(90,84,76,0.8)"; g.lineWidth = 1.4; g.stroke(); g.fillStyle = "#c8965a"; g.fillRect(12, 6, 62, 10); g.strokeRect(12, 6, 62, 10)
                        g.fillStyle = "#faf4e4"; g.fillRect(26, 40, 34, 22); g.strokeRect(26, 40, 34, 22) } }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.n; color: "#3c362e"; font.family: h.face; font.pixelSize: 12 }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.s; color: "#5a4c3a"; font.family: h.face; font.pixelSize: modelData.s.length > 6 ? 11 : 14 } } }
    }
    Timer { interval: 80; running: h.motion; repeat: true; onTriggered: h.t += 0.08 }
}
