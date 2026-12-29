import QtQuick
import "../code/parse.js" as P

// A quiet, restrained memorial piece in black and white. A sheet of thin typewriter paper holds the date and time and the
// readings typed in a column — processor, memory, graphics load, video memory used / total (disk and swap without a
// graphics card), load and uptime. Below it, a row of memorial candles burns steadily in the dark, flickering softly while
// idle. A single short red thread lies across the paper — the only colour in the frame.
Item {
    id: r
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#1e1e1e"
    property color muted: "#686866"
    property color accent: "#aa1e22"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Libre Caslon Text"
    property date now: new Date()
    property real t: 0
    implicitWidth: 440
    implicitHeight: 420
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: r.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    onTChanged: flames.requestPaint()

    Rectangle { anchors.fill: parent; color: "#141414" }
    Rectangle {
        x: 40; y: 16; width: parent.width - 80; height: 250; color: "#e4e2dc"; rotation: -0.6; antialiasing: true
        Column { x: 26; y: 18; spacing: 3
            Text { text: Qt.formatDate(r.now, "d MMMM yyyy"); color: "#2a2a2a"; font.family: r.face; font.pixelSize: 14 }
            Text { text: Qt.formatTime(r.now, "h:mm"); color: "#1e1e1e"; font.family: r.face; font.pixelSize: 46 }
            Rectangle { width: 300; height: 1; color: "#8a8a86" }
            Item { width: 1; height: 6 }
            Repeater { model: [ "processor . . . . . . " + P.pct(r.d.cpu) + "%", "memory . . . . . . . " + P.pct(r.d.mem) + "%",
                                r.gpu ? "graphics . . . . . . " + P.pct(r.d.gpu) + "%" : "disk . . . . . . . . " + P.pct(r.d.disk) + "%",
                                r.gpu ? "video memory . . . . " + P.vram(r.d) : "swap . . . . . . . . " + P.bytes(r.d.swapUsed, 1),
                                "load . . . . . . . . " + String(r.d.load || "0").split(" ")[0], "awake . . . . . . . " + P.uptime(r.d.uptime) ]
                Text { text: modelData; color: "#2a2a2a"; font.family: r.face; font.pixelSize: 13 } } }
        Rectangle { x: parent.width - 70; y: parent.height - 30; width: 44; height: 2; color: "#aa1e22"; rotation: -14; antialiasing: true }
    }
    Canvas {
        id: flames; x: 0; y: 286; width: parent.width; height: 134
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width
            for (var i = 0; i < 7; i++) {
                var cx = 50 + i * (W - 100) / 6, base = 120, h = 34 + (i % 3) * 10
                var glow = g.createRadialGradient(cx, base - h - 14, 0, cx, base - h - 14, 40); glow.addColorStop(0, "rgba(250,200,110,0.22)"); glow.addColorStop(1, "rgba(250,200,110,0)")
                g.fillStyle = glow; g.beginPath(); g.arc(cx, base - h - 14, 40, 0, 2 * Math.PI); g.fill()
                g.fillStyle = "#d8d4c8"; g.fillRect(cx - 8, base - h, 16, h)
                g.fillStyle = "#2a2a2a"; g.fillRect(cx - 0.6, base - h - 5, 1.2, 5)
                var fl = r.motion ? 0.9 + 0.1 * Math.sin(r.t * (2 + i * 0.3) + i) : 1, sway = r.motion ? 1.2 * Math.sin(r.t * 1.7 + i) : 0
                g.fillStyle = "rgba(255,226,150,0.95)"; g.beginPath(); g.moveTo(cx - 3.4, base - h - 4)
                g.quadraticCurveTo(cx - 3, base - h - 12 * fl, cx + sway, base - h - 18 * fl); g.quadraticCurveTo(cx + 3, base - h - 12 * fl, cx + 3.4, base - h - 4); g.closePath(); g.fill()
            }
        }
    }
    Timer { interval: 80; running: r.motion; repeat: true; onTriggered: r.t += 0.05 }
}
