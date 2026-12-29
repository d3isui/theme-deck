import QtQuick
import "../code/parse.js" as P

// An explorer's map spread on a table. Snow peaks, a river and a lost city are inked on aged paper; a dashed route marches
// from camp toward a red X, getting as far as the processor is busy, and its dashes crawl forward while idle; a compass
// rose turns slowly in the corner. A torn journal note pinned on top holds the time, and margin notes in ink give memory,
// graphics load, video memory used / total (disk and swap without a graphics card) and the load.
Item {
    id: m
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#2c2016"
    property color muted: "#78644e"
    property color accent: "#aa5a1e"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Alegreya SC"
    property date now: new Date()
    property real dash: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: m.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property real cpu: v(d.cpu)
    onDashChanged: map.requestPaint()
    onCpuChanged: map.requestPaint()

    Rectangle { anchors.fill: parent; radius: 3; color: "#5a3a22" }
    Canvas {
        id: map; anchors.fill: parent; anchors.margins: 8
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height
            var pg = g.createRadialGradient(W / 2, H / 2, 40, W / 2, H / 2, W * 0.75); pg.addColorStop(0, "#efe0bc"); pg.addColorStop(1, "#c8a874")
            g.fillStyle = pg; g.fillRect(0, 0, W, H)
            g.strokeStyle = "rgba(90,60,30,0.25)"; g.lineWidth = 1   // grid
            for (var x = 0; x < W; x += 48) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, H); g.stroke() }
            for (var y = 0; y < H; y += 48) { g.beginPath(); g.moveTo(0, y); g.lineTo(W, y); g.stroke() }
            g.strokeStyle = "#4a3420"; g.lineWidth = 1.4; g.fillStyle = "rgba(255,255,255,0.7)"   // peaks
            var pk = [[250, 150, 46], [300, 130, 54], [350, 160, 40], [390, 140, 34], [210, 170, 30]]
            for (var i = 0; i < pk.length; i++) { var px = pk[i][0], py = pk[i][1], s = pk[i][2]
                g.beginPath(); g.moveTo(px - s, py + s * 0.8); g.lineTo(px, py - s * 0.4); g.lineTo(px + s, py + s * 0.8); g.stroke()
                g.beginPath(); g.moveTo(px - s * 0.3, py - s * 0.0); g.lineTo(px, py - s * 0.4); g.lineTo(px + s * 0.3, py); g.lineTo(px + 4, py - 6); g.closePath(); g.fill(); g.stroke() }
            g.strokeStyle = "rgba(40,90,150,0.7)"; g.lineWidth = 2.4   // river
            g.beginPath(); g.moveTo(0, 330); g.bezierCurveTo(90, 300, 140, 360, 220, 320); g.bezierCurveTo(290, 290, 330, 330, W, 300); g.stroke()
            g.strokeStyle = "#4a3420"; g.lineWidth = 1   // the lost city
            for (var c = 0; c < 4; c++) { g.strokeRect(330 + c * 12, 70 - c * 4, 10, 14 + c * 4) }
            var route = [[40, 380], [110, 362], [180, 372], [240, 344], [280, 292], [300, 240], [322, 186], [340, 136], [354, 92]]
            var tot = 0, seg = []
            for (var r = 1; r < route.length; r++) { var dl = Math.hypot(route[r][0] - route[r - 1][0], route[r][1] - route[r - 1][1]); seg.push(dl); tot += dl }
            var lim = tot * (0.08 + 0.92 * m.cpu / 100)
            g.setLineDash([7, 6]); g.lineDashOffset = -m.dash; g.strokeStyle = "#a81e1a"; g.lineWidth = 2.6
            g.beginPath(); g.moveTo(route[0][0], route[0][1]); var acc = 0
            for (var q = 1; q < route.length; q++) { if (acc + seg[q - 1] > lim) { var f = (lim - acc) / seg[q - 1]
                    g.lineTo(route[q - 1][0] + (route[q][0] - route[q - 1][0]) * f, route[q - 1][1] + (route[q][1] - route[q - 1][1]) * f); break }
                g.lineTo(route[q][0], route[q][1]); acc += seg[q - 1] }
            g.stroke(); g.setLineDash([])
            g.lineWidth = 4; g.beginPath(); g.moveTo(346, 84); g.lineTo(362, 100); g.moveTo(362, 84); g.lineTo(346, 100); g.stroke()
            g.fillStyle = "#4a3420"; g.beginPath(); g.moveTo(32, 388); g.lineTo(40, 372); g.lineTo(48, 388); g.closePath(); g.fill()   // camp
            g.save(); g.translate(W - 50, H - 50); g.rotate(m.dash / 300)   // compass rose
            g.fillStyle = "#4a3420"; for (var k = 0; k < 4; k++) { g.rotate(Math.PI / 2); g.beginPath(); g.moveTo(0, -30); g.lineTo(6, 0); g.lineTo(-6, 0); g.closePath(); g.fill() }
            g.fillStyle = "#a81e1a"; g.beginPath(); g.moveTo(0, -30); g.lineTo(4, -6); g.lineTo(-4, -6); g.closePath(); g.fill()
            g.strokeStyle = "#4a3420"; g.lineWidth = 1; g.beginPath(); g.arc(0, 0, 20, 0, 2 * Math.PI); g.stroke(); g.restore()
        }
    }
    Rectangle {   // the pinned note
        x: 22; y: 20; width: 186; height: 112; rotation: -3; antialiasing: true; color: "#f6ecd2"; border.color: "#b89a68"
        Text { x: 14; y: 2; text: Qt.formatTime(m.now, "h:mm"); color: "#2c2016"; font.family: m.face; font.weight: Font.Bold; font.pixelSize: 54 }
        Text { x: 16; y: 72; text: Qt.formatDate(m.now, "dddd d MMMM"); color: "#78644e"; font.family: m.face; font.pixelSize: 14 }
        Rectangle { x: parent.width / 2 - 5; y: -4; width: 10; height: 10; radius: 5; color: "#b02822"; border.color: "#5a1410" }
    }
    Column {   // margin notes
        x: 30; y: 150; spacing: 4
        Text { text: "route  " + P.pct(m.d.cpu) + "% of the way"; color: "#a81e1a"; font.family: m.face; font.weight: Font.Bold; font.pixelSize: 14 }
        Repeater { model: [ ["memory", P.pct(m.d.mem) + "%"], m.gpu ? ["graphics", P.pct(m.d.gpu) + "%"] : ["disk", P.pct(m.d.disk) + "%"],
                            m.gpu ? ["video mem", P.vram(m.d)] : ["swap", P.bytes(m.d.swapUsed, 1)], ["load", String(m.d.load || "0").split(" ")[0]] ]
            Row { spacing: 8
                Text { width: 82; text: modelData[0]; color: "#78644e"; font.family: m.face; font.pixelSize: 13 }
                Text { text: modelData[1]; color: "#2c2016"; font.family: m.face; font.weight: Font.Bold; font.pixelSize: 15 } } }
    }
    Timer { interval: 60; running: m.motion; repeat: true; onTriggered: m.dash = (m.dash + 0.6) % 3000 }
}
