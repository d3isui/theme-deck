import QtQuick
import "../code/parse.js" as P

// A cross-section of the earth under an ultraviolet sky that ripples like guitar feedback while idle. Bands of soil, clay
// and stone lie under the surface; four roots grow down through them, each reaching as deep as its reading — processor,
// memory, graphics load and video memory used / total (disk and swap without a graphics card) — with a seedling pushing up
// above each. The time, date, load and uptime float in the sky in fat letters.
Item {
    id: s
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#ece0ec"
    property color muted: "#968296"
    property color accent: "#9646d2"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Sigmar"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: s.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var roots: [ { n: "CPU", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                   { n: "MEM", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                   gpu ? { n: "GPU", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "DISK", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                   gpu ? { n: "VRAM", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onTChanged: earth.requestPaint()

    Canvas {
        id: earth; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = s.t, top = 170
            var sky = g.createLinearGradient(0, 0, 0, top); sky.addColorStop(0, "#14081e"); sky.addColorStop(1, "#5a2a82"); g.fillStyle = sky; g.fillRect(0, 0, W, top)
            for (var k = 0; k < 5; k++) { g.strokeStyle = "rgba(" + (180 + k * 12) + "," + (90 + k * 20) + ",230," + (0.35 - k * 0.05) + ")"; g.lineWidth = 2; g.beginPath()
                for (var x = 0; x <= W; x += 6) g.lineTo(x, 40 + k * 22 + Math.sin(x * 0.04 + t * (1 + k * 0.3)) * (6 + k * 2) * Math.sin(t * 0.7 + k)); g.stroke() }
            var layers = [["#3a281c", 20], ["#5a3e28", 50], ["#2e2018", 40], ["#6e5a48", 30], ["#3a2c22", 200]], y = top
            for (var l = 0; l < layers.length; l++) { g.fillStyle = layers[l][0]; g.beginPath(); g.moveTo(0, y + Math.sin(l) * 4)
                for (var x2 = 0; x2 <= W; x2 += 20) g.lineTo(x2, y + Math.sin(x2 * 0.03 + l) * 4); g.lineTo(W, H); g.lineTo(0, H); g.closePath(); g.fill(); y += layers[l][1] }
            g.fillStyle = "rgba(200,180,160,0.4)"; for (var p = 0; p < 30; p++) { g.beginPath(); g.ellipse((p * 67) % W, top + 20 + (p * 37) % 240, 6 + p % 4, 4); g.fill() }
            for (var r = 0; r < 4; r++) { var rx = 70 + r * 100, depth = 20 + 230 * s.roots[r].f / 100
                g.strokeStyle = s.roots[r].f > 85 ? "#f07828" : "#c89660"; g.lineWidth = 3; g.beginPath(); g.moveTo(rx, top)
                for (var dy = 0; dy <= depth; dy += 10) g.lineTo(rx + Math.sin(dy * 0.06 + r) * 10, top + dy); g.stroke()
                g.lineWidth = 1; for (var b = 1; b < 5; b++) { var by = top + depth * b / 5; g.beginPath(); g.moveTo(rx + Math.sin(by * 0.06 + r) * 10, by); g.lineTo(rx + Math.sin(by * 0.06 + r) * 10 + (b % 2 ? 16 : -16), by + 12); g.stroke() }
                g.strokeStyle = "#78a046"; g.lineWidth = 2; g.beginPath(); g.moveTo(rx, top); g.quadraticCurveTo(rx - 4, top - 14, rx + 2, top - 24 - Math.sin(t + r) * 2); g.stroke()
                g.fillStyle = "#8cb450"; g.beginPath(); g.ellipse(rx + 2, top - 30, 10, 6); g.fill() }
        }
    }
    Text { x: 20; y: 6; text: Qt.formatTime(s.now, "HH:mm"); color: "#f4e8f4"; font.family: s.face; font.pixelSize: 54; style: Text.Raised; styleColor: "#9646d2" }
    Text { x: 236; y: 18; text: Qt.formatDate(s.now, "ddd d MMM").toUpperCase(); color: "#f07828"; font.family: s.face; font.pixelSize: 18 }
    Text { x: 236; y: 46; text: "LOAD " + String(s.d.load || "0").split(" ")[0] + " · " + P.uptime(s.d.uptime).toUpperCase(); color: "#d8c0e8"; font.family: s.face; font.pixelSize: 12 }
    Repeater { model: s.roots
        Column { x: 70 + index * 100 - 40; y: 186; width: 80
            Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.n; color: "#f4e8f4"; font.family: s.face; font.pixelSize: 13 }
            Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.s; color: "#f4e8f4"; font.family: s.face; font.pixelSize: modelData.s.length > 6 ? 11 : 15 } } }
    Timer { interval: 60; running: s.motion; repeat: true; onTriggered: s.t += 0.06 }
}
