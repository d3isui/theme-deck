import QtQuick
import "../code/parse.js" as P

// An open page of a rider's journal. The date is written as a heading, the time below it in old type; a pencil sketch of
// mountains and pines fills the top of the page, drawing itself stroke by stroke while idle; three cores sit at the foot
// — round rings that fill with processor, memory and graphics load (disk without a graphics card), each with a diamond
// core inside that dims as it drains — and a handwritten tally for video memory used / total (or swap), load and uptime.
Item {
    id: j
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#221e1c"
    property color muted: "#766e62"
    property color accent: "#a81a16"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Linden Hill"
    property date now: new Date()
    property real draw: 1
    readonly property color ink: "#221e1c"
    readonly property color pencil: "#6e6860"
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: j.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    onDrawChanged: sketch.requestPaint()

    Rectangle { x: 4; y: 4; width: parent.width - 4; height: parent.height - 4; radius: 3; color: "#3a2618" }   // cover edge
    Rectangle {
        id: page; x: 0; y: 0; width: parent.width - 6; height: parent.height - 6; radius: 2
        gradient: Gradient { orientation: Gradient.Horizontal; GradientStop { position: 0; color: "#ddd2b8" } GradientStop { position: 0.06; color: "#efe7d2" } GradientStop { position: 1; color: "#f4ecd8" } }
        Repeater { model: 16; Rectangle { x: 0; y: 150 + index * 18; width: page.width; height: 1; color: "#c8bca0"; opacity: 0.35 } }   // laid lines
        Rectangle { x: 18; y: 0; width: 1; height: page.height; color: "#c86450"; opacity: 0.35 }
        Text { x: 32; y: 10; text: Qt.formatDate(j.now, "MMMM d"); color: j.ink; font.family: j.face; font.pixelSize: 34; font.italic: true }
        Text { x: 34; y: 52; text: Qt.formatDate(j.now, "dddd") + ", " + Qt.formatTime(j.now, "h:mm ap"); color: "#5a5248"; font.family: j.face; font.pixelSize: 16 }
        Rectangle { anchors.right: parent.right; anchors.rightMargin: 22; y: 18; width: 86; height: 26; color: "#a81a16"
                    Text { anchors.centerIn: parent; text: Qt.formatTime(j.now, "h:mm"); color: "#f4ecd8"; font.family: j.face; font.pixelSize: 18 } }
        Canvas {
            id: sketch; x: 30; y: 80; width: page.width - 60; height: 150
            onPaint: {
                var g = getContext("2d"); g.reset(); var W = width, H = height, t = j.draw
                g.strokeStyle = j.pencil; g.lineWidth = 1.2; g.lineCap = "round"
                var ridge = [[0, 110], [40, 70], [70, 90], [110, 30], [150, 80], [180, 60], [220, 100], [260, 40], [300, 76], [W, 96]]
                var n = Math.max(1, Math.floor(ridge.length * Math.min(1, t * 1.6)))
                g.beginPath(); g.moveTo(ridge[0][0], ridge[0][1]); for (var i = 1; i < n; i++) g.lineTo(ridge[i][0], ridge[i][1] + Math.sin(i) * 2); g.stroke()
                if (t > 0.4) { g.globalAlpha = 0.6; for (var k = 0; k < Math.min(30, (t - 0.4) * 80); k++) { var x = 112 + k * 5; g.beginPath(); g.moveTo(x, 32 + k * 1.6); g.lineTo(x - 6, 50 + k * 1.6); g.stroke() } g.globalAlpha = 1 }
                if (t > 0.6) { var m = Math.min(9, Math.floor((t - 0.6) * 28))
                    for (var p = 0; p < m; p++) { var px = 20 + p * 42, py = 140 - (p % 3) * 6, h = 30 + (p % 4) * 8
                        g.beginPath(); g.moveTo(px, py); g.lineTo(px, py - h); g.stroke()
                        for (var b = 0; b < 4; b++) { var by = py - h + 6 + b * h / 5, bw = 4 + b * 3; g.beginPath(); g.moveTo(px - bw, by + 4); g.lineTo(px, by); g.lineTo(px + bw, by + 4); g.stroke() } } }
                if (t > 0.9) { g.beginPath(); g.arc(W - 50, 26, 12, 0, 2 * Math.PI); g.stroke() }
                g.beginPath(); g.moveTo(0, 146); g.lineTo(W, 146); g.stroke()
            }
        }
        Row {   // cores
            x: 34; y: 260; spacing: 26
            Repeater {
                model: [ { n: "processor", f: j.v(j.d.cpu), c: "#a81a16" }, { n: "memory", f: j.v(j.d.mem), c: "#3a4a6a" },
                         j.gpu ? { n: "graphics", f: j.v(j.d.gpu), c: "#6a5a20" } : { n: "disk", f: j.v(j.d.disk), c: "#6a5a20" } ]
                Column { spacing: 4; width: 96
                    Canvas { width: 96; height: 96; property real f: modelData.f; onFChanged: requestPaint()
                        onPaint: { var g = getContext("2d"); g.reset(); var c = 48
                                   g.lineWidth = 6; g.strokeStyle = "rgba(60,50,40,0.18)"; g.beginPath(); g.arc(c, c, 38, 0, 2 * Math.PI); g.stroke()
                                   g.strokeStyle = modelData.c; g.beginPath(); g.arc(c, c, 38, -Math.PI / 2, -Math.PI / 2 + 2 * Math.PI * Math.max(0.01, f / 100)); g.stroke()
                                   g.lineWidth = 1; g.strokeStyle = j.ink; g.beginPath(); g.arc(c, c, 32, 0, 2 * Math.PI); g.stroke()
                                   g.fillStyle = modelData.c; g.globalAlpha = 0.25 + 0.75 * (1 - f / 100)
                                   g.beginPath(); g.moveTo(c, c - 18); g.lineTo(c + 14, c); g.lineTo(c, c + 18); g.lineTo(c - 14, c); g.closePath(); g.fill()
                                   g.globalAlpha = 1; g.strokeStyle = j.ink; g.stroke() } }
                    Text { anchors.horizontalCenter: parent.horizontalCenter; text: P.pct(modelData.f) + "% " + modelData.n; color: j.ink; font.family: j.face; font.pixelSize: 14; font.italic: true } }
            }
        }
        Text { x: 34; y: page.height - 40; width: page.width - 60; elide: Text.ElideRight; color: "#3a342c"; font.family: j.face; font.pixelSize: 15; font.italic: true
               text: (j.gpu ? "vid. mem " + P.vram(j.d) : "swap " + P.bytes(j.d.swapUsed, 1)) + "  ·  load " + String(j.d.load || "0").split(" ")[0] + "  ·  " + P.uptime(j.d.uptime) + " on the trail" }
    }
    Timer { interval: 120; running: j.motion; repeat: true; onTriggered: j.draw = j.draw >= 1.5 ? 0 : j.draw + 0.01 }
}
