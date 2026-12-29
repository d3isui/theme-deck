import QtQuick
import "../code/parse.js" as P

// An overhead map of a desert town with two bomb sites, A and B, marked in red. A dot for each processor core moves through
// the lanes — orange for busy cores pushing toward a site, blue for idle cores holding back — and the dots keep moving while
// idle. Around the map sits the plain corner HUD: the round timer (the time of day), money (memory in use), health and
// armour (memory and processor headroom), and an ammo count for graphics load and video memory used / total (disk and
// swap without a graphics card).
Item {
    id: r
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#281e14"
    property color muted: "#78644c"
    property color accent: "#aa5014"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Stardos Stencil"
    property date now: new Date()
    property real t: 0
    implicitWidth: 480
    implicitHeight: 420
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: r.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var cores: (d.cores && d.cores.length) ? d.cores.slice(0, 10) : [v(d.cpu)]
    onTChanged: map.requestPaint()

    Rectangle { anchors.fill: parent; color: "#1c1812"; border.color: "#000"; border.width: 2 }
    Canvas {
        id: map; x: 16; y: 16; width: 300; height: 300
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height
            g.fillStyle = "#c8a868"; g.fillRect(0, 0, W, H)
            g.fillStyle = "#8c6c40"   // walls / buildings
            var bl = [[0, 0, 70, 120], [110, 0, 80, 60], [230, 0, 70, 90], [0, 170, 60, 130], [100, 110, 90, 70], [230, 140, 70, 60], [100, 230, 80, 70], [220, 250, 80, 50]]
            for (var i = 0; i < bl.length; i++) g.fillRect(bl[i][0], bl[i][1], bl[i][2], bl[i][3])
            g.fillStyle = "#a8844e"; for (var c = 0; c < 8; c++) g.fillRect((c * 71) % 260 + 20, (c * 113) % 260 + 20, 12, 12)
            g.strokeStyle = "#dc3c28"; g.lineWidth = 3; g.font = "bold 26px '" + r.face + "'"
            g.strokeRect(232, 96, 60, 40); g.fillStyle = "#dc3c28"; g.fillText("A", 252, 126)
            g.strokeRect(14, 120, 60, 40); g.fillText("B", 34, 150)
            var lanes = [[[150, 290], [150, 200], [210, 120], [262, 116]], [[150, 290], [90, 210], [44, 140]], [[150, 290], [200, 220], [262, 116]], [[150, 290], [70, 200], [44, 140]]]
            for (var k = 0; k < r.cores.length; k++) {
                var busy = r.v(r.cores[k]) > 25, ln = lanes[k % lanes.length], f = busy ? ((r.t * (0.15 + 0.3 * r.v(r.cores[k]) / 100) + k * 0.23) % 1) : 0.1 + 0.05 * Math.sin(r.t + k)
                var segs = ln.length - 1, sf = f * segs, si = Math.min(segs - 1, Math.floor(sf)), u = sf - si
                var px = ln[si][0] + (ln[si + 1][0] - ln[si][0]) * u + (k % 3 - 1) * 6, py = ln[si][1] + (ln[si + 1][1] - ln[si][1]) * u
                g.fillStyle = busy ? "#f0962c" : "#5a8cd2"; g.strokeStyle = "#1c1812"; g.lineWidth = 2; g.beginPath(); g.arc(px, py, 6, 0, 2 * Math.PI); g.fill(); g.stroke() }
            g.strokeStyle = "#000"; g.lineWidth = 3; g.strokeRect(1.5, 1.5, W - 3, H - 3)
        }
    }
    Column {
        x: 334; y: 16; spacing: 12
        Column { Text { text: "ROUND"; color: "#a08c6c"; font.family: r.face; font.weight: Font.Bold; font.pixelSize: 12 }
                 Text { text: Qt.formatTime(r.now, "h:mm"); color: "#f0c85a"; font.family: r.face; font.weight: Font.Bold; font.pixelSize: 44 }
                 Text { text: Qt.formatDate(r.now, "ddd d MMM").toUpperCase(); color: "#a08c6c"; font.family: r.face; font.weight: Font.Bold; font.pixelSize: 12 } }
        Column { Text { text: "$ " + P.bytes(r.d.memUsed); color: "#78c850"; font.family: r.face; font.weight: Font.Bold; font.pixelSize: 24 }
                 Text { text: "MEMORY " + P.pct(r.d.mem) + "%"; color: "#a08c6c"; font.family: r.face; font.weight: Font.Bold; font.pixelSize: 11 } }
        Column { Text { text: "CPU " + P.pct(r.d.cpu) + "%"; color: "#f0c85a"; font.family: r.face; font.weight: Font.Bold; font.pixelSize: 20 }
                 Text { text: r.cores.length + " ON THE MAP · " + r.cores.filter(function (c) { return r.v(c) > 25 }).length + " PUSHING"; color: "#a08c6c"; font.family: r.face; font.weight: Font.Bold; font.pixelSize: 11 } }
        Column { Text { text: "LOAD " + String(r.d.load || "0").split(" ")[0]; color: "#f0c85a"; font.family: r.face; font.weight: Font.Bold; font.pixelSize: 20 } }
    }
    Row {   // corner HUD
        x: 20; y: parent.height - 86; spacing: 26
        Row { spacing: 6; Text { text: "✚"; color: "#f0c85a"; font.pixelSize: 26; anchors.verticalCenter: parent.verticalCenter }
              Text { text: Math.round(100 - r.v(r.d.mem)); color: "#f0c85a"; font.family: r.face; font.weight: Font.Bold; font.pixelSize: 40 } }
        Row { spacing: 6
              Canvas { width: 24; height: 28; anchors.verticalCenter: parent.verticalCenter; onPaint: { var g = getContext("2d"); g.reset(); g.fillStyle = "#f0c85a"; g.beginPath(); g.moveTo(12, 1); g.lineTo(23, 5); g.lineTo(21, 18); g.lineTo(12, 27); g.lineTo(3, 18); g.lineTo(1, 5); g.closePath(); g.fill() } }
              Text { text: Math.round(100 - r.v(r.d.cpu)); color: "#f0c85a"; font.family: r.face; font.weight: Font.Bold; font.pixelSize: 40 } }
        Column { Text { text: (r.gpu ? P.pct(r.d.gpu) : P.pct(r.d.disk)) + " | " + (r.gpu ? P.vram(r.d) : P.bytes(r.d.swapUsed, 1)); color: "#f0c85a"; font.family: r.face; font.weight: Font.Bold; font.pixelSize: 24 }
                 Text { text: r.gpu ? "GRAPHICS | VIDEO MEM" : "DISK | SWAP"; color: "#a08c6c"; font.family: r.face; font.weight: Font.Bold; font.pixelSize: 11 } }
    }
    Timer { interval: 60; running: r.motion; repeat: true; onTriggered: r.t += 0.02 }
}
