import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A little black-and-tan dog keeping watch over the machine. Its big ears perk straight up as the processor gets busy
// and flop sideways when things are quiet; it blinks now and then; and it reports every reading in dog.
Item {
    id: p
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#1e1a18"
    property color muted: "#6e645c"
    property color accent: "#aa6428"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Mali"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: p.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    property bool blink: false
    Timer { interval: 3800; running: p.visible && p.motion; repeat: true; onTriggered: { p.blink = true; unblink.start() } }
    Timer { id: unblink; interval: 160; onTriggered: p.blink = false }
    onBlinkChanged: dog.requestPaint()
    onDChanged: dog.requestPaint()
    readonly property var lines: [
        { n: "Zoomies", w: "processor", s: P.pct(d.cpu) + "%", f: v(d.cpu) },
        { n: "Belly", w: "memory", s: P.pct(d.mem) + "%", f: v(d.mem) }
    ].concat(P.hasGpu(d) ? [
        { n: "Squeaky toy", w: "graphics", s: P.pct(d.gpu) + "%", f: v(d.gpu) },
        { n: "Toy box", w: "video memory", s: P.vram(d), f: v(P.vramPct(d)) }] : []).concat([
        { n: "Awake for", w: "", s: P.uptime(d.uptime).split(" ").slice(0, 2).join(" "), f: -1 }])

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 6
        RowLayout {
            Layout.fillWidth: true; spacing: 10
            Canvas {
                id: dog; width: 150; height: 140
                onPaint: {
                    var g = getContext("2d"); g.reset(); var cx = 75, cy = 84, perk = p.v(p.d.cpu) / 100
                    function ear(s) {   // s = -1 left, 1 right; tilt outward when relaxed
                        var tilt = (1 - perk) * 0.6 * s
                        g.save(); g.translate(cx + s * 24, cy - 30); g.rotate(tilt)
                        g.fillStyle = "#1e1a18"; g.beginPath(); g.moveTo(-16, 10); g.lineTo(s * 4, -58); g.lineTo(16, 6); g.closePath(); g.fill()
                        g.fillStyle = "#e2b078"; g.beginPath(); g.moveTo(-9, 4); g.lineTo(s * 3, -44); g.lineTo(9, 2); g.closePath(); g.fill()
                        g.restore()
                    }
                    ear(-1); ear(1)
                    g.fillStyle = "#1e1a18"; g.beginPath(); g.ellipse(cx - 42, cy - 44, 84, 78); g.fill()
                    g.fillStyle = "#be7c42"; g.beginPath(); g.ellipse(cx - 24, cy - 2, 48, 40); g.fill()   // muzzle
                    g.fillStyle = "#e2c8a0"; g.beginPath(); g.ellipse(cx - 16, cy + 8, 32, 26); g.fill()
                    g.fillStyle = "#be7c42"; g.beginPath(); g.arc(cx - 18, cy - 24, 5, 0, 2 * Math.PI); g.fill(); g.beginPath(); g.arc(cx + 18, cy - 24, 5, 0, 2 * Math.PI); g.fill()   // eyebrow dots
                    if (p.blink) { g.strokeStyle = "#0a0808"; g.lineWidth = 2.5; g.beginPath(); g.moveTo(cx - 25, cy - 13); g.lineTo(cx - 11, cy - 13); g.moveTo(cx + 11, cy - 13); g.lineTo(cx + 25, cy - 13); g.stroke() }
                    else { g.fillStyle = "#0a0808"; g.beginPath(); g.arc(cx - 18, cy - 13, 7, 0, 2 * Math.PI); g.fill(); g.beginPath(); g.arc(cx + 18, cy - 13, 7, 0, 2 * Math.PI); g.fill()
                           g.fillStyle = "white"; g.beginPath(); g.arc(cx - 15, cy - 16, 2.2, 0, 2 * Math.PI); g.fill(); g.beginPath(); g.arc(cx + 21, cy - 16, 2.2, 0, 2 * Math.PI); g.fill() }
                    g.fillStyle = "#141010"; g.beginPath(); g.ellipse(cx - 9, cy + 2, 18, 12); g.fill()   // nose
                    g.strokeStyle = "#141010"; g.lineWidth = 2; g.beginPath(); g.moveTo(cx, cy + 14); g.quadraticCurveTo(cx - 6, cy + 22, cx - 12, cy + 18); g.moveTo(cx, cy + 14); g.quadraticCurveTo(cx + 6, cy + 22, cx + 12, cy + 18); g.stroke()
                }
            }
            Column {
                Layout.fillWidth: true; spacing: 0
                Text { text: Qt.formatTime(p.now, "h:mm"); color: p.text; font.family: p.face; font.pixelSize: 54; font.weight: Font.Bold }
                Text { text: Qt.formatDate(p.now, "dddd d MMMM"); color: p.muted; font.family: p.face; font.pixelSize: 15 }
                Text { text: p.v(p.d.cpu) > 70 ? "ears up! something's happening" : (p.v(p.d.cpu) > 30 ? "keeping an eye on things" : "snoozing on the couch"); color: p.accent; font.family: p.face; font.pixelSize: 14; font.italic: true }
            }
        }
        Repeater {
            model: p.lines
            RowLayout {
                Layout.fillWidth: true; spacing: 8
                Text { text: "🐾"; font.pixelSize: 13; color: p.accent }
                Text { text: modelData.n; color: p.text; font.family: p.face; font.pixelSize: 17; font.weight: Font.Bold; Layout.preferredWidth: 116 }
                Text { text: modelData.w; color: p.muted; font.family: p.face; font.pixelSize: 13; Layout.fillWidth: true }
                Text { text: modelData.s; color: p.text; font.family: p.face; font.pixelSize: 17; font.weight: Font.Bold }
            }
        }
    }
}
