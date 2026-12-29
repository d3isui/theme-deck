import QtQuick
import "../code/parse.js" as P

// An open notebook on a desk under a lamp, rain running down the window behind it while idle. Everything is handwritten on
// the ruled page: the time, the date, and a line each for processor, memory, graphics load and video memory used / total
// (disk and swap without a graphics card) — the value, then a row of tally marks struck through in fives — plus load and
// uptime. The writing jitters faintly, like a scratched title card.
Item {
    id: n
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#ded6c0"
    property color muted: "#8c8674"
    property color accent: "#dcbe6e"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Caveat"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: n.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var lines: [ { n: "cpu", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                   { n: "memory", f: v(d.mem), s: P.bytes(d.memUsed, 1) + " of " + P.bytes(d.memTotal, 0) },
                                   gpu ? { n: "gpu", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                   gpu ? { n: "vram", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    readonly property real jx: motion ? (Math.sin(t * 37) > 0.93 ? 1.2 : 0) : 0
    onTChanged: rain.requestPaint()

    Rectangle { anchors.fill: parent; color: "#1c1d18" }
    Canvas {   // the window and the rain
        id: rain; x: 0; y: 0; width: parent.width; height: 120
        onPaint: { var g = getContext("2d"); g.reset(); var t = n.t
            g.fillStyle = "#2a2e2a"; g.fillRect(0, 0, width, height)
            g.fillStyle = "#3a3e36"; for (var b = 0; b < 8; b++) g.fillRect(b * 62 + 10, 40 + (b * 23) % 30, 40, 80)
            g.fillStyle = "rgba(230,200,120,0.5)"; for (var w = 0; w < 14; w++) g.fillRect((w * 47) % width + 14, 54 + (w * 19) % 50, 4, 6)
            g.strokeStyle = "rgba(200,210,200,0.35)"; g.lineWidth = 1
            for (var i = 0; i < 46; i++) { var x = (i * 37) % width, y = ((t * 140 + i * 53) % 150) - 30; g.beginPath(); g.moveTo(x, y); g.lineTo(x - 2, y + 14); g.stroke() }
            g.fillStyle = "#14150f"; g.fillRect(0, 116, width, 4); g.fillRect(width / 2 - 2, 0, 4, 120) }
    }
    Rectangle { anchors.horizontalCenter: parent.horizontalCenter; y: 60; width: 300; height: 300; radius: 150; color: "#dcbe6e"; opacity: 0.07 }
    Rectangle {   // notebook
        x: 26; y: 104; width: parent.width - 52; height: 322; color: "#ece4c8"; rotation: -1.2; antialiasing: true
        Repeater { model: 12; Rectangle { x: 0; y: 34 + index * 24; width: parent.width; height: 1; color: "#9ab0c4"; opacity: 0.6 } }
        Rectangle { x: 40; y: 0; width: 1; height: parent.height; color: "#b45a4a"; opacity: 0.6 }
        Item { x: 50 + n.jx; y: 2; width: parent.width - 60; height: parent.height
            Text { y: 0; text: Qt.formatTime(n.now, "h:mm"); color: "#1e2234"; font.family: n.face; font.weight: Font.Bold; font.pixelSize: 54 }
            Text { x: 150; y: 22; text: Qt.formatDate(n.now, "ddd d MMMM"); color: "#1e2234"; font.family: n.face; font.pixelSize: 24; rotation: -2 }
            Column { y: 76; spacing: 4
                Repeater { model: n.lines
                    Item { width: 340; height: 44
                        Text { text: modelData.n + " — " + modelData.s; color: modelData.f > 85 ? "#8c3c28" : "#1e2234"; font.family: n.face; font.weight: Font.DemiBold; font.pixelSize: 22 }
                        Row { x: 0; y: 26; spacing: 10
                            Repeater { id: tally; property real pf: modelData.f; model: Math.ceil(Math.round(modelData.f / 5) / 5)
                                Item { width: 22; height: 16; property int k: Math.min(5, Math.round(tally.pf / 5) - index * 5)
                                    Repeater { model: Math.min(4, parent.k); Rectangle { x: 2 + index * 5; y: 1; width: 1.6; height: 14; color: "#1e2234"; rotation: (index % 2 ? 4 : -3) } }
                                    Rectangle { visible: parent.k >= 5; x: -1; y: 7; width: 24; height: 1.6; color: "#1e2234"; rotation: -24 } } } } } } }
            Text { y: 266; text: "load " + String(n.d.load || "0").split(" ")[0] + "   ·   awake " + P.uptime(n.d.uptime); color: "#4a4a54"; font.family: n.face; font.pixelSize: 20 }
        }
    }
    Timer { interval: 60; running: n.motion; repeat: true; onTriggered: n.t += 0.06 }
}
