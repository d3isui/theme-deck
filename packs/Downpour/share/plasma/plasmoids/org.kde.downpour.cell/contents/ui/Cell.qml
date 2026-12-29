import QtQuick
import "../code/parse.js" as P

// A stone cell wall in the rain. A barred window at the top shows the storm, rain slanting past while idle. Pinned to the
// wall is a poster of a sunlit beach, its lower corner curled up to show the dark tunnel behind — the tunnel runs deeper
// the longer the machine has been up today. Chalked on the stone: the time, the date, tally marks for the hours of uptime,
// and the readings — processor, memory, graphics load and video memory used / total (disk and swap without a graphics card).
Item {
    id: c
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#dce2e6"
    property color muted: "#848e98"
    property color accent: "#82aad2"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Crimson Pro"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: c.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property real up: Number(d.uptime) || 0
    readonly property int hours: Math.floor(up / 3600)
    onTChanged: rain.requestPaint()

    Canvas {   // the wall
        anchors.fill: parent
        onPaint: { var g = getContext("2d"); g.reset(); var W = width, H = height
            g.fillStyle = "#4a4e54"; g.fillRect(0, 0, W, H)
            for (var r = 0; r < H / 28 + 1; r++) for (var k = -1; k < W / 56 + 1; k++) { var x = k * 56 + (r % 2) * 28, y = r * 28
                g.fillStyle = "rgb(" + (78 + (r * 7 + k * 13) % 14) + "," + (82 + (r * 5 + k * 11) % 14) + "," + (88 + (r * 3 + k * 7) % 14) + ")"; g.fillRect(x + 1.5, y + 1.5, 53, 25) } } }
    Rectangle { x: 26; y: 18; width: 150; height: 96; color: "#1a2430"; border.color: "#2a2e32"; border.width: 6
        Canvas { id: rain; anchors.fill: parent; anchors.margins: 6
            onPaint: { var g = getContext("2d"); g.reset(); var W = width, H = height
                var sk = g.createLinearGradient(0, 0, 0, H); sk.addColorStop(0, "#2c3c50"); sk.addColorStop(1, "#46586c"); g.fillStyle = sk; g.fillRect(0, 0, W, H)
                g.strokeStyle = "rgba(200,220,240,0.55)"; g.lineWidth = 1
                for (var i = 0; i < 40; i++) { var x = (i * 37 + c.t * 80) % (W + 20) - 10, y = (i * 53 + c.t * 260) % (H + 20) - 10; g.beginPath(); g.moveTo(x, y); g.lineTo(x - 4, y + 12); g.stroke() } } }
        Repeater { model: 4; Rectangle { x: 6 + (index + 1) * 138 / 5 - 3; y: 0; width: 6; height: 96; color: "#2a2e32" } } }
    Rectangle {   // the poster
        x: 214; y: 20; width: 220; height: 280; color: "#e6dcc4"; border.color: "#bcb094"
        Canvas { anchors.fill: parent; anchors.margins: 10
            onPaint: { var g = getContext("2d"); g.reset(); var W = width, H = height
                var sk = g.createLinearGradient(0, 0, 0, H * 0.6); sk.addColorStop(0, "#5aa8dc"); sk.addColorStop(1, "#b4dcf0"); g.fillStyle = sk; g.fillRect(0, 0, W, H * 0.6)
                g.fillStyle = "#fff0b0"; g.beginPath(); g.arc(W * 0.72, H * 0.18, 18, 0, 2 * Math.PI); g.fill()
                g.fillStyle = "#2e86c0"; g.fillRect(0, H * 0.5, W, H * 0.16)
                g.fillStyle = "#e6d4a8"; g.beginPath(); g.moveTo(0, H * 0.66); g.quadraticCurveTo(W * 0.5, H * 0.6, W, H * 0.7); g.lineTo(W, H); g.lineTo(0, H); g.closePath(); g.fill()
                g.strokeStyle = "rgba(255,255,255,0.8)"; g.lineWidth = 2; g.beginPath(); g.moveTo(0, H * 0.66); g.quadraticCurveTo(W * 0.5, H * 0.6, W, H * 0.7); g.stroke()
                g.fillStyle = "#3a2a20"; g.fillRect(W * 0.2, H * 0.48, 40, 3); g.fillRect(W * 0.2 + 18, H * 0.36, 2, 14)   // a little boat
                g.fillStyle = "#f4f0e8"; g.beginPath(); g.moveTo(W * 0.2 + 20, H * 0.36); g.lineTo(W * 0.2 + 34, H * 0.47); g.lineTo(W * 0.2 + 20, H * 0.47); g.closePath(); g.fill() } }
        Canvas { anchors.right: parent.right; anchors.bottom: parent.bottom; width: 120; height: 120   // the curled corner and the tunnel
            property real depth: Math.min(1, c.up % 86400 / 86400); onDepthChanged: requestPaint()
            onPaint: { var g = getContext("2d"); g.reset(); var W = width, H = height, k = 0.35 + 0.65 * depth
                g.fillStyle = "#0a0a0c"; g.beginPath(); g.moveTo(W, H - 110 * k); g.lineTo(W, H); g.lineTo(W - 110 * k, H); g.closePath(); g.fill()
                var hole = g.createRadialGradient(W - 22, H - 22, 2, W - 22, H - 22, 50 * k); hole.addColorStop(0, "#000"); hole.addColorStop(1, "#1c1a18"); g.fillStyle = hole; g.beginPath(); g.arc(W - 22, H - 22, 40 * k, 0, 2 * Math.PI); g.fill()
                g.fillStyle = "#d4c8a8"; g.beginPath(); g.moveTo(W, H - 110 * k); g.quadraticCurveTo(W - 60 * k, H - 70 * k, W - 110 * k, H); g.lineTo(W - 70 * k, H - 70 * k); g.closePath(); g.fill()
                g.strokeStyle = "#a89c80"; g.lineWidth = 1; g.stroke() } }
        Repeater { model: 2; Rectangle { x: index ? parent.width - 12 : 4; y: 4; width: 8; height: 8; radius: 4; color: "#8a7a5a" } } }
    Column {   // chalk
        x: 26; y: 128; spacing: 2
        Text { text: Qt.formatTime(c.now, "h:mm"); color: "#ecece6"; font.family: c.face; font.weight: Font.Medium; font.pixelSize: 60; opacity: 0.92 }
        Text { text: Qt.formatDate(c.now, "dddd, d MMMM"); color: "#d8d8d0"; font.family: c.face; font.italic: true; font.pixelSize: 16; opacity: 0.9 }
        Item { width: 1; height: 8 }
        Repeater { model: [ ["processor", P.pct(c.d.cpu) + "%"], ["memory", P.pct(c.d.mem) + "%"], c.gpu ? ["graphics", P.pct(c.d.gpu) + "%"] : ["disk", P.pct(c.d.disk) + "%"],
                            c.gpu ? ["video mem", P.vram(c.d)] : ["swap", P.bytes(c.d.swapUsed, 1)], ["load", String(c.d.load || "0").split(" ")[0]] ]
            Row { spacing: 8; Text { width: 76; text: modelData[0]; color: "#c8c8c0"; font.family: c.face; font.italic: true; font.pixelSize: 15 }
                  Text { text: modelData[1]; color: "#f0f0ea"; font.family: c.face; font.weight: Font.Medium; font.pixelSize: 17 } } }
    }
    Canvas {   // tally marks for hours up
        x: 26; y: parent.height - 70; width: parent.width - 52; height: 50; property int n: c.hours; onNChanged: requestPaint()
        onPaint: { var g = getContext("2d"); g.reset(); g.strokeStyle = "rgba(236,236,230,0.85)"; g.lineWidth = 2.4; g.lineCap = "round"
            var shown = Math.min(n, 40)
            for (var i = 0; i < shown; i++) { var grp = Math.floor(i / 5), j = i % 5, x = grp * 44 + j * 7
                if (j < 4) { g.beginPath(); g.moveTo(x, 8); g.lineTo(x + 1, 40); g.stroke() } else { g.beginPath(); g.moveTo(x - 30, 34); g.lineTo(x + 2, 12); g.stroke() } }
            g.fillStyle = "rgba(236,236,230,0.8)"; g.font = "italic 14px '" + c.face + "'"; g.fillText(n + (n === 1 ? " hour" : " hours"), Math.min(8, Math.ceil(shown / 5)) * 44 + 4, 30) } }
    Timer { interval: 50; running: c.motion; repeat: true; onTriggered: c.t += 0.02 }
}
