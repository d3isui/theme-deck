import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A get-rich-quick stand. A striped awning over a hand-painted board with the time, and a row of price tags hanging
// on strings, one per reading (processor, memory, graphics load, video memory used / total); each tag fills with
// pool cyan as its reading climbs. A coin jar on the counter fills with the average.
Item {
    id: b
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#22161e"
    property color muted: "#78646e"
    property color accent: "#c82824"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Shrikhand"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: 340
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: b.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    onDChanged: stand.requestPaint()
    // idle: now and then another coin drops into the jar
    Rectangle {
        id: coin; z: 3; width: 14; height: 14; radius: 7; color: "#f2c02c"; border.color: "#18101a"; border.width: 1.5
        x: b.width - 98 + 25; y: 40; opacity: 0
    }
    SequentialAnimation {
        id: coinA
        PropertyAction { target: coin; property: "y"; value: 36 }
        NumberAnimation { target: coin; property: "opacity"; to: 1; duration: 120 }
        NumberAnimation { target: coin; property: "y"; to: Math.max(80, 72 + 72 - 66 * b.avg / 100 - 10); duration: 520; easing.type: Easing.InQuad }
        NumberAnimation { target: coin; property: "opacity"; to: 0; duration: 160 }
    }
    Timer { interval: 8000; running: b.motion; repeat: true; onTriggered: coinA.restart() }
    readonly property var tags: [
        { n: "CPU", s: P.pct(d.cpu) + "%", f: v(d.cpu) },
        { n: "MEM", s: P.pct(d.mem) + "%", f: v(d.mem) }
    ].concat(P.hasGpu(d) ? [
        { n: "GPU", s: P.pct(d.gpu) + "%", f: v(d.gpu) },
        { n: "VRAM", s: P.vram(d).replace(" / ", "/").replace(/\.0G/g, "G"), f: v(P.vramPct(d)) }] : [])
    readonly property real avg: { var s = 0; for (var i = 0; i < tags.length; i++) s += tags[i].f; return tags.length ? s / tags.length : 0 }

    Canvas {
        id: stand; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height
            g.fillStyle = "#33c4de"; g.fillRect(0, 0, W, H)
            g.lineWidth = 2.5; g.strokeStyle = "#18101a"
            // awning: vertical yellow/red stripes with a scalloped hem
            var sw = 40
            for (var i = 0; i * sw < W; i++) {
                g.fillStyle = i % 2 ? "#ee3a2f" : "#fde01e"
                g.beginPath(); g.moveTo(i * sw, 0); g.lineTo(i * sw + sw, 0); g.lineTo(i * sw + sw, 34)
                g.arc(i * sw + sw / 2, 34, sw / 2, 0, Math.PI, false); g.closePath(); g.fill(); g.stroke()
            }
            // board
            g.fillStyle = "#fffcea"; g.fillRect(16, 62, W - 32, 96); g.strokeRect(16, 62, W - 32, 96)
            g.fillStyle = "#94398f"; g.fillRect(16, 150, W - 32, 8); g.strokeRect(16, 150, W - 32, 8)
            // coin jar
            var jx = W - 98, jy = 72, jw = 64, jh = 72
            g.fillStyle = "#e6f6fa"; g.fillRect(jx, jy, jw, jh)
            var top = jy + jh - (jh - 6) * b.avg / 100
            g.fillStyle = "#f2c02c"; g.fillRect(jx, top, jw, jy + jh - top)
            g.strokeStyle = "#b88412"; g.lineWidth = 1.2
            for (var cy = jy + jh - 6; cy > top; cy -= 7) { g.beginPath(); g.moveTo(jx + 4, cy); g.lineTo(jx + jw - 4, cy); g.stroke() }
            g.strokeStyle = "#18101a"; g.lineWidth = 2.5; g.strokeRect(jx, jy, jw, jh)
            g.fillStyle = "#94398f"; g.fillRect(jx - 4, jy - 8, jw + 8, 9); g.strokeRect(jx - 4, jy - 8, jw + 8, 9)
            // tags on strings
            var n = b.tags.length, cw = (W - 32) / n, tw = Math.min(84, cw - 16), th = 120
            for (var j = 0; j < n; j++) {
                var x = 16 + j * cw + (cw - tw) / 2, y = 196
                g.strokeStyle = "#18101a"; g.lineWidth = 1.5; g.beginPath(); g.moveTo(x + tw / 2, 158); g.lineTo(x + tw / 2, y + 14); g.stroke()
                function shape() { g.beginPath(); g.moveTo(x + tw / 2, y); g.lineTo(x + tw, y + 22); g.lineTo(x + tw, y + th); g.lineTo(x, y + th); g.lineTo(x, y + 22); g.closePath() }
                shape(); g.fillStyle = "#f9c6cf"; g.fill()
                g.save(); shape(); g.clip(); var ft = y + th - (th - 4) * b.tags[j].f / 100; g.fillStyle = "#8ee2f0"; g.fillRect(x, ft, tw, y + th - ft); g.fillStyle = "#33c4de"; g.fillRect(x, ft, tw, 3); g.restore()
                shape(); g.lineWidth = 2.5; g.stroke()
                g.fillStyle = "#18101a"; g.beginPath(); g.arc(x + tw / 2, y + 16, 4, 0, 2 * Math.PI); g.fill()
                g.textAlign = "center"; g.fillStyle = "#94398f"; g.font = "15px '" + b.face + "'"; g.fillText(b.tags[j].n, x + tw / 2, y + 50)
                g.fillStyle = "#c82824"; g.font = (b.tags[j].s.length > 5 ? "13px '" : "20px '") + b.face + "'"; g.fillText(b.tags[j].s, x + tw / 2, y + 82)
            }
        }
    }
    Text { x: 30; y: 64; text: Qt.formatTime(b.now, "h:mm"); color: "#ee3a2f"; style: Text.Outline; styleColor: "#18101a"; font.family: b.face; font.pixelSize: 60 }
    Text { x: 32; y: 128; text: Qt.formatDate(b.now, "dddd d MMM").toLowerCase(); color: "#94398f"; font.family: b.face; font.pixelSize: 16 }
}
