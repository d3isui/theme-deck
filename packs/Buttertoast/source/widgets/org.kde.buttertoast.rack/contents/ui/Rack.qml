import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A slice of Saturday. An olive track-jacket panel with twin white stripes down each side, the time in fat comic
// lettering with a rugby-hooped band under it, and a row of toast: each slice gets buttered further up as its reading
// (processor, memory, graphics load, video memory used / total) climbs.
Item {
    id: t
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#f8f4e0"
    property color muted: "#babb96"
    property color accent: "#fce068"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Bangers"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: 330
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: t.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    onDChanged: rack.requestPaint()
    // idle: now and then a slice pops up out of the rack, taking turns
    property int popIdx: 0
    property real pop: 0
    onPopChanged: rack.requestPaint()
    SequentialAnimation {
        id: popA
        NumberAnimation { target: t; property: "pop"; to: 16; duration: 220; easing.type: Easing.OutQuad }
        NumberAnimation { target: t; property: "pop"; to: 0; duration: 420; easing.type: Easing.OutBounce }
    }
    Timer { interval: 8000; running: t.motion; repeat: true; onTriggered: { t.popIdx = (t.popIdx + 1) % Math.max(1, t.slices.length); popA.restart() } }
    readonly property var slices: [
        { n: "CPU", s: P.pct(d.cpu) + "%", f: v(d.cpu) },
        { n: "MEM", s: P.pct(d.mem) + "%", f: v(d.mem) }
    ].concat(P.hasGpu(d) ? [
        { n: "GPU", s: P.pct(d.gpu) + "%", f: v(d.gpu) },
        { n: "VRAM", s: P.vram(d).replace(" / ", "/").replace(/\.0G/g, "G"), f: v(P.vramPct(d)) }] : [])

    Canvas {
        id: rack; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height
            g.fillStyle = "#7a881e"; g.fillRect(0, 0, W, H)
            g.fillStyle = "#5c6816"; g.fillRect(0, 0, 34, H); g.fillRect(W - 34, 0, 34, H)
            g.fillStyle = "#fcfaf4"
            var xs = [12, 18, W - 20, W - 14]
            for (var k = 0; k < 4; k++) g.fillRect(xs[k], 0, 2.5, H)
            for (var i = 0; i < 5; i++) { g.fillStyle = i % 2 ? "#fcfaf4" : "#de2628"; g.fillRect(34, 104 + i * 6, W - 68, 6) }
            g.strokeStyle = "#1a140e"; g.lineWidth = 2.5; g.strokeRect(34, 104, W - 68, 30)
            var n = t.slices.length, cw = (W - 80) / n, sw = Math.min(74, cw - 14)
            for (var j = 0; j < n; j++) {
                var x = 40 + j * cw + (cw - sw) / 2, y = 156 - (j === t.popIdx ? t.pop : 0), h = sw * 1.02
                function slice(ins) {
                    g.beginPath(); g.moveTo(x + ins, y + h - ins); g.lineTo(x + ins, y + h * 0.36)
                    g.quadraticCurveTo(x - sw * 0.08 + ins * 2, y + ins, x + sw * 0.25, y + ins)
                    g.quadraticCurveTo(x + sw * 0.5, y - sw * 0.07 + ins * 2, x + sw * 0.75, y + ins)
                    g.quadraticCurveTo(x + sw * 1.08 - ins * 2, y + ins, x + sw - ins, y + h * 0.36)
                    g.lineTo(x + sw - ins, y + h - ins); g.closePath()
                }
                slice(0); g.fillStyle = "#a0602c"; g.fill(); g.strokeStyle = "#1a140e"; g.lineWidth = 2.5; g.stroke()
                slice(6); g.fillStyle = "#e8b668"; g.fill()
                g.save(); slice(6); g.clip()
                var top = y + h - 6 - (h - 12) * t.slices[j].f / 100
                g.fillStyle = "#fce068"; g.fillRect(x, top, sw, y + h - top)
                g.fillStyle = "#fff4b8"; g.fillRect(x, top, sw, 3)
                g.restore()
                g.fillStyle = "#fcfaf4"; g.font = "20px '" + t.face + "'"; g.textAlign = "center"
                g.fillText(t.slices[j].s, x + sw / 2, y + h + 26)
                g.fillStyle = "#fce068"; g.font = "15px '" + t.face + "'"; g.fillText(t.slices[j].n, x + sw / 2, y + h + 44)
            }
        }
    }
    Text { x: 44; y: 6; text: Qt.formatTime(t.now, "h:mm"); color: "#fce068"; style: Text.Outline; styleColor: "#1a140e"; font.family: t.face; font.pixelSize: 84 }
    Text { anchors.right: parent.right; anchors.rightMargin: 44; y: 22; text: Qt.formatDate(t.now, "dddd").toUpperCase(); color: "#fcfaf4"; style: Text.Outline; styleColor: "#1a140e"; font.family: t.face; font.pixelSize: 26; font.letterSpacing: 1 }
    Text { anchors.right: parent.right; anchors.rightMargin: 44; y: 54; text: Qt.formatDate(t.now, "d MMMM").toUpperCase(); color: "#9ca0d8"; style: Text.Outline; styleColor: "#1a140e"; font.family: t.face; font.pixelSize: 22; font.letterSpacing: 1 }
}
