import QtQuick
import "../code/parse.js" as P

// The attract screen between rounds. Two yellow lifebars face off across the top — processor on the left, memory on the
// right, each with a red drain that catches up a beat later — around a round-timer clock. Below, a little world map in
// flat arcade colours where a plane flies a dashed route between two cities while idle, a scoreboard for graphics load and
// video memory used / total (disk and swap without a graphics card), and a blinking INSERT COIN.
Item {
    id: c
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#f0ece4"
    property color muted: "#9690a0"
    property color accent: "#fad628"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Black Han Sans"
    property date now: new Date()
    property real fly: 0
    property bool blink: true
    implicitWidth: 480
    implicitHeight: 400
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: c.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    onFlyChanged: map.requestPaint()

    component Life: Item {
        id: lb
        property real f: 0          // fullness, 0..100: the lifebar shows what is left
        property bool mirror: false
        property real drain: f
        Behavior on drain { enabled: c.motion; SequentialAnimation { PauseAnimation { duration: 500 } NumberAnimation { duration: 700 } } }
        width: 178; height: 22
        Rectangle { anchors.fill: parent; color: "#101010"; border.color: "#f4f0e0"; border.width: 2 }
        Rectangle { y: 3; height: 16; color: "#dc281e"
                    width: (parent.width - 6) * lb.drain / 100; x: lb.mirror ? 3 : parent.width - 3 - width }
        Rectangle { y: 3; height: 16; width: (parent.width - 6) * lb.f / 100; x: lb.mirror ? 3 : parent.width - 3 - width
                    gradient: Gradient { GradientStop { position: 0; color: "#fff27a" } GradientStop { position: 0.5; color: "#fad628" } GradientStop { position: 1; color: "#d8a400" } } }
    }

    Rectangle { anchors.fill: parent; color: "#14121a"; border.color: "#000"; border.width: 2 }
    // lifebars show headroom, so a busy processor drains its bar
    Life { x: 14; y: 16; f: 100 - c.v(c.d.cpu) }
    Life { x: parent.width - 14 - width; y: 16; f: 100 - c.v(c.d.mem); mirror: true }
    Text { x: 16; y: 42; text: "CPU " + P.pct(c.d.cpu) + "%"; color: "white"; font.family: c.face; font.pixelSize: 15 }
    Text { x: parent.width - 16 - width; y: 42; text: "MEM " + P.pct(c.d.mem) + "%"; color: "white"; font.family: c.face; font.pixelSize: 15 }
    Rectangle {   // the round timer
        anchors.horizontalCenter: parent.horizontalCenter; y: 8; width: 92; height: 58; color: "#000"; border.color: "#f48020"; border.width: 2
        Text { anchors.centerIn: parent; text: Qt.formatTime(c.now, "hh:mm"); color: "#fad628"; font.family: c.face; font.pixelSize: 30; style: Text.Outline; styleColor: "#b04010" }
    }
    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 70; text: Qt.formatDate(c.now, "ddd d MMM").toUpperCase(); color: "#9690a0"; font.family: c.face; font.pixelSize: 12 }

    Canvas {   // the world map
        id: map; x: 14; y: 96; width: parent.width - 28; height: 180
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height
            g.fillStyle = "#2850b8"; g.fillRect(0, 0, W, H)
            g.fillStyle = "#e8b048"
            var land = [ [[30,40],[110,30],[150,60],[120,90],[90,110],[60,90],[34,70]],
                         [[90,118],[120,112],[130,150],[110,172],[96,150]],
                         [[200,34],[250,26],[260,60],[236,80],[212,70]],
                         [[214,86],[250,84],[262,130],[236,160],[220,128]],
                         [[270,30],[370,26],[420,50],[400,90],[350,100],[300,80],[276,60]],
                         [[370,130],[410,124],[420,150],[384,158]] ]
            for (var i = 0; i < land.length; i++) { g.beginPath(); g.moveTo(land[i][0][0] * W / 452, land[i][0][1]); for (var k = 1; k < land[i].length; k++) g.lineTo(land[i][k][0] * W / 452, land[i][k][1]); g.closePath(); g.fill() }
            g.strokeStyle = "rgba(255,255,255,0.15)"; g.lineWidth = 1
            for (var x = 0; x < W; x += 30) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, H); g.stroke() }
            var ax = 80 * W / 452, ay = 66, bx = 350 * W / 452, by = 64, mx = (ax + bx) / 2, my = 8
            g.setLineDash([5, 5]); g.strokeStyle = "white"; g.lineWidth = 2
            g.beginPath(); g.moveTo(ax, ay); g.quadraticCurveTo(mx, my, bx, by); g.stroke(); g.setLineDash([])
            g.fillStyle = "#dc281e"; g.beginPath(); g.arc(ax, ay, 5, 0, 2 * Math.PI); g.fill(); g.beginPath(); g.arc(bx, by, 5, 0, 2 * Math.PI); g.fill()
            var t = c.fly, px = (1 - t) * (1 - t) * ax + 2 * (1 - t) * t * mx + t * t * bx, py = (1 - t) * (1 - t) * ay + 2 * (1 - t) * t * my + t * t * by
            var dx = 2 * (1 - t) * (mx - ax) + 2 * t * (bx - mx), dy = 2 * (1 - t) * (my - ay) + 2 * t * (by - my), ang = Math.atan2(dy, dx)
            g.save(); g.translate(px, py); g.rotate(ang); g.fillStyle = "white"
            g.beginPath(); g.moveTo(10, 0); g.lineTo(-8, -3); g.lineTo(-8, 3); g.closePath(); g.fill()
            g.fillRect(-2, -9, 4, 18); g.fillRect(-9, -4, 3, 8); g.restore()
            g.strokeStyle = "#000"; g.lineWidth = 3; g.strokeRect(1.5, 1.5, W - 3, H - 3)
        }
    }
    Row {   // the scoreboard
        x: 14; y: 290; spacing: 12
        Repeater {
            model: [
                c.gpu ? { n: "GPU", s: P.pct(c.d.gpu) + "%" } : { n: "DISK", s: P.pct(c.d.disk) + "%" },
                c.gpu ? { n: "VRAM", s: P.vram(c.d) } : { n: "SWAP", s: P.bytes(c.d.swapUsed, 1) },
                { n: "LOAD", s: String(c.d.load || "0").split(" ")[0] } ]
            Column { width: (480 - 28 - 24) / 3
                Text { text: modelData.n; color: "#f48020"; font.family: c.face; font.pixelSize: 13 }
                Text { text: modelData.s; color: "white"; font.family: c.face; font.pixelSize: modelData.s.length > 7 ? 18 : 28 } }
        }
    }
    Text { anchors.horizontalCenter: parent.horizontalCenter; y: parent.height - 36; text: "INSERT COIN"; color: "#fad628"; font.family: c.face; font.pixelSize: 20
           opacity: c.blink ? 1 : 0.08 }
    Timer { interval: 600; running: c.motion; repeat: true; onTriggered: c.blink = !c.blink }
    Timer { interval: 50; running: c.motion; repeat: true; onTriggered: c.fly = (c.fly + 0.004) % 1 }
}
