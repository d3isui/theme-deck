import QtQuick
import "../code/parse.js" as P

// A total eclipse on black: the moon's dark disc with a soft white corona that swells and fades like a slow heartbeat while
// idle, quickening as the processor works. Around it run six thin concentric rings, each a different colour and each drawn
// as far round as one reading — processor, memory, graphics load, video memory used / total (disk and swap without a
// graphics card), load and disk or processes. The time and date sit beneath in thin type, with the readings listed.
Item {
    id: p
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#e8e8ec"
    property color muted: "#82828c"
    property color accent: "#3c8ce6"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Lexend"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: p.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property int ncore: (d.cores && d.cores.length) ? d.cores.length : 1
    readonly property var bands: [ { n: "CPU", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%", c: "#e63232" },
                                   { n: "MEM", f: v(d.mem), s: P.bytes(d.memUsed, 1), c: "#fa9628" },
                                   gpu ? { n: "GPU", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%", c: "#fae63c" } : { n: "DISK", f: v(d.disk), s: Math.round(v(d.disk)) + "%", c: "#fae63c" },
                                   gpu ? { n: "VRAM", f: v(P.vramPct(d)), s: P.vram(d), c: "#3cbe50" } : { n: "SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1), c: "#3cbe50" },
                                   { n: "LOAD", f: v(100 * Number(String(d.load || "0").split(" ")[0]) / ncore), s: String(d.load || "0").split(" ")[0], c: "#3c8ce6" },
                                   gpu ? { n: "DISK", f: v(d.disk), s: Math.round(v(d.disk)) + "%", c: "#8c50c8" } : { n: "PROCS", f: v(Number(d.procs || 0) / 6), s: String(d.procs || 0), c: "#8c50c8" } ]
    onTChanged: glass.requestPaint()

    Rectangle { anchors.fill: parent; color: "#060608" }
    Canvas {
        id: glass; x: 0; y: 0; width: parent.width; height: 300
        onPaint: {
            var g = getContext("2d"); g.reset(); var t = p.t, cx = 230, cy = 150
            var beat = p.motion ? Math.pow(Math.max(0, Math.sin(t * (1.2 + p.v(p.d.cpu) / 40))), 6) : 0.3
            var cor = g.createRadialGradient(cx, cy, 40, cx, cy, 70 + 14 * beat); cor.addColorStop(0, "rgba(255,255,255," + (0.55 + 0.35 * beat).toFixed(2) + ")"); cor.addColorStop(1, "rgba(255,255,255,0)")
            g.fillStyle = cor; g.beginPath(); g.arc(cx, cy, 90, 0, Math.PI * 2); g.fill()
            g.fillStyle = "#060608"; g.beginPath(); g.arc(cx, cy, 42, 0, Math.PI * 2); g.fill()
            for (var k = 0; k < 6; k++) { var rr = 92 + k * 10, f = p.bands[k].f / 100
                g.strokeStyle = "rgba(255,255,255,0.07)"; g.lineWidth = 4; g.beginPath(); g.arc(cx, cy, rr, 0, Math.PI * 2); g.stroke()
                g.strokeStyle = p.bands[k].c; g.lineWidth = 4; g.lineCap = "round"; g.beginPath(); g.arc(cx, cy, rr, -Math.PI / 2, -Math.PI / 2 + Math.max(0.02, f) * Math.PI * 2); g.stroke() }
        }
    }
    Text { x: 22; y: 300; text: Qt.formatTime(p.now, "HH:mm"); color: "#e8e8ec"; font.family: p.face; font.weight: Font.Light; font.pixelSize: 52 }
    Text { x: 24; y: 366; text: Qt.formatDate(p.now, "dddd d MMMM").toLowerCase(); color: "#82828c"; font.family: p.face; font.pixelSize: 13; font.letterSpacing: 2 }
    Text { x: 24; y: 388; text: "up " + P.uptime(p.d.uptime); color: "#82828c"; font.family: p.face; font.pixelSize: 12; font.letterSpacing: 2 }
    Grid { x: 214; y: 312; columns: 2; rowSpacing: 6; columnSpacing: 16
        Repeater { model: p.bands
            Row { spacing: 6; width: 104
                Rectangle { width: 8; height: 8; y: 4; color: modelData.c }
                Text { text: modelData.n; color: "#82828c"; font.family: p.face; font.pixelSize: 11; width: 40 }
                Text { text: modelData.s; color: "#e8e8ec"; font.family: p.face; font.pixelSize: modelData.s.length > 6 ? 10 : 12 } } } }
    Timer { interval: 50; running: p.motion; repeat: true; onTriggered: p.t += 0.05 }
}
