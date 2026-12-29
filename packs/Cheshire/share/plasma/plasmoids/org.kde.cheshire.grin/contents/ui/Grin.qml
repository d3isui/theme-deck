import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// The sky over the city has a face. Its left eye burns with the processor, its right with the graphics card (or the
// processor again without one), and its grin widens as memory fills. The readings hang underneath.
Item {
    id: c
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#f0ecfa"
    property color muted: "#aaa0c8"
    property color accent: "#ff505a"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Shojumaru"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: c.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    onDChanged: sky.requestPaint()
    // idle: every so often the grin fades almost away and comes back
    property real vanish: 1
    onVanishChanged: sky.requestPaint()
    SequentialAnimation {
        id: fadeA
        NumberAnimation { target: c; property: "vanish"; to: 0.12; duration: 1400; easing.type: Easing.InOutSine }
        PauseAnimation { duration: 700 }
        NumberAnimation { target: c; property: "vanish"; to: 1; duration: 1200; easing.type: Easing.InOutSine }
    }
    Timer { interval: 25000; running: c.motion; repeat: true; onTriggered: fadeA.restart() }
    readonly property var rows: [
        { n: "PROCESSOR", s: P.pct(d.cpu) + "%" }, { n: "MEMORY", s: P.pct(d.mem) + "%" }
    ].concat(P.hasGpu(d) ? [{ n: "GRAPHICS", s: P.pct(d.gpu) + "%" }, { n: "VIDEO MEMORY", s: P.vram(d) }] : [])

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 6
        Canvas {
            id: sky
            Layout.fillWidth: true; height: 230
            onPaint: {
                var g = getContext("2d"); g.reset(); var W = width, H = height
                var bg = g.createLinearGradient(0, 0, 0, H); bg.addColorStop(0, "#2a1c44"); bg.addColorStop(1, "#4a3a6a")
                g.fillStyle = bg; g.fillRect(0, 0, W, H)
                var seed = 7; function rnd() { seed = (seed * 16807) % 2147483647; return seed / 2147483647 }
                g.fillStyle = "white"; for (var i = 0; i < 90; i++) { g.globalAlpha = 0.3 + rnd() * 0.7; g.fillRect(rnd() * W, rnd() * H * 0.9, 1.4, 1.4) }
                g.globalAlpha = 1
                g.fillStyle = "rgba(214,206,232,0.55)"   // torn ink clouds
                for (var k = 0; k < 6; k++) { var cy = 20 + k * 34, cx = rnd() * W * 0.6; g.beginPath(); g.moveTo(cx, cy); g.lineTo(cx + 80 + rnd() * 120, cy - 6); g.lineTo(cx + 60 + rnd() * 140, cy + 5); g.lineTo(cx + 20, cy + 3); g.closePath(); g.fill() }
                var e1 = c.v(c.d.cpu) / 100, e2 = (P.hasGpu(c.d) ? c.v(c.d.gpu) : c.v(c.d.cpu)) / 100, gm = c.v(c.d.mem) / 100
                function eye(x, y, s, k) {
                    var gl = g.createRadialGradient(x, y, 4, x, y, 60); gl.addColorStop(0, Qt.rgba(1, 0.3, 0.35, 0.25 + 0.5 * k)); gl.addColorStop(1, Qt.rgba(1, 0.3, 0.35, 0))
                    g.fillStyle = gl; g.beginPath(); g.arc(x, y, 60, 0, 2 * Math.PI); g.fill()
                    g.fillStyle = "#16061a"; g.beginPath(); g.moveTo(x - 48 * s, y - 14); g.quadraticCurveTo(x, y - 46, x + 48 * s, y + 18); g.quadraticCurveTo(x, y + 30, x - 48 * s, y - 14); g.fill()
                    g.fillStyle = Qt.rgba(1, 0.31 + 0.2 * k, 0.35, 0.55 + 0.45 * k); g.beginPath(); g.moveTo(x - 40 * s, y - 10); g.quadraticCurveTo(x, y - 36, x + 40 * s, y + 14); g.quadraticCurveTo(x, y + 22, x - 40 * s, y - 10); g.fill()
                    g.fillStyle = "rgba(255,255,255,0.85)"; g.beginPath(); g.ellipse(x - 6 + 8 * s, y + 4, 18, 5); g.fill()
                }
                g.globalAlpha = c.vanish   // the face can fade away, as such faces do
                eye(W * 0.3, 70, 1, e1); eye(W * 0.7, 70, -1, e2)
                var gw = W * (0.35 + 0.5 * gm), gx = W / 2 - gw / 2, gy = 130
                g.fillStyle = "#16061a"; g.beginPath(); g.moveTo(gx - 6, gy - 8); g.quadraticCurveTo(W / 2, gy + 104, gx + gw + 6, gy - 8); g.quadraticCurveTo(W / 2, gy + 24, gx - 6, gy - 8); g.fill()
                g.fillStyle = "#fac4c8"; g.beginPath(); g.moveTo(gx, gy - 4); g.quadraticCurveTo(W / 2, gy + 92, gx + gw, gy - 4); g.quadraticCurveTo(W / 2, gy + 30, gx, gy - 4); g.fill()
                g.strokeStyle = "#16061a"; g.lineWidth = 1.6
                for (var t = 1; t < 10; t++) { var u = t / 10, tx = gx + gw * u, top = gy - 4 + 34 * 2 * u * (1 - u), bot = gy - 4 + 96 * 2 * u * (1 - u); g.beginPath(); g.moveTo(tx, top + 2); g.quadraticCurveTo(tx + 4, (top + bot) / 2, tx, bot - 2); g.stroke() }
                g.globalAlpha = 1
                g.fillStyle = "#0a0410"   // the city
                var x = 0; while (x < W) { var bw = 10 + rnd() * 20, bh = 16 + rnd() * 34; g.fillRect(x, H - bh, bw, bh); x += bw }
            }
        }
        RowLayout {
            Layout.fillWidth: true
            Text { text: Qt.formatTime(c.now, "h:mm"); color: c.text; font.family: c.face; font.pixelSize: 46 }
            Item { Layout.fillWidth: true }
            Text { text: Qt.formatDate(c.now, "ddd d MMM").toUpperCase(); color: c.muted; font.family: c.face; font.pixelSize: 16 }
        }
        GridLayout {
            Layout.fillWidth: true; columns: 2; columnSpacing: 18; rowSpacing: 2
            Repeater { model: c.rows
                RowLayout { Layout.fillWidth: true
                    Text { text: modelData.n; color: c.muted; font.family: c.face; font.pixelSize: 13; Layout.fillWidth: true }
                    Text { text: modelData.s; color: c.accent; font.family: c.face; font.pixelSize: 15 } } }
        }
    }
}
