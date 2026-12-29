import QtQuick
import "../code/parse.js" as P

// The infiltrator's radar in the top corner of the screen, blown up onto the desktop. A square cyan grid of corridors
// with a white dot for you and a patrolling guard per busy processor core, each sweeping a vision cone as it walks while
// idle. The phase reads off the processor: CLEAR, then CAUTION in yellow over half load, then a red ALERT with a flashing
// exclamation over 85%. A LIFE bar (memory headroom) and readouts for graphics load, video memory used / total (disk and
// swap without a graphics card) and the load sit beside it, with the time in mono.
Item {
    id: a
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#dce4ec"
    property color muted: "#8292a2"
    property color accent: "#5adce6"
    property color link; property color neutral; property color negative; property color positive
    property string face: "B612 Mono"
    property date now: new Date()
    property real walk: 0
    property bool flash: true
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: a.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var cores: (d.cores && d.cores.length) ? d.cores.slice(0, 6) : [v(d.cpu)]
    readonly property real cpu: v(d.cpu)
    readonly property string phase: cpu > 85 ? "ALERT" : (cpu > 50 ? "CAUTION" : "CLEAR")
    readonly property color phaseCol: cpu > 85 ? "#dc1e24" : (cpu > 50 ? "#f0c83c" : "#5adce6")
    onWalkChanged: grid.requestPaint()

    Rectangle { anchors.fill: parent; color: "#0e141c"; border.color: "#3c4c60"; border.width: 1; radius: 2 }
    Canvas {   // ink-wash snow at the edges
        anchors.fill: parent
        onPaint: { var g = getContext("2d"); g.reset()
                   for (var i = 0; i < 60; i++) { g.fillStyle = "rgba(230,236,240," + (0.15 + (i % 4) * 0.1) + ")"; g.fillRect((i * 151) % width, (i * 71) % height, 2, 2) } } }
    Text { x: 20; y: 12; text: Qt.formatTime(a.now, "HH:mm"); color: "#e6eef4"; font.family: a.face; font.pixelSize: 50 }
    Text { x: 22; y: 72; text: Qt.formatDate(a.now, "yyyy.MM.dd ddd").toUpperCase(); color: "#8292a2"; font.family: a.face; font.pixelSize: 13 }
    Rectangle {   // phase
        anchors.right: parent.right; anchors.rightMargin: 20; y: 20; width: 150; height: 56; color: "transparent"; border.color: a.phaseCol; border.width: 2
        Text { anchors.centerIn: parent; text: a.phase; color: a.phaseCol; font.family: a.face; font.bold: true; font.pixelSize: 22 }
        Text { visible: a.phase === "ALERT"; anchors.right: parent.left; anchors.rightMargin: 10; anchors.verticalCenter: parent.verticalCenter
               text: "!"; color: "#dc1e24"; font.family: a.face; font.bold: true; font.pixelSize: 44; opacity: a.flash ? 1 : 0.2 }
    }
    Canvas {
        id: grid; x: 20; y: 104; width: 240; height: 240
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height
            g.fillStyle = "rgba(20,60,80,0.55)"; g.fillRect(0, 0, W, H)
            g.fillStyle = "rgba(90,220,230,0.22)"   // walls
            var walls = [[20, 20, 80, 50], [140, 20, 80, 30], [20, 110, 40, 90], [100, 90, 60, 60], [190, 80, 30, 120], [80, 180, 90, 40]]
            for (var i = 0; i < walls.length; i++) g.fillRect(walls[i][0], walls[i][1], walls[i][2], walls[i][3])
            g.strokeStyle = "rgba(90,220,230,0.18)"; g.lineWidth = 1
            for (var x = 0; x <= W; x += 20) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, H); g.stroke() }
            for (var y = 0; y <= H; y += 20) { g.beginPath(); g.moveTo(0, y); g.lineTo(W, y); g.stroke() }
            var col = a.cpu > 85 ? "220,30,36" : (a.cpu > 50 ? "240,200,60" : "90,220,230")
            var routes = [[[70, 85], [170, 85]], [[85, 230], [85, 160]], [[180, 220], [230, 220]], [[10, 60], [10, 220]], [[120, 70], [230, 70]], [[60, 160], [180, 160]]]
            for (var k = 0; k < a.cores.length; k++) {
                if (a.v(a.cores[k]) < 15) continue
                var r = routes[k % routes.length], ph = (a.walk * (0.6 + k * 0.13) + k) % 2, f = ph < 1 ? ph : 2 - ph
                var gx = r[0][0] + (r[1][0] - r[0][0]) * f, gy = r[0][1] + (r[1][1] - r[0][1]) * f
                var dir = Math.atan2((r[1][1] - r[0][1]) * (ph < 1 ? 1 : -1), (r[1][0] - r[0][0]) * (ph < 1 ? 1 : -1))
                var cone = g.createRadialGradient(gx, gy, 0, gx, gy, 46); cone.addColorStop(0, "rgba(" + col + ",0.55)"); cone.addColorStop(1, "rgba(" + col + ",0)")
                g.fillStyle = cone; g.beginPath(); g.moveTo(gx, gy); g.arc(gx, gy, 46, dir - 0.45, dir + 0.45); g.closePath(); g.fill()
                g.fillStyle = "rgb(" + col + ")"; g.beginPath(); g.arc(gx, gy, 4.5, 0, 2 * Math.PI); g.fill() }
            g.fillStyle = "white"; g.beginPath(); g.arc(120, 200, 5, 0, 2 * Math.PI); g.fill()
            g.strokeStyle = "rgba(90,220,230,0.8)"; g.lineWidth = 2; g.strokeRect(1, 1, W - 2, H - 2)
        }
    }
    Column {
        x: 282; y: 104; spacing: 16
        Column { spacing: 4
            Text { text: "LIFE"; color: "#8292a2"; font.family: a.face; font.pixelSize: 12 }
            Rectangle { width: 156; height: 12; color: "#1c2632"; border.color: "#5adce6"
                Rectangle { x: 2; y: 2; height: 8; width: (parent.width - 4) * (100 - a.v(a.d.mem)) / 100; color: "#5adce6" } }
            Text { text: "MEM " + P.pct(a.d.mem) + "%   CPU " + P.pct(a.d.cpu) + "%"; color: "#dce4ec"; font.family: a.face; font.pixelSize: 12 } }
        Repeater { model: [ a.gpu ? ["GPU", P.pct(a.d.gpu) + "%"] : ["DISK", P.pct(a.d.disk) + "%"], a.gpu ? ["VRAM", P.vram(a.d)] : ["SWAP", P.bytes(a.d.swapUsed, 1)], ["LOAD", String(a.d.load || "0").split(" ")[0]] ]
            Column { Text { text: modelData[0]; color: "#8292a2"; font.family: a.face; font.pixelSize: 12 }
                     Text { text: modelData[1]; color: "#e6eef4"; font.family: a.face; font.pixelSize: modelData[1].length > 7 ? 16 : 24 } } }
    }
    Text { x: 20; y: parent.height - 34; text: a.cores.length + " PATROLS ON THE GRID  ·  UP " + P.uptime(a.d.uptime).toUpperCase(); color: "#8292a2"; font.family: a.face; font.pixelSize: 12 }
    Timer { interval: 60; running: a.motion; repeat: true; onTriggered: a.walk += 0.01 }
    Timer { interval: 300; running: a.motion && a.phase === "ALERT"; repeat: true; onTriggered: a.flash = !a.flash }
}
