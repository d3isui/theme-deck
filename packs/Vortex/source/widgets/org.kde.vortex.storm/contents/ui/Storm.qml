import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// An emerald storm wheeling round a blazing core. The arms spin faster as the processor works; worlds orbit at fixed
// distances (memory, the graphics card, video memory, disk) and swell with their readings. Lightning flickers when
// anything runs above 80%.
Item {
    id: v
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#e2f0e8"
    property color muted: "#8caa9c"
    property color accent: "#28c86e"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Forum"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: v.now = new Date() }
    function f(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property var worlds: [
        { n: "MEMORY", s: P.pct(d.mem) + "%", f: f(d.mem), c: "#46b4ff" }
    ].concat(P.hasGpu(d) ? [
        { n: "GRAPHICS", s: P.pct(d.gpu) + "%", f: f(d.gpu), c: "#f6ce50" },
        { n: "VIDEO MEM", s: P.vram(d), f: f(P.vramPct(d)), c: "#c890ff" }] : []).concat([
        { n: "DISK", s: P.pct(d.disk) + "%", f: f(d.disk), c: "#ff8a5a" }])
    readonly property bool hot: f(d.cpu) > 80 || worlds.some(function (w) { return w.f > 80 })
    property real spin: 0
    Timer {   // stepped (about 12 a second) instead of a full-speed animation: a Canvas redraw is not free
        interval: 83; repeat: true; running: (v.visible) && v.motion
        onTriggered: { var lo = 0, span = (6.283) - lo; v.spin = lo + ((v.spin - lo) + span * 83 / (Math.max(1500, 12000 - v.f(v.d.cpu) * 105))) % span }
    }
    onSpinChanged: sky.requestPaint()

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 6
        Text { Layout.alignment: Qt.AlignHCenter; text: Qt.formatTime(v.now, "h:mm"); color: v.text; font.family: v.face; font.pixelSize: 58; font.letterSpacing: 6 }
        Canvas {
            id: sky
            Layout.fillWidth: true; height: 240
            onPaint: {
                var g = getContext("2d"); g.reset(); var W = width, H = height, cx = W / 2, cy = H / 2
                g.fillStyle = "#06120e"; g.fillRect(0, 0, W, H)
                var halo = g.createRadialGradient(cx, cy, 4, cx, cy, 120); halo.addColorStop(0, "rgba(255,240,170,0.9)"); halo.addColorStop(0.25, "rgba(40,200,110,0.45)"); halo.addColorStop(1, "rgba(6,18,14,0)")
                g.fillStyle = halo; g.fillRect(0, 0, W, H)
                g.lineCap = "round"
                for (var a = 0; a < 5; a++) {
                    g.strokeStyle = a % 2 ? "rgba(30,120,110,0.8)" : "rgba(40,200,110,0.75)"; g.lineWidth = 10 - a
                    g.beginPath()
                    for (var k = 0; k <= 30; k++) { var t = v.spin + a * 1.2566 + k * 0.16, r = 150 - k * 4.4; var x = cx + r * Math.cos(t), y = cy + r * Math.sin(t) * 0.62; if (k) g.lineTo(x, y); else g.moveTo(x, y) }
                    g.stroke()
                }
                g.fillStyle = "#fff0aa"; g.beginPath(); g.arc(cx, cy, 10, 0, 2 * Math.PI); g.fill()
                for (var i = 0; i < v.worlds.length; i++) {
                    var w = v.worlds[i], orb = 44 + i * 26, ang = -v.spin * (1.4 - i * 0.2) + i * 1.7
                    var wx = cx + orb * 1.6 * Math.cos(ang), wy = cy + orb * Math.sin(ang) * 0.8, wr = 5 + 9 * w.f / 100
                    g.fillStyle = w.c; g.beginPath(); g.arc(wx, wy, wr, 0, 2 * Math.PI); g.fill()
                    g.fillStyle = "rgba(255,255,255,0.4)"; g.beginPath(); g.arc(wx - wr * 0.3, wy - wr * 0.3, wr * 0.35, 0, 2 * Math.PI); g.fill()
                }
                if (v.hot && Math.sin(v.spin * 9) > 0.6) {
                    g.strokeStyle = "#f6ce50"; g.lineWidth = 2.5; g.beginPath(); g.moveTo(20, 10); g.lineTo(46, 60); g.lineTo(34, 66); g.lineTo(60, 120); g.stroke()
                }
            }
        }
        GridLayout {
            Layout.fillWidth: true; columns: 2; columnSpacing: 16; rowSpacing: 2
            RowLayout { Layout.fillWidth: true
                Text { text: "● PROCESSOR (spin)"; color: "#fff0aa"; font.family: v.face; font.pixelSize: 14; Layout.fillWidth: true }
                Text { text: P.pct(v.d.cpu) + "%"; color: v.text; font.family: v.face; font.pixelSize: 16 } }
            Repeater { model: v.worlds
                RowLayout { Layout.fillWidth: true
                    Text { text: "● " + modelData.n; color: modelData.c; font.family: v.face; font.pixelSize: 14; Layout.fillWidth: true }
                    Text { text: modelData.s; color: v.text; font.family: v.face; font.pixelSize: 16 } } }
        }
        Text { Layout.alignment: Qt.AlignHCenter; text: Qt.formatDate(v.now, "dddd  d  MMMM").toUpperCase(); color: v.muted; font.family: v.face; font.pixelSize: 13; font.letterSpacing: 5 }
    }
}
