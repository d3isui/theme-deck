import QtQuick
import "../code/parse.js" as P

// A quiet room seen from low down, at the height of someone kneeling. Tatami mats run toward an open paper screen; beyond
// it, a harbour town with factory chimneys and a small ship crossing the bay slowly while idle. On the mat sits a small red
// kettle whose steam rises with the processor. The time and date are set lightly at the top, and the other readings —
// memory, graphics load, video memory used / total (disk and swap without a graphics card) and load — sit quietly on a
// low shelf.
Item {
    id: r
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#28241e"
    property color muted: "#766e60"
    property color accent: "#c42822"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Questrial"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 420
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: r.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property real cpu: v(d.cpu)
    onTChanged: room.requestPaint()

    Canvas {
        id: room; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = r.t
            g.fillStyle = "#e8e2cc"; g.fillRect(0, 0, W, H)
            var ox = 150, ow = 230, oy = 60, oh = 190   // the opening
            var sky = g.createLinearGradient(0, oy, 0, oy + oh); sky.addColorStop(0, "#c8d8e0"); sky.addColorStop(1, "#e8e4d4"); g.fillStyle = sky; g.fillRect(ox, oy, ow, oh)
            g.fillStyle = "#8a9aa8"; g.fillRect(ox, oy + 120, ow, 70)
            g.fillStyle = "#5a5e60"; g.fillRect(ox + 30, oy + 60, 10, 60); g.fillRect(ox + 52, oy + 80, 8, 40); g.fillRect(ox + 150, oy + 70, 9, 50)
            for (var s = 0; s < 3; s++) { var ph = (t * 0.2 + s * 0.33) % 1; g.fillStyle = "rgba(200,200,200," + 0.5 * (1 - ph) + ")"; g.beginPath(); g.arc(ox + 35 + ph * 30, oy + 55 - ph * 40, 6 + ph * 8, 0, 2 * Math.PI); g.fill() }
            g.fillStyle = "#6a6a64"; g.fillRect(ox, oy + 112, ow, 10); g.fillRect(ox + 90, oy + 96, 50, 16)
            var sx = ox + ((t * 6) % (ow + 60)) - 40; g.fillStyle = "#3a3a38"; g.fillRect(sx, oy + 150, 40, 6); g.fillRect(sx + 14, oy + 142, 10, 8)
            g.strokeStyle = "#5a5a56"; g.lineWidth = 1; g.beginPath(); g.moveTo(ox, oy + 40); g.quadraticCurveTo(ox + ow / 2, oy + 52, ox + ow, oy + 40); g.stroke()
            var clothes = ["#e8e8e8", "#c8d0dc", "#e8e8e8"]; for (var c = 0; c < 3; c++) { g.fillStyle = clothes[c]; g.fillRect(ox + 40 + c * 60, oy + 46 + (c === 1 ? 4 : 0), 22, 26) }
            g.fillStyle = "#f4f0e2"; g.fillRect(0, 50, ox, 210); g.fillRect(ox + ow, 50, W - ox - ow, 210)   // shoji
            g.strokeStyle = "#8a6a44"; g.lineWidth = 2
            for (var gx = 0; gx <= ox; gx += 30) { g.beginPath(); g.moveTo(gx, 50); g.lineTo(gx, 260); g.stroke() }
            for (var gy = 50; gy <= 260; gy += 35) { g.beginPath(); g.moveTo(0, gy); g.lineTo(ox, gy); g.moveTo(ox + ow, gy); g.lineTo(W, gy); g.stroke() }
            for (var gx2 = ox + ow; gx2 <= W; gx2 += 30) { g.beginPath(); g.moveTo(gx2, 50); g.lineTo(gx2, 260); g.stroke() }
            g.fillStyle = "#6a4e32"; g.fillRect(0, 40, W, 12); g.fillRect(0, 258, W, 8)
            g.fillStyle = "#d4c690"; g.beginPath(); g.moveTo(0, 266); g.lineTo(W, 266); g.lineTo(W, H); g.lineTo(0, H); g.closePath(); g.fill()   // tatami
            g.strokeStyle = "#3c4034"; g.lineWidth = 3; g.beginPath(); g.moveTo(0, 330); g.lineTo(W, 330); g.moveTo(W * 0.45, 266); g.lineTo(W * 0.4, H); g.stroke()
            g.strokeStyle = "rgba(140,120,70,0.3)"; g.lineWidth = 1; for (var tl = 270; tl < H; tl += 5) { g.beginPath(); g.moveTo(0, tl); g.lineTo(W, tl); g.stroke() }
            var kx = 330, ky = 360   // the red kettle
            g.fillStyle = "#c42822"; g.beginPath(); g.ellipse(kx - 26, ky - 22, 52, 34); g.fill(); g.fillRect(kx - 8, ky - 30, 16, 8)
            g.strokeStyle = "#2a2a28"; g.lineWidth = 3; g.beginPath(); g.arc(kx, ky - 22, 20, Math.PI * 1.1, Math.PI * 1.9); g.stroke()
            g.fillStyle = "#c42822"; g.beginPath(); g.moveTo(kx + 22, ky - 8); g.lineTo(kx + 42, ky - 24); g.lineTo(kx + 44, ky - 20); g.lineTo(kx + 24, ky - 2); g.closePath(); g.fill()
            var puffs = 2 + Math.round(6 * r.cpu / 100)
            for (var p = 0; p < puffs; p++) { var q = (t * 0.5 + p / puffs) % 1; g.fillStyle = "rgba(255,255,255," + 0.6 * (1 - q) + ")"; g.beginPath(); g.arc(kx + 44 + q * 14 + 6 * Math.sin(q * 6 + p), ky - 26 - q * 70, 4 + q * 6, 0, 2 * Math.PI); g.fill() }
        }
    }
    Text { x: 20; y: 6; text: Qt.formatTime(r.now, "h:mm"); color: "#28241e"; font.family: r.face; font.pixelSize: 30 }
    Text { anchors.right: parent.right; anchors.rightMargin: 20; y: 14; text: Qt.formatDate(r.now, "dddd, d MMMM").toLowerCase(); color: "#766e60"; font.family: r.face; font.pixelSize: 14; font.letterSpacing: 2 }
    Column { x: 22; y: 282; spacing: 3
        Repeater { model: [ "processor  " + P.pct(r.d.cpu) + "%", "memory  " + P.pct(r.d.mem) + "%", r.gpu ? "graphics  " + P.pct(r.d.gpu) + "%" : "disk  " + P.pct(r.d.disk) + "%",
                            r.gpu ? "video mem  " + P.vram(r.d) : "swap  " + P.bytes(r.d.swapUsed, 1), "load  " + String(r.d.load || "0").split(" ")[0] ]
            Text { text: modelData; color: "#3c3830"; font.family: r.face; font.pixelSize: 14; font.letterSpacing: 1 } } }
    Timer { interval: 80; running: r.motion; repeat: true; onTriggered: r.t += 0.03 }
}
