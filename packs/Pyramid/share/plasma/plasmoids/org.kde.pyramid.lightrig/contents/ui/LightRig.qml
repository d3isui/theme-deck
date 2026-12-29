import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A pyramid light rig on a wireframe stage floor. Its bands light up from the bottom with processor load,
// the floor lines fill in toward the back with memory, and the clock sits underneath like a scoreboard.
Item {
    id: h
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#e8f6ff"
    property color muted: "#8296ac"
    property color accent: "#24b6f0"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Audiowide"
    property date now: new Date()
    readonly property color hot: "#f0542c"
    implicitWidth: 400
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: h.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property real cpu: v(d.cpu)
    readonly property real mem: v(d.mem)
    property int beat: 0
    Timer { interval: 600; running: h.motion; repeat: true; onTriggered: { h.beat = (h.beat + 1) % 4; rig.requestPaint() } }
    onCpuChanged: rig.requestPaint()
    onMemChanged: rig.requestPaint()
    readonly property real gpu: v(d.gpu)
    onGpuChanged: rig.requestPaint()

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 6
        Canvas {
            id: rig
            Layout.fillWidth: true; height: 230
            onPaint: {
                var g = getContext("2d"); g.reset()
                var W = width, cx = W / 2, hz = 150, base = 226
                // the floor: lines to a vanishing point, depth lines filling with memory
                g.lineWidth = 1.2
                for (var i = -8; i <= 8; i++) {
                    g.beginPath(); g.moveTo(cx + i * 10, hz); g.lineTo(cx + i * 46, base)
                    g.strokeStyle = h.accent; g.globalAlpha = 0.55; g.stroke()
                }
                var rows = 7, lit = Math.round(rows * h.mem / 100)
                for (var r = 0; r < rows; r++) {
                    var t = Math.pow((r + 1) / rows, 1.8), y = hz + (base - hz) * t, hw = 80 + (368 - 80) * t
                    g.beginPath(); g.moveTo(cx - hw / 2, y); g.lineTo(cx + hw / 2, y)
                    g.globalAlpha = (rows - 1 - r) < lit ? 0.95 : 0.25
                    g.strokeStyle = (rows - 1 - r) < lit ? h.accent : h.text; g.stroke()
                }
                g.globalAlpha = 1
                // the pyramid: an outline, then bands from the bottom up, lit with processor load
                var top = 14, bw = 130, bands = 8, on = Math.max(1, Math.round(bands * h.cpu / 100))
                for (var b = 0; b < bands; b++) {
                    var y0 = hz - (b + 1) * (hz - top) / bands, y1 = hz - b * (hz - top) / bands
                    var w0 = bw * (y0 - top) / (hz - top), w1 = bw * (y1 - top) / (hz - top)
                    g.beginPath(); g.moveTo(cx - w1, y1); g.lineTo(cx + w1, y1); g.lineTo(cx + w0, y0); g.lineTo(cx - w0, y0); g.closePath()
                    var lit2 = b < on
                    g.fillStyle = lit2 ? ((b + h.beat) % 4 === 0 ? h.hot : h.accent) : h.text
                    g.globalAlpha = lit2 ? 0.85 : 0.06; g.fill()
                }
                g.globalAlpha = 1
                if (P.hasGpu(h.d)) {   // lasers from the apex, one more for every eighth of graphics load
                    var beams = Math.round(8 * h.gpu / 100)
                    for (var k = 0; k < beams; k++) {
                        var side = k % 2 ? 1 : -1, ey = top + 6 + Math.floor(k / 2) * 26
                        g.beginPath(); g.moveTo(cx, top - 8); g.lineTo(side > 0 ? W : 0, ey)
                        g.lineWidth = 1.6; g.strokeStyle = (k + h.beat) % 3 === 0 ? h.hot : h.accent; g.globalAlpha = 0.8; g.stroke()
                    }
                    g.globalAlpha = 1
                }
                g.beginPath(); g.moveTo(cx, top - 8); g.lineTo(cx + bw + 12, hz + 4); g.lineTo(cx - bw - 12, hz + 4); g.closePath()
                g.lineWidth = 2.5; g.strokeStyle = h.text; g.stroke()
                g.beginPath(); g.moveTo(cx, top); g.lineTo(cx + bw, hz); g.lineTo(cx - bw, hz); g.closePath()
                g.lineWidth = 1.5; g.strokeStyle = h.accent; g.stroke()
            }
        }
        Text { Layout.alignment: Qt.AlignHCenter; text: Qt.formatTime(h.now, "hh:mm"); color: h.text; font.family: h.face; font.pixelSize: 56 }
        Text { Layout.alignment: Qt.AlignHCenter; text: Qt.formatDate(h.now, "ddd dd MMM yyyy").toUpperCase(); color: h.accent; font.family: h.face; font.pixelSize: 14; font.letterSpacing: 4 }
        RowLayout {
            Layout.fillWidth: true; Layout.topMargin: 8
            Text { text: "RIG " + P.pct(h.d.cpu) + "%"; color: h.text; font.family: h.face; font.pixelSize: 13 }
            Item { Layout.fillWidth: true }
            Text { text: "FLOOR " + P.pct(h.d.mem) + "%"; color: h.text; font.family: h.face; font.pixelSize: 13 }
            Item { Layout.fillWidth: true }
            Text { text: "SHOW " + P.uptime(h.d.uptime); color: h.hot; font.family: h.face; font.pixelSize: 13 }
        }
        RowLayout {
            Layout.fillWidth: true
            visible: P.hasGpu(h.d)
            Text { text: "LASERS " + P.pct(h.d.gpu) + "%"; color: h.text; font.family: h.face; font.pixelSize: 13 }
            Item { Layout.fillWidth: true }
            Text { text: "VRAM " + P.vram(h.d); color: h.text; font.family: h.face; font.pixelSize: 13 }
        }
    }
}
