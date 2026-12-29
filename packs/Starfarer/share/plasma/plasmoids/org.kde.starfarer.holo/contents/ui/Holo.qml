import QtQuick
import "../code/parse.js" as P

// A holo table aboard an old freighter. A brass emitter at the bottom throws a cone of cyan light up to a spinning
// hologram of a planet with orbit rings; four orbiting moons sit further out the higher their readings — processor,
// memory, graphics load and video memory used / total (disk and swap without a graphics card). The time hangs in the
// projection with a faint flicker, and brass-framed readouts flank it. Hyperspace streaks slide past the viewport behind.
Item {
    id: h
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#d6e6f0"
    property color muted: "#788ca6"
    property color accent: "#6edce6"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Turret Road"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: h.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var moons: [ v(d.cpu), v(d.mem), gpu ? v(d.gpu) : v(d.disk), gpu ? v(P.vramPct(d)) : (Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0) ]
    onTChanged: scene.requestPaint()

    Rectangle { anchors.fill: parent; radius: 6; color: "#0a1020"; border.color: "#c4a660"; border.width: 2 }
    Canvas {
        id: scene; anchors.fill: parent; anchors.margins: 2
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = h.t
            for (var i = 0; i < 40; i++) { var y = (i * 41) % 200 + 8, sp = 1 + (i % 4), x = W - ((i * 113 + t * 60 * sp) % (W + 120)) + 60, len = 10 + sp * 12
                g.fillStyle = "rgba(200,230,255," + (0.15 + 0.1 * sp) + ")"; g.fillRect(x, y, len, 1) }
            var cx = W / 2, cy = 196, ex = cx, ey = H - 36
            var cone = g.createLinearGradient(0, ey, 0, cy - 60); cone.addColorStop(0, "rgba(110,220,230,0.35)"); cone.addColorStop(1, "rgba(110,220,230,0)")
            g.fillStyle = cone; g.beginPath(); g.moveTo(ex - 10, ey); g.lineTo(cx - 120, cy - 60); g.lineTo(cx + 120, cy - 60); g.lineTo(ex + 10, ey); g.closePath(); g.fill()
            g.strokeStyle = "rgba(110,220,230,0.5)"; g.lineWidth = 1
            for (var r = 0; r < 4; r++) { var rr = 70 + r * 22; g.beginPath(); g.ellipse(cx - rr, cy - rr * 0.32, rr * 2, rr * 0.64); g.stroke() }
            g.save(); g.beginPath(); g.arc(cx, cy, 46, 0, 2 * Math.PI); g.clip()
            g.fillStyle = "rgba(110,220,230,0.25)"; g.fillRect(cx - 46, cy - 46, 92, 92)
            g.strokeStyle = "rgba(160,240,250,0.7)"
            for (var m = -3; m <= 3; m++) { g.beginPath(); g.ellipse(cx - 46 * Math.cos(m * 0.4) * Math.abs(Math.cos(t * 0.5 + m)), cy - 46, 92 * Math.cos(m * 0.4) * Math.abs(Math.cos(t * 0.5 + m)) + 0.1, 92); g.stroke() }
            for (var l = -2; l <= 2; l++) { g.beginPath(); g.moveTo(cx - 46, cy + l * 18); g.lineTo(cx + 46, cy + l * 18); g.stroke() }
            g.restore(); g.strokeStyle = "rgba(160,240,250,0.9)"; g.lineWidth = 1.5; g.beginPath(); g.arc(cx, cy, 46, 0, 2 * Math.PI); g.stroke()
            var cols = ["#6edce6", "#a0f0c8", "#f0d278", "#f0965a"]
            for (var k = 0; k < 4; k++) { var orb = 70 + k * 22, ang = t * (0.6 - k * 0.1) + k * 1.6, f = h.moons[k] / 100
                var mx = cx + orb * Math.cos(ang), my = cy + orb * 0.32 * Math.sin(ang)
                g.fillStyle = cols[k]; g.globalAlpha = 0.35 + 0.65 * f; g.beginPath(); g.arc(mx, my, 4 + 6 * f, 0, 2 * Math.PI); g.fill(); g.globalAlpha = 1 }
            g.fillStyle = "#c4a660"; g.beginPath(); g.ellipse(ex - 30, ey - 6, 60, 16); g.fill(); g.fillStyle = "#6edce6"; g.beginPath(); g.ellipse(ex - 12, ey - 4, 24, 8); g.fill()
        }
    }
    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 14; text: Qt.formatTime(h.now, "HH:mm"); color: "#bff4fa"; font.family: h.face; font.weight: Font.Medium; font.pixelSize: 60
           opacity: h.motion ? 0.86 + 0.14 * Math.sin(h.t * 13) : 1 }
    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 84; text: Qt.formatDate(h.now, "dddd d MMMM").toUpperCase(); color: "#7ab8c8"; font.family: h.face; font.weight: Font.Medium; font.pixelSize: 13; font.letterSpacing: 2 }
    Repeater {
        model: [ { s: P.pct(h.d.cpu) + "%", n: "PROCESSOR", c: "#6edce6" }, { s: P.pct(h.d.mem) + "%", n: "MEMORY", c: "#a0f0c8" },
                 h.gpu ? { s: P.pct(h.d.gpu) + "%", n: "GRAPHICS", c: "#f0d278" } : { s: P.pct(h.d.disk) + "%", n: "DISK", c: "#f0d278" },
                 h.gpu ? { s: P.vram(h.d), n: "VIDEO MEM", c: "#f0965a" } : { s: P.bytes(h.d.swapUsed, 1), n: "SWAP", c: "#f0965a" } ]
        Rectangle { x: index % 2 ? h.width - 126 : 16; y: 300 + Math.floor(index / 2) * 62; width: 110; height: 54; color: "#c00a1222"; border.color: "#c4a660"; border.width: 1
            Rectangle { width: 4; height: parent.height; color: modelData.c }
            Text { x: 12; y: 4; text: modelData.s; color: "white"; font.family: h.face; font.weight: Font.Bold; font.pixelSize: modelData.s.length > 6 ? 15 : 22 }
            Text { x: 12; y: 34; text: modelData.n; color: "#8aa4b4"; font.family: h.face; font.weight: Font.Medium; font.pixelSize: 11 } } }
    Timer { interval: 50; running: h.motion; repeat: true; onTriggered: h.t += 0.02 }
}
