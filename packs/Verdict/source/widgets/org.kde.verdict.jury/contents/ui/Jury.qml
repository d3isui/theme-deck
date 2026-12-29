import QtQuick
import "../code/parse.js" as P

// The jury room from above. A long wooden table with twelve chairs, a ballot slip in front of each: as many slips read
// GUILTY in red as the processor is busy (a share of twelve), the rest are blank. A wall clock above tells the time and a
// wall fan turns slowly while idle. Pencil notes on a pad tally the other readings — memory, graphics load, video memory
// used / total (disk and swap without a graphics card), load and uptime.
Item {
    id: j
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#1e201c"
    property color muted: "#686c62"
    property color accent: "#aa2822"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Fjalla One"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 1000; running: true; repeat: true; triggeredOnStart: true; onTriggered: j.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property int guilty: Math.round(12 * v(d.cpu) / 100)
    onTChanged: fan.requestPaint()
    onNowChanged: clock.requestPaint()
    onGuiltyChanged: room.requestPaint()

    Rectangle { anchors.fill: parent; color: "#aab69c" }
    Canvas {
        id: room; anchors.fill: parent
        onPaint: { var g = getContext("2d"); g.reset(); var W = width, H = height
            g.fillStyle = "#8a6a4a"; g.fillRect(0, H - 190, W, 190)   // floor
            var tx = 80, ty = 150, tw = W - 160, th = 110
            g.fillStyle = "rgba(0,0,0,0.2)"; g.fillRect(tx + 6, ty + 8, tw, th)
            g.fillStyle = "#6e4a2c"; g.fillRect(tx, ty, tw, th); g.strokeStyle = "#4a2e18"; g.lineWidth = 2; g.strokeRect(tx, ty, tw, th)
            for (var k = 0; k < 12; k++) { var side = k < 5 ? 0 : (k < 10 ? 1 : 2), x, y, rot
                if (side === 0) { x = tx + 30 + k * (tw - 60) / 4; y = ty - 26 } else if (side === 1) { x = tx + 30 + (k - 5) * (tw - 60) / 4; y = ty + th + 26 } else { x = k === 10 ? tx - 26 : tx + tw + 26; y = ty + th / 2 }
                g.fillStyle = "#3a2a1c"; g.fillRect(x - 13, y - 13, 26, 26); g.fillStyle = "#5a4430"; g.fillRect(x - 10, y - 10, 20, 20)
                var sx = side === 0 ? x : (side === 1 ? x : (k === 10 ? tx + 22 : tx + tw - 22)), sy = side === 0 ? ty + 18 : (side === 1 ? ty + th - 18 : ty + th / 2)
                var g2 = k < j.guilty
                g.fillStyle = "#f6f4ea"; g.fillRect(sx - 12, sy - 8, 24, 16)
                if (g2) { g.fillStyle = "#aa2822"; g.font = "bold 7px sans-serif"; g.textAlign = "center"; g.fillText("GUILTY", sx, sy + 3) }
                else { g.strokeStyle = "#b4b0a0"; g.lineWidth = 1; g.beginPath(); g.moveTo(sx - 8, sy); g.lineTo(sx + 8, sy); g.stroke() } } } }
    Canvas { id: clock; x: 24; y: 18; width: 90; height: 90
        onPaint: { var g = getContext("2d"); g.reset(); var c = 45
            g.fillStyle = "#f4f2e8"; g.beginPath(); g.arc(c, c, 40, 0, 2 * Math.PI); g.fill(); g.strokeStyle = "#2a2a28"; g.lineWidth = 4; g.stroke()
            for (var i = 0; i < 12; i++) { var a = i / 12 * 2 * Math.PI; g.lineWidth = 2; g.beginPath(); g.moveTo(c + 32 * Math.cos(a), c + 32 * Math.sin(a)); g.lineTo(c + 37 * Math.cos(a), c + 37 * Math.sin(a)); g.stroke() }
            var h = j.now.getHours() % 12, m = j.now.getMinutes(), s = j.now.getSeconds()
            function hand(ang, len, w, col) { g.strokeStyle = col; g.lineWidth = w; g.lineCap = "round"; g.beginPath(); g.moveTo(c, c); g.lineTo(c + len * Math.cos(ang), c + len * Math.sin(ang)); g.stroke() }
            hand((h + m / 60) / 12 * 2 * Math.PI - Math.PI / 2, 20, 4, "#1e1e1c"); hand(m / 60 * 2 * Math.PI - Math.PI / 2, 30, 3, "#1e1e1c"); hand(s / 60 * 2 * Math.PI - Math.PI / 2, 33, 1, "#aa2822") } }
    Canvas { id: fan; anchors.right: parent.right; anchors.rightMargin: 24; y: 18; width: 90; height: 90
        onPaint: { var g = getContext("2d"); g.reset(); var c = 45
            g.strokeStyle = "#4a4a46"; g.lineWidth = 1.2; g.beginPath(); g.arc(c, c, 40, 0, 2 * Math.PI); g.stroke()
            for (var r = 14; r < 40; r += 8) { g.beginPath(); g.arc(c, c, r, 0, 2 * Math.PI); g.stroke() }
            g.fillStyle = "rgba(70,70,64,0.7)"; for (var b = 0; b < 3; b++) { var a = j.t + b * 2 * Math.PI / 3; g.beginPath(); g.ellipse(c + 20 * Math.cos(a) - 14, c + 20 * Math.sin(a) - 8, 28, 16); g.fill() }
            g.fillStyle = "#2a2a28"; g.beginPath(); g.arc(c, c, 6, 0, 2 * Math.PI); g.fill() } }
    Column { x: 130; y: 22; spacing: 0
        Text { text: Qt.formatTime(j.now, "h:mm AP"); color: "#1e201c"; font.family: j.face; font.pixelSize: 44 }
        Text { text: Qt.formatDate(j.now, "dddd, MMMM d").toUpperCase(); color: "#4a4e44"; font.family: j.face; font.pixelSize: 14; font.letterSpacing: 1 }
        Text { text: j.guilty + " GUILTY · " + (12 - j.guilty) + " NOT · CPU " + P.pct(j.d.cpu) + "%"; color: "#aa2822"; font.family: j.face; font.pixelSize: 13 } }
    Rectangle {   // the notepad
        x: 20; y: parent.height - 108; width: parent.width - 40; height: 92; color: "#f6f2dc"; border.color: "#c8c0a0"; rotation: -1
        Repeater { model: 4; Rectangle { x: 0; y: 22 + index * 18; width: parent.width; height: 1; color: "#b4c8dc" } }
        Grid { x: 14; y: 6; columns: 3; columnSpacing: 26; rowSpacing: 1
            Repeater { model: [ "memory " + P.pct(j.d.mem) + "%", j.gpu ? "graphics " + P.pct(j.d.gpu) + "%" : "disk " + P.pct(j.d.disk) + "%", j.gpu ? "video " + P.vram(j.d) : "swap " + P.bytes(j.d.swapUsed, 1),
                                "load " + String(j.d.load || "0").split(" ")[0], "up " + P.uptime(j.d.uptime), "jurors 12" ]
                Text { text: modelData; color: "#3c3c3a"; font.family: j.face; font.pixelSize: 15 } } } }
    Timer { interval: 60; running: j.motion; repeat: true; onTriggered: j.t += 0.08 }
}
