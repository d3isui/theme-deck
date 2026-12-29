import QtQuick
import "../code/parse.js" as P

// A wheat field at dusk under a low gold sun, a stone arch of a distant amphitheatre on the horizon. The wheat sways in
// slow waves while idle; a hand-shaped gust passes through it now and then. Four marble columns stand in front —
// processor, memory, graphics load and video memory used / total (disk and swap without a graphics card) — each gilded from
// the base up to its reading. The time is carved into a stone tablet with the hour in Roman numerals beside it, the date,
// load and uptime below.
Item {
    id: w
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#34281a"
    property color muted: "#847258"
    property color accent: "#aa783c"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Cardo"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: w.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    function roman(n) { var r = "", m = [[10, "X"], [9, "IX"], [5, "V"], [4, "IV"], [1, "I"]]; n = n % 12 || 12; for (var i = 0; i < m.length; i++) while (n >= m[i][0]) { r += m[i][1]; n -= m[i][0] } return r }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var cols: [ { n: "CPU", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                  { n: "MEMORY", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                  gpu ? { n: "GPU", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "DISK", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                  gpu ? { n: "VRAM", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onTChanged: field.requestPaint()

    Canvas {
        id: field; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = w.t
            var sky = g.createLinearGradient(0, 0, 0, 190); sky.addColorStop(0, "#6a5a7a"); sky.addColorStop(0.6, "#e8a860"); sky.addColorStop(1, "#f8d890"); g.fillStyle = sky; g.fillRect(0, 0, W, H)
            g.fillStyle = "rgba(255,236,170,0.9)"; g.beginPath(); g.arc(120, 170, 30, 0, Math.PI * 2); g.fill()
            g.fillStyle = "#8a6a5a"; g.fillRect(300, 132, 130, 50); for (var a = 0; a < 6; a++) { g.fillStyle = "#5a4448"; g.beginPath(); g.arc(312 + a * 21, 152, 7, Math.PI, 0); g.fill(); g.fillRect(305 + a * 21, 152, 14, 18) }
            g.fillStyle = "#c89a4a"; g.fillRect(0, 180, W, H - 180)
            var gust = (t * 30) % (W + 300) - 150
            for (var r = 0; r < 6; r++) for (var i = 0; i < 70; i++) {
                var x = i * 7 + (r % 2) * 3, base = 190 + r * 22, dx = x - gust
                var sw = Math.sin(t * 1.2 + x * 0.03 + r) * 3 + (Math.abs(dx) < 60 ? (60 - Math.abs(dx)) / 6 : 0)
                g.strokeStyle = "rgba(" + (230 - r * 10) + "," + (190 - r * 10) + "," + (110 - r * 8) + ",0.9)"; g.lineWidth = 1.2
                g.beginPath(); g.moveTo(x, base + 22); g.quadraticCurveTo(x + sw * 0.3, base + 10, x + sw, base); g.stroke()
                g.fillStyle = "rgba(240,206,120,0.95)"; g.beginPath(); g.ellipse(x + sw - 1.6, base - 6, 3.2, 8); g.fill() }
        }
    }
    Rectangle {   // stone tablet
        x: 14; y: 14; width: 252; height: 118; radius: 3; color: "#e8e2d6"; border.color: "#a89c88"; border.width: 2
        Text { x: 12; y: -2; text: Qt.formatTime(w.now, "HH:mm"); color: "#34281a"; font.family: w.face; font.weight: Font.Bold; font.pixelSize: 62 }
        Text { x: 176; y: 18; text: w.roman(w.now.getHours()); color: "#962020"; font.family: w.face; font.weight: Font.Bold; font.pixelSize: 26 }
        Text { x: 12; y: 70; text: Qt.formatDate(w.now, "dddd d MMMM").toUpperCase(); color: "#5a4a36"; font.family: w.face; font.weight: Font.Bold; font.pixelSize: 13; font.letterSpacing: 2 }
        Text { x: 12; y: 90; text: "load " + String(w.d.load || "0").split(" ")[0] + "  ·  " + P.uptime(w.d.uptime) + " in the field"; color: "#847258"; font.family: w.face; font.pixelSize: 13 }
    }
    Row {
        x: 22; y: 300; spacing: 24
        Repeater { model: w.cols
            Column { spacing: 0
                Rectangle { anchors.horizontalCenter: parent.horizontalCenter; width: 70; height: 8; color: "#e8e2d6"; border.color: "#a89c88" }
                Item { anchors.horizontalCenter: parent.horizontalCenter; width: 52; height: 80
                    Rectangle { anchors.fill: parent; color: "#ece6da" }
                    Repeater { model: 4; Rectangle { x: 6 + index * 12; width: 2; height: 80; color: "#c8bea8" } }
                    Rectangle { anchors.bottom: parent.bottom; width: 52; height: 80 * modelData.f / 100; color: modelData.f > 85 ? "#962020" : "#d4a450"; opacity: 0.85
                        Behavior on height { enabled: w.motion; NumberAnimation { duration: 700 } } } }
                Rectangle { anchors.horizontalCenter: parent.horizontalCenter; width: 70; height: 8; color: "#e8e2d6"; border.color: "#a89c88" }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.n; color: "#34281a"; font.family: w.face; font.weight: Font.Bold; font.pixelSize: 12; font.letterSpacing: 1 }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.s; color: "#34281a"; font.family: w.face; font.weight: Font.Bold; font.pixelSize: modelData.s.length > 7 ? 12 : 16 } } }
    }
    Timer { interval: 80; running: w.motion; repeat: true; onTriggered: w.t += 0.08 }
}
