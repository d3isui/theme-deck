import QtQuick
import "../code/parse.js" as P

// A great live oak hung with Spanish moss swaying slowly while idle, in black and white, with one bright yellow thing in
// the frame: four lemon slices on a white porch rail, each a pie of segments that fills with yellow to its reading —
// processor, memory, graphics load and video memory used / total (disk and swap without a graphics card). A glass pitcher
// of lemonade with ice beads beside them. The time and date are written as a chapter heading, with load and uptime.
Item {
    id: sz
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#28220e"
    property color muted: "#7c7254"
    property color accent: "#c89600"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Young Serif"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: sz.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var slices: [ { n: "processor", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                    { n: "memory", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                    gpu ? { n: "graphics", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                    gpu ? { n: "video mem.", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onTChanged: oak.requestPaint()

    Canvas {
        id: oak; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = sz.t
            var gr = g.createLinearGradient(0, 0, 0, H); gr.addColorStop(0, "#d8d8d4"); gr.addColorStop(1, "#8a8a86"); g.fillStyle = gr; g.fillRect(0, 0, W, H)
            g.fillStyle = "#2a2a28"; g.fillRect(320, 90, 30, 230)
            g.strokeStyle = "#2a2a28"; g.lineWidth = 10; g.beginPath(); g.moveTo(335, 130); g.quadraticCurveTo(220, 80, 60, 100); g.stroke(); g.beginPath(); g.moveTo(335, 110); g.quadraticCurveTo(400, 60, W, 70); g.stroke()
            g.fillStyle = "#3a3a38"; for (var c = 0; c < 10; c++) { g.beginPath(); g.ellipse(40 + c * 44, 20 + (c % 3) * 14, 90, 70); g.fill() }
            g.strokeStyle = "rgba(120,124,110,0.9)"; g.lineWidth = 1.6
            for (var m = 0; m < 26; m++) { var mx = 50 + m * 16, my = 80 + (m % 4) * 6, sw = Math.sin(t * 0.8 + m) * 6, ln = 30 + (m * 13) % 50
                g.beginPath(); g.moveTo(mx, my); g.quadraticCurveTo(mx + sw * 0.5, my + ln * 0.5, mx + sw, my + ln); g.stroke() }
            g.fillStyle = "#f4f4f0"; g.fillRect(0, 300, W, 16); g.fillStyle = "#dcdcd6"; g.fillRect(0, 316, W, H - 316)
            for (var p = 0; p < 12; p++) { g.fillStyle = "#f4f4f0"; g.fillRect(10 + p * 40, 316, 10, H - 316) }
        }
    }
    Rectangle { x: 10; y: 10; width: 262; height: 104; color: "#f4f4f0"; opacity: 0.92; border.color: "#1a1a18"; border.width: 1 }
    Text { x: 18; y: 14; text: "chapter " + Qt.formatTime(sz.now, "h:mm"); color: "#1a1a18"; font.family: sz.face; font.pixelSize: 40 }
    Text { x: 20; y: 64; text: Qt.formatDate(sz.now, "dddd, d MMMM"); color: "#3a3a36"; font.family: sz.face; font.italic: true; font.pixelSize: 16 }
    Text { x: 20; y: 86; text: "load " + String(sz.d.load || "0").split(" ")[0] + "  ·  " + P.uptime(sz.d.uptime); color: "#4a4a46"; font.family: sz.face; font.pixelSize: 13 }
    Row {
        x: 14; y: 222; spacing: 12
        Repeater { model: sz.slices
            Column { spacing: 2; width: 74
                Canvas { width: 74; height: 74; property real f: modelData.f; onFChanged: requestPaint()
                    onPaint: { var g = getContext("2d"); g.reset(); var cx = 37, cy = 37
                        g.fillStyle = "#e6b41e"; g.beginPath(); g.arc(cx, cy, 34, 0, Math.PI * 2); g.fill(); g.fillStyle = "#fcf6d6"; g.beginPath(); g.arc(cx, cy, 30, 0, Math.PI * 2); g.fill()
                        var n = Math.round(f / 100 * 10); for (var k = 0; k < 10; k++) { var a0 = -Math.PI / 2 + k * Math.PI / 5 + 0.03, a1 = a0 + Math.PI / 5 - 0.06
                            g.fillStyle = k < n ? (f > 85 ? "#f0a028" : "#fadc3c") : "rgba(250,220,60,0.18)"; g.beginPath(); g.moveTo(cx, cy); g.arc(cx, cy, 27, a0, a1); g.closePath(); g.fill() }
                        g.fillStyle = "#fcf6d6"; g.beginPath(); g.arc(cx, cy, 5, 0, Math.PI * 2); g.fill() } }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.n; color: "#1a1a18"; font.family: sz.face; font.pixelSize: 12 }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.s; color: "#1a1a18"; font.family: sz.face; font.pixelSize: modelData.s.length > 6 ? 12 : 16 } } }
    }
    Item {   // pitcher
        x: 368; y: 200; width: 80; height: 110
        Rectangle { x: 6; y: 10; width: 60; height: 98; radius: 8; color: "#fadc3c"; opacity: 0.85; border.color: "#f4f4f0"; border.width: 3 }
        Rectangle { x: 62; y: 26; width: 16; height: 44; radius: 8; color: "transparent"; border.color: "#f4f4f0"; border.width: 4 }
        Repeater { model: 4; Rectangle { x: 14 + (index % 2) * 22; y: 22 + index * 18 + (sz.motion ? Math.sin(sz.t + index) * 2 : 0); width: 16; height: 14; radius: 3; color: "#ffffff"; opacity: 0.7 } }
    }
    Timer { interval: 80; running: sz.motion; repeat: true; onTriggered: sz.t += 0.08 }
}
