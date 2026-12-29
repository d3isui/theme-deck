import QtQuick
import "../code/parse.js" as P

// A night sky over a northern ridge. A compass bearing line runs across the top with the time beneath it in carved
// small capitals; four constellations hang in the sky, each star brightening as its reading climbs — processor, memory,
// graphics load and video memory used / total (disk and swap without a graphics card); and the three vital bars sit along
// the bottom: stamina green for the processor's headroom, health red for memory's, magic blue for the load's. The stars
// twinkle while idle.
Item {
    id: s
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#dedcd8"
    property color muted: "#8c8c88"
    property color accent: "#ced2d4"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Marcellus SC"
    property date now: new Date()
    property real tw: 0
    implicitWidth: 460
    implicitHeight: 420
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: s.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property real cores: (d.cores && d.cores.length) ? d.cores.length : 1
    readonly property real loadF: Math.min(100, 100 * parseFloat(String(d.load || "0").split(" ")[0]) / cores)
    readonly property var groups: [
        { n: "processor", f: v(d.cpu), s: P.pct(d.cpu) + "%", pts: [[40, 150], [70, 128], [96, 146], [84, 180], [56, 190]] },
        { n: "memory", f: v(d.mem), s: P.pct(d.mem) + "%", pts: [[150, 132], [178, 150], [204, 136], [226, 160], [196, 186]] },
        gpu ? { n: "graphics", f: v(d.gpu), s: P.pct(d.gpu) + "%", pts: [[262, 140], [290, 124], [316, 150], [300, 182], [272, 176]] }
            : { n: "disk", f: v(d.disk), s: P.pct(d.disk) + "%", pts: [[262, 140], [290, 124], [316, 150], [300, 182], [272, 176]] },
        gpu ? { n: "video memory", f: v(P.vramPct(d)), s: P.vram(d), pts: [[354, 154], [380, 130], [410, 144], [420, 176], [388, 188]] }
            : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1), pts: [[354, 154], [380, 130], [410, 144], [420, 176], [388, 188]] } ]
    onTwChanged: sky.requestPaint()
    onGroupsChanged: sky.requestPaint()

    Rectangle {
        anchors.fill: parent; radius: 4; border.color: "#5c6064"; border.width: 1
        gradient: Gradient { GradientStop { position: 0; color: "#0c1018" } GradientStop { position: 0.7; color: "#1a2230" } GradientStop { position: 1; color: "#2a3038" } }
    }
    Canvas {
        id: sky; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height
            for (var i = 0; i < 70; i++) {   // background stars
                var a = 0.25 + 0.35 * Math.abs(Math.sin(i * 12.9 + s.tw * (0.5 + (i % 5) * 0.2)))
                g.fillStyle = "rgba(220,226,236," + a + ")"; g.fillRect((i * 97) % W, (i * 53) % 230, 1.5, 1.5) }
            var aur = g.createLinearGradient(0, 60, 0, 220); aur.addColorStop(0, "rgba(80,200,150,0)"); aur.addColorStop(0.5, "rgba(80,200,150,0.08)"); aur.addColorStop(1, "rgba(80,200,150,0)")
            g.fillStyle = aur; g.beginPath(); g.moveTo(0, 120); for (var x = 0; x <= W; x += 20) g.lineTo(x, 110 + 30 * Math.sin(x / 60 + s.tw * 0.2)); g.lineTo(W, 220); g.lineTo(0, 220); g.closePath(); g.fill()
            for (var k = 0; k < s.groups.length; k++) {   // constellations
                var c = s.groups[k], p = c.pts, f = c.f / 100
                g.strokeStyle = "rgba(200,210,230," + (0.15 + 0.5 * f) + ")"; g.lineWidth = 1
                g.beginPath(); g.moveTo(p[0][0] * W / 460, p[0][1]); for (var j = 1; j < p.length; j++) g.lineTo(p[j][0] * W / 460, p[j][1]); g.stroke()
                for (var m = 0; m < p.length; m++) {
                    var lit = (m + 1) / p.length <= f + 0.1, tws = 0.8 + 0.2 * Math.sin(s.tw * 2 + m + k * 3)
                    var r = lit ? 3.2 * tws : 1.8
                    if (lit) { var gl = g.createRadialGradient(p[m][0] * W / 460, p[m][1], 0, p[m][0] * W / 460, p[m][1], 12)
                               gl.addColorStop(0, "rgba(180,210,255,0.5)"); gl.addColorStop(1, "rgba(180,210,255,0)"); g.fillStyle = gl
                               g.beginPath(); g.arc(p[m][0] * W / 460, p[m][1], 12, 0, 2 * Math.PI); g.fill() }
                    g.fillStyle = lit ? "#eef4ff" : "rgba(200,210,230,0.45)"; g.beginPath(); g.arc(p[m][0] * W / 460, p[m][1], r, 0, 2 * Math.PI); g.fill()
                }
            }
            g.fillStyle = "#141820"   // the ridge and pines
            g.beginPath(); g.moveTo(0, H); g.lineTo(0, 262)
            for (var q = 0; q <= W; q += 10) { var ry = 262 - 26 * Math.sin(q / 90) - 10 * Math.sin(q / 23); g.lineTo(q, ry); if (q % 30 === 0) { g.lineTo(q + 4, ry - 18); g.lineTo(q + 8, ry) } }
            g.lineTo(W, H); g.closePath(); g.fill()
        }
    }
    Canvas {   // compass bearing line
        x: 20; y: 12; width: parent.width - 40; height: 18
        onPaint: { var g = getContext("2d"); g.reset(); g.strokeStyle = "rgba(206,210,212,0.7)"; g.lineWidth = 1
                   g.beginPath(); g.moveTo(0, 9); g.lineTo(width, 9); g.stroke()
                   g.fillStyle = "#ced2d4"
                   for (var x = 0; x <= width; x += width / 8) { g.fillRect(x, 6, 1, 6) }
                   g.beginPath(); g.moveTo(width / 2 - 6, 9); g.lineTo(width / 2, 3); g.lineTo(width / 2 + 6, 9); g.lineTo(width / 2, 15); g.closePath(); g.fill()
                   g.beginPath(); g.moveTo(0, 9); g.lineTo(8, 4); g.lineTo(8, 14); g.closePath(); g.fill(); g.beginPath(); g.moveTo(width, 9); g.lineTo(width - 8, 4); g.lineTo(width - 8, 14); g.closePath(); g.fill() } }
    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 32; text: Qt.formatTime(s.now, "h:mm"); color: "#eeeeea"; font.family: s.face; font.pixelSize: 54 }
    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 92; text: Qt.formatDate(s.now, "dddd, d MMMM"); color: "#a8acb0"; font.family: s.face; font.pixelSize: 15 }
    Repeater { model: s.groups
        Column { x: [68, 188, 290, 388][index] * s.width / 460 - 50; y: 200; width: 100
            Text { width: parent.width; horizontalAlignment: Text.AlignHCenter; text: modelData.s; color: "#eef4ff"; font.family: s.face; font.pixelSize: modelData.s.length > 6 ? 12 : 16 }
            Text { width: parent.width; horizontalAlignment: Text.AlignHCenter; text: modelData.n; color: "#8c94a0"; font.family: s.face; font.pixelSize: 11 } } }
    Column {   // vital bars
        x: 24; y: parent.height - 108; width: parent.width - 48; spacing: 10
        Repeater {
            model: [ { n: "stamina", c: "#46964f", f: 100 - s.v(s.d.cpu) }, { n: "health", c: "#b02822", f: 100 - s.v(s.d.mem) }, { n: "magic", c: "#3c6ec8", f: 100 - s.loadF } ]
            Row { spacing: 10
                Text { width: 70; text: modelData.n; color: "#c8ccd0"; font.family: s.face; font.pixelSize: 13; anchors.verticalCenter: parent.verticalCenter }
                Item { width: 412 - 80; height: 14
                    Rectangle { anchors.fill: parent; color: "#0a0c10"; border.color: "#6a6e72"; border.width: 1; radius: 2 }
                    Rectangle { anchors.centerIn: parent; height: 8; radius: 1; width: (parent.width - 6) * modelData.f / 100; color: modelData.c
                                Behavior on width { enabled: s.motion; NumberAnimation { duration: 600 } } } } }
        }
    }
    Timer { interval: 90; running: s.motion; repeat: true; onTriggered: s.tw += 0.08 }
}
