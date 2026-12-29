import QtQuick
import "../code/parse.js" as P

// A rhinestone tiara laid on pink satin beside a bouquet of red roses, flashbulbs popping now and then while idle and
// glitter drifting down. Four big stones are set across the tiara's front — processor, memory, graphics load and video
// memory used / total (disk and swap without a graphics card) — each sparkling brighter and redder the higher its reading.
// A satin sash across the bottom carries the time and date; streaks of mascara run down the satin, longer as load rises.
Item {
    id: q
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#2c1620"
    property color muted: "#826470"
    property color accent: "#be1e3c"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Courgette"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: q.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var stones: [ { n: "processor", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                    { n: "memory", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                    gpu ? { n: "graphics", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                    gpu ? { n: "video mem.", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    readonly property real flash: motion ? Math.max(0, 1 - ((t % 6.3) / 0.3)) : 0
    onTChanged: satin.requestPaint()

    Canvas {
        id: satin; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = q.t
            var gr = g.createLinearGradient(0, 0, W, H); gr.addColorStop(0, "#f8d6e0"); gr.addColorStop(0.5, "#fceaf0"); gr.addColorStop(1, "#eebccc"); g.fillStyle = gr; g.fillRect(0, 0, W, H)
            g.strokeStyle = "rgba(255,255,255,0.5)"; g.lineWidth = 8; for (var f = 0; f < 6; f++) { g.beginPath(); g.moveTo(-40 + f * 90, 0); g.quadraticCurveTo(40 + f * 90, H / 2, -20 + f * 90, H); g.stroke() }
            for (var r = 0; r < 7; r++) { var rx = 380 + (r % 3) * 24 - 20, ry = 30 + Math.floor(r / 3) * 26 + (r % 2) * 8
                g.fillStyle = "#3a6a3a"; g.save(); g.translate(rx - 10, ry + 26); g.rotate(-0.6); g.beginPath(); g.ellipse(-8, -4, 16, 8); g.fill(); g.restore()
                g.fillStyle = "#a81834"; g.beginPath(); g.arc(rx, ry, 13, 0, Math.PI * 2); g.fill(); g.strokeStyle = "#6e0e22"; g.lineWidth = 1.4; g.beginPath(); g.arc(rx, ry, 8, 0.4, 5.4); g.stroke(); g.beginPath(); g.arc(rx + 2, ry, 4, 1, 6); g.stroke() }
            var load = Math.min(1, Number(String(q.d.load || "0").split(" ")[0]) / 4)
            g.fillStyle = "rgba(30,24,30,0.55)"; for (var m = 0; m < 3; m++) { var mx = 120 + m * 110; g.beginPath(); g.moveTo(mx - 2, 330); g.quadraticCurveTo(mx + 2, 330 + 40 * load, mx, 334 + 70 * load + m * 10); g.lineTo(mx + 3, 330); g.fill() }
            g.fillStyle = "rgba(255,255,255,0.8)"; for (var s = 0; s < 30; s++) { var sx = (s * 71 + Math.sin(t + s) * 6) % W, sy = (t * 10 * (1 + s % 3) + s * 37) % H; g.fillRect(sx, sy, 2, 2) }
        }
    }
    Canvas {   // tiara
        x: 20; y: 30; width: 340; height: 200
        property var vals: q.stones.map(function (s) { return s.f }); onValsChanged: requestPaint()
        onPaint: { var g = getContext("2d"); g.reset(); g.strokeStyle = "#d6b45a"; g.lineWidth = 4
            g.beginPath(); g.moveTo(10, 170); g.quadraticCurveTo(170, 120, 330, 170); g.stroke()
            g.lineWidth = 2.4; g.beginPath(); g.moveTo(10, 170); for (var k = 0; k <= 8; k++) { var x = 10 + k * 40, h = (k % 2 ? 40 : 90) - Math.abs(k - 4) * 8; g.lineTo(x, 150 - h + Math.abs(k - 4) * 6) } g.lineTo(330, 170); g.stroke()
            for (var c = 0; c < 4; c++) { var cx = 50 + c * 80, cy = 70 + Math.abs(c - 1.5) * 16, f = vals[c] / 100
                g.fillStyle = "rgb(" + Math.round(230 - 40 * f) + "," + Math.round(236 - 200 * f) + "," + Math.round(250 - 180 * f) + ")"
                g.beginPath(); g.moveTo(cx, cy - 18); g.lineTo(cx + 15, cy - 4); g.lineTo(cx, cy + 18); g.lineTo(cx - 15, cy - 4); g.closePath(); g.fill()
                g.strokeStyle = "#d6b45a"; g.lineWidth = 2; g.stroke(); g.strokeStyle = "rgba(255,255,255,0.7)"; g.lineWidth = 0.8; g.beginPath(); g.moveTo(cx - 15, cy - 4); g.lineTo(cx + 15, cy - 4); g.moveTo(cx, cy - 18); g.lineTo(cx, cy + 18); g.stroke() }
            for (var sm = 0; sm < 14; sm++) { g.fillStyle = "#eef2fa"; g.beginPath(); g.arc(20 + sm * 23, 162 - Math.sin(sm / 13 * Math.PI) * 26, 3, 0, Math.PI * 2); g.fill() } }
    }
    Repeater { model: q.stones
        Column { x: 20 + 50 + index * 80 - 40; y: 222; width: 80
            Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.n; color: "#5a2c3c"; font.family: q.face; font.pixelSize: 13 }
            Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.s; color: "#2c1620"; font.family: q.face; font.pixelSize: modelData.s.length > 6 ? 14 : 20 } } }
    Rectangle {   // sash
        x: -20; y: 296; width: 500; height: 60; color: "#be1e3c"; rotation: -4
        Rectangle { y: 4; width: 500; height: 2; color: "#f0c8d4"; opacity: 0.8 }
        Rectangle { y: 54; width: 500; height: 2; color: "#f0c8d4"; opacity: 0.8 }
        Text { x: 60; anchors.verticalCenter: parent.verticalCenter; text: Qt.formatTime(q.now, "h:mm") + "   ·   " + Qt.formatDate(q.now, "dddd, MMMM d"); color: "#fff4f6"; font.family: q.face; font.pixelSize: 26 }
    }
    Text { x: 22; y: 402; text: "load " + String(q.d.load || "0").split(" ")[0] + "  ·  crowned " + P.uptime(q.d.uptime) + " ago"; color: "#5a2c3c"; font.family: q.face; font.pixelSize: 15 }
    Rectangle { anchors.fill: parent; color: "#ffffff"; opacity: q.flash * 0.6 }
    Timer { interval: 70; running: q.motion; repeat: true; onTriggered: q.t += 0.07 }
}
