import QtQuick
import "../code/parse.js" as P

// A Tuscan hillside town in the sun: golden hills, rows of cypresses, terracotta roofs. A bicycle freewheels down the lane
// while idle and the clouds drift. Along a balcony four window boxes bloom — processor, memory, graphics load and video
// memory used / total (disk and swap without a graphics card) — with more flowers open the higher the reading. The time and
// date hang on a ribbon banner across the square, with load and uptime chalked on a café board.
Item {
    id: p
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#382616"
    property color muted: "#8c7050"
    property color accent: "#c4643c"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Playball"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: p.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var boxes: [ { n: "processor", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%", c: "#dc5060" },
                                   { n: "memory", f: v(d.mem), s: P.bytes(d.memUsed, 1), c: "#f0c040" },
                                   gpu ? { n: "graphics", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%", c: "#a060c0" } : { n: "disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%", c: "#a060c0" },
                                   gpu ? { n: "video mem.", f: v(P.vramPct(d)), s: P.vram(d), c: "#f8f4ec" } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1), c: "#f8f4ec" } ]
    onTChanged: land.requestPaint()

    Canvas {
        id: land; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = p.t
            var sky = g.createLinearGradient(0, 0, 0, 200); sky.addColorStop(0, "#9cc8e0"); sky.addColorStop(1, "#f4e4c0"); g.fillStyle = sky; g.fillRect(0, 0, W, H)
            g.fillStyle = "rgba(255,255,255,0.85)"; for (var c = 0; c < 3; c++) { var cx = ((t * 4 + c * 170) % (W + 120)) - 60; g.beginPath(); g.ellipse(cx, 30 + c * 22, 70, 18); g.fill() }
            g.fillStyle = "#e0bc6c"; g.beginPath(); g.moveTo(0, 170); g.quadraticCurveTo(120, 110, 240, 160); g.quadraticCurveTo(360, 120, W, 150); g.lineTo(W, 240); g.lineTo(0, 240); g.closePath(); g.fill()
            g.fillStyle = "#c8a050"; g.beginPath(); g.moveTo(0, 210); g.quadraticCurveTo(160, 160, 300, 200); g.quadraticCurveTo(400, 180, W, 200); g.lineTo(W, 260); g.lineTo(0, 260); g.closePath(); g.fill()
            g.fillStyle = "#32502f"; for (var k = 0; k < 9; k++) { var x = 230 + k * 22, y = 160 - Math.sin(k * 0.6) * 6; g.beginPath(); g.moveTo(x, y - 34); g.quadraticCurveTo(x + 7, y - 14, x + 4, y); g.lineTo(x - 4, y); g.quadraticCurveTo(x - 7, y - 14, x, y - 34); g.fill() }
            g.fillStyle = "#f0e2c4"; g.fillRect(30, 150, 120, 60); g.fillRect(90, 120, 24, 90)
            g.fillStyle = "#c4643c"; g.beginPath(); g.moveTo(24, 152); g.lineTo(90, 132); g.lineTo(156, 152); g.closePath(); g.fill(); g.fillRect(86, 116, 32, 6)
            var bt = (t * 0.12) % 1, bx = 40 + bt * 380, by = 236 - bt * 10   // the bicycle
            g.strokeStyle = "#2a1c10"; g.lineWidth = 1.6
            g.beginPath(); g.arc(bx, by, 7, 0, Math.PI * 2); g.stroke(); g.beginPath(); g.arc(bx + 22, by, 7, 0, Math.PI * 2); g.stroke()
            g.beginPath(); g.moveTo(bx, by); g.lineTo(bx + 9, by - 10); g.lineTo(bx + 20, by - 10); g.lineTo(bx + 22, by); g.moveTo(bx + 9, by - 10); g.lineTo(bx + 11, by); g.lineTo(bx + 20, by - 10); g.moveTo(bx + 20, by - 10); g.lineTo(bx + 19, by - 15); g.stroke()
            g.fillStyle = "#e8d8b8"; g.fillRect(0, 250, W, H - 250)
        }
    }
    Item {   // ribbon banner
        x: 100; y: 64; width: 260; height: 70
        Rectangle { anchors.fill: parent; radius: 4; color: "#fbf4e2"; border.color: "#c4643c"; border.width: 2 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: -2; text: Qt.formatTime(p.now, "h:mm"); color: "#c4643c"; font.family: p.face; font.pixelSize: 50 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 48; text: Qt.formatDate(p.now, "dddd d MMMM"); color: "#5a3e22"; font.family: p.face; font.pixelSize: 15 }
    }
    Rectangle { x: 0; y: 262; width: parent.width; height: 6; color: "#8c5a34" }
    Row {
        x: 14; y: 280; spacing: 10
        Repeater { model: p.boxes
            Item { width: 101; height: 150
                Repeater { id: blooms; property real pf: modelData.f; property color pc: modelData.c; model: 5
                    Item { property bool open: index < Math.round(blooms.pf / 20) || index === 0; x: 8 + index * 18; y: open ? 0 : 14; width: 16; height: 40
                        Rectangle { x: 7; y: 12; width: 2; height: 30; color: "#3c6a34" }
                        Repeater { model: 5; Rectangle { visible: parent.open; x: 8 + 5 * Math.cos(index * 1.256) - 3.5; y: 10 + 5 * Math.sin(index * 1.256) - 3.5; width: 7; height: 7; radius: 3.5; color: blooms.pc } }
                        Rectangle { x: 5; y: 7; width: 6; height: 6; radius: 3; color: parent.open ? "#f0b030" : "#5c8a40" } } }
                Rectangle { y: 40; width: 101; height: 22; radius: 2; color: "#c4643c"; border.color: "#8c4428" }
                Text { anchors.horizontalCenter: parent.horizontalCenter; y: 66; text: modelData.n; color: "#5a3e22"; font.family: p.face; font.pixelSize: 16 }
                Text { anchors.horizontalCenter: parent.horizontalCenter; y: 88; text: modelData.s; color: "#382616"; font.family: p.face; font.pixelSize: modelData.s.length > 8 ? 14 : 22 } } }
    }
    Rectangle { x: 14; y: 400; width: parent.width - 28; height: 30; radius: 4; color: "#2a2a26"
        Text { anchors.centerIn: parent; text: "load " + String(p.d.load || "0").split(" ")[0] + "   ·   open since " + P.uptime(p.d.uptime) + " ago"; color: "#f4ecdc"; font.family: p.face; font.pixelSize: 16 } }
    Timer { interval: 70; running: p.motion; repeat: true; onTriggered: p.t += 0.07 }
}
