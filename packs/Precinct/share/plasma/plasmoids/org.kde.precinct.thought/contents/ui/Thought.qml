import QtQuick
import "../code/parse.js" as P

// A painted harbour at dawn on the left, done in thick oil daubs of teal, ochre and rust that shimmer faintly while idle;
// on the right, a scrolling log of the voices in your head, each naming its part of the mind in its own colour and
// reporting on a reading — processor (intellect), memory (psyche), graphics load or disk (physique), video memory used /
// total or swap (motorics) — the newest line typing itself out. The time heads the log in Baskerville.
Item {
    id: t
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#24201e"
    property color muted: "#70685e"
    property color accent: "#aa3c3c"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Libre Baskerville"
    property date now: new Date()
    property real sh: 0
    property int typed: 999
    implicitWidth: 480
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: t.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    function mood(f) { return f > 75 ? "it is straining" : (f > 40 ? "it is working" : (f > 10 ? "it is ticking over" : "it is barely awake")) }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var voices: [
        { k: "INTELLECT", c: "#3c8cbe", s: "The processor is " + P.pct(d.cpu) + "% busy — " + mood(v(d.cpu)) + "." },
        { k: "PSYCHE", c: "#7a5ab4", s: "Memory, " + P.pct(d.mem) + "% full. You carry " + P.bytes(d.memUsed) + " of it." },
        gpu ? { k: "PHYSIQUE", c: "#c84650", s: "Graphics at " + P.pct(d.gpu) + "%. " + (v(d.gpu) > 50 ? "Your heart pounds." : "Your muscles rest.") }
            : { k: "PHYSIQUE", c: "#c84650", s: "The disk is " + P.pct(d.disk) + "% full. " + (v(d.disk) > 70 ? "Heavy." : "Light enough.") },
        gpu ? { k: "MOTORICS", c: "#c8a028", s: "Video memory " + P.vram(d) + ". Load " + String(d.load || "0").split(" ")[0] + "." }
            : { k: "MOTORICS", c: "#c8a028", s: "Swap " + P.bytes(d.swapUsed, 1) + ". Load " + String(d.load || "0").split(" ")[0] + "." } ]
    onShChanged: paint.requestPaint()

    Rectangle { anchors.fill: parent; radius: 3; color: "#e8e0cc"; border.color: "#2e2a26"; border.width: 2 }
    Canvas {
        id: paint; x: 6; y: 6; width: 190; height: parent.height - 12
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height
            function daub(x, y, w, h, c, a) { g.fillStyle = c; g.globalAlpha = a; g.beginPath(); g.ellipse(x, y, w, h); g.fill(); g.globalAlpha = 1 }
            var s = t.sh
            for (var i = 0; i < 120; i++) { var y = (i * 37) % (H * 0.55), x = (i * 61) % W
                daub(x - 10, y, 34, 14, ["#7cb4b0", "#e0c088", "#a8c8c0", "#f0d8a8"][i % 4], 0.55 + 0.15 * Math.sin(s + i)) }
            for (var j = 0; j < 90; j++) { var yy = H * 0.55 + (j * 29) % (H * 0.45), xx = (j * 53) % W
                daub(xx - 12, yy, 38, 12, ["#3c7878", "#2e5a5e", "#5a8a84", "#c87a46"][j % 4], 0.6 + 0.15 * Math.sin(s * 1.3 + j)) }
            g.fillStyle = "#3a2e2a"; g.fillRect(30, H * 0.36, 14, H * 0.2); g.fillRect(36, H * 0.30, 3, H * 0.06)   // a crane and buildings
            g.fillRect(90, H * 0.42, 50, H * 0.14); g.fillRect(150, H * 0.46, 30, H * 0.1)
            g.strokeStyle = "#3a2e2a"; g.lineWidth = 3; g.beginPath(); g.moveTo(37, H * 0.30); g.lineTo(100, H * 0.24); g.lineTo(100, H * 0.34); g.stroke()
            daub(W * 0.62, H * 0.12, 40, 40, "#f0a858", 0.8)
        }
    }
    Column {
        x: 214; y: 14; width: parent.width - 232; spacing: 4
        Text { text: Qt.formatTime(t.now, "h:mm"); color: "#24201e"; font.family: t.face; font.weight: Font.Bold; font.pixelSize: 52 }
        Text { text: Qt.formatDate(t.now, "dddd, d MMMM"); color: "#70685e"; font.family: t.face; font.italic: true; font.pixelSize: 14 }
        Rectangle { width: parent.width; height: 2; color: "#2e2a26" }
        Item { width: 1; height: 6 }
        Repeater { model: t.voices
            Text { width: parent.width; wrapMode: Text.WordWrap; textFormat: Text.StyledText; font.family: t.face; font.pixelSize: 13; lineHeight: 1.1; color: "#24201e"
                   text: "<b><font color='" + modelData.c + "'>" + modelData.k + "</font></b> — " + (index === 3 ? modelData.s.substring(0, t.typed) : modelData.s) } }
    }
    Timer { interval: 120; running: t.motion; repeat: true; onTriggered: t.sh += 0.08 }
    Timer { interval: 60; running: t.motion; repeat: true; onTriggered: t.typed = t.typed > t.voices[3].s.length + 60 ? 0 : t.typed + 1 }
}
