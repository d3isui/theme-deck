import QtQuick
import "../code/parse.js" as P

// The conversation wheel. Six options round a ring, each filling outward with its reading: on the right, processor
// (paragon blue), memory and graphics load (renegade red); on the left, video memory used / total, disk and system load
// (disk and swap for the graphics pair without a graphics card). The clock in Electrolize sits in the hub; while idle the
// highlight drifts from option to option as if someone were thinking about what to say.
Item {
    id: r
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#e2eaf4"
    property color muted: "#8291a5"
    property color accent: "#ff8c32"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Electrolize"
    property date now: new Date()
    property int hover: 0
    readonly property color holo: "#ff8c32"
    implicitWidth: 440
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: r.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property real cores: (d.cores && d.cores.length) ? d.cores.length : 1
    // clockwise from the top right
    readonly property var opts: [
        { n: "PROCESSOR", f: v(d.cpu), s: P.pct(d.cpu) + "%", c: "#3c8cff" },
        { n: "MEMORY", f: v(d.mem), s: P.pct(d.mem) + "%", c: "#d6e2f0" },
        gpu ? { n: "GRAPHICS", f: v(d.gpu), s: P.pct(d.gpu) + "%", c: "#e63c3c" } : { n: "DISK", f: v(d.disk), s: P.pct(d.disk) + "%", c: "#e63c3c" },
        gpu ? { n: "VIDEO MEM", f: v(P.vramPct(d)), s: P.bytes(d.vramUsed), c: "#ff8c32" }
            : { n: "SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1), c: "#ff8c32" },
        gpu ? { n: "DISK", f: v(d.disk), s: P.pct(d.disk) + "%", c: "#ff8c32" } : { n: "TEMP", f: v(d.cpuTemp), s: P.temp(d.cpuTemp), c: "#ff8c32" },
        { n: "LOAD", f: v(100 * parseFloat(String(d.load || "0").split(" ")[0]) / r.cores), s: String(d.load || "0").split(" ")[0], c: "#ff8c32" }
    ]
    onOptsChanged: wheel.requestPaint()
    onHoverChanged: wheel.requestPaint()
    // option centres: right side at -60, 0, 60 degrees; left side at 120, 180, 240
    readonly property var angles: [-60, 0, 60, 120, 180, 240]

    Canvas {
        id: wheel
        anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var cx = width / 2, cy = height / 2, r0 = 70, r1 = 160
            g.strokeStyle = "rgba(255,140,50,0.10)"; g.lineWidth = 1   // a faint holo hex field
            for (var hy = 10; hy < height; hy += 26) for (var hx = (hy / 26) % 2 ? 15 : 0; hx < width; hx += 30) {
                g.beginPath(); for (var k = 0; k <= 6; k++) { var a = Math.PI / 3 * k + Math.PI / 6; g.lineTo(hx + 9 * Math.cos(a), hy + 9 * Math.sin(a)) } g.stroke() }
            for (var i = 0; i < 6; i++) {
                var mid = r.angles[i] * Math.PI / 180, half = 26 * Math.PI / 180, o = r.opts[i], lit = i === r.hover
                g.fillStyle = lit ? "rgba(34,56,96,0.92)" : "rgba(10,16,28,0.82)"
                g.beginPath(); g.arc(cx, cy, r1, mid - half, mid + half); g.arc(cx, cy, r0, mid + half, mid - half, true); g.closePath(); g.fill()
                var rf = r0 + (r1 - r0) * o.f / 100   // the reading fills outward from the hub
                g.fillStyle = o.c; g.globalAlpha = lit ? 0.85 : 0.55
                g.beginPath(); g.arc(cx, cy, rf, mid - half, mid + half); g.arc(cx, cy, r0, mid + half, mid - half, true); g.closePath(); g.fill()
                g.globalAlpha = 1
                g.strokeStyle = lit ? "#ffffff" : "rgba(255,140,50,0.8)"; g.lineWidth = lit ? 2.2 : 1.2
                g.beginPath(); g.arc(cx, cy, r1, mid - half, mid + half); g.arc(cx, cy, r0, mid + half, mid - half, true); g.closePath(); g.stroke()
            }
            g.fillStyle = "rgba(8,12,22,0.92)"; g.beginPath(); g.arc(cx, cy, r0 - 8, 0, 2 * Math.PI); g.fill()
            g.strokeStyle = "#ff8c32"; g.lineWidth = 2; g.beginPath(); g.arc(cx, cy, r0 - 8, 0, 2 * Math.PI); g.stroke()
        }
    }
    Column { anchors.centerIn: parent; spacing: 0
        Text { anchors.horizontalCenter: parent.horizontalCenter; text: Qt.formatTime(r.now, "HH:mm"); color: "#eef4fc"; font.family: r.face; font.pixelSize: 34 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; text: Qt.formatDate(r.now, "yyyy.MM.dd"); color: "#ff8c32"; font.family: r.face; font.pixelSize: 12 } }
    Repeater {   // the options' words, inside their wedges
        model: r.opts
        Column {
            property real a: r.angles[index] * Math.PI / 180
            x: r.width / 2 + 116 * Math.cos(a) - width / 2; y: r.height / 2 + 116 * Math.sin(a) - height / 2
            width: 86; spacing: 0
            Text { width: parent.width; horizontalAlignment: Text.AlignHCenter; text: modelData.s; color: "#ffffff"; font.family: r.face; font.pixelSize: modelData.s.length > 5 ? 15 : 20 }
            Text { width: parent.width; horizontalAlignment: Text.AlignHCenter; text: modelData.n; color: index === r.hover ? "#ffffff" : "#ffb070"; font.family: r.face; font.pixelSize: 10; font.letterSpacing: 1 }
        }
    }
    Timer { interval: 2400; running: r.motion; repeat: true; onTriggered: r.hover = (r.hover + 1 + Math.floor(Math.random() * 2)) % 6 }
}
