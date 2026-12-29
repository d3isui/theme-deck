import QtQuick
import "../code/parse.js" as P

// Looking out of a dark cabin through an open door: a bright desert of red buttes under a hard sky. The sun crosses the
// doorway with the hour of the day, dust drifts by while idle. The meters — processor, memory, graphics load and video
// memory used / total (disk and swap without a graphics card) — are notches cut into the log door frame, with the time
// burned into the lintel and the date, load and uptime chalked on the wall.
Item {
    id: p
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#f4e2c4"
    property color muted: "#aa8c6e"
    property color accent: "#ec9650"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Kameron"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: p.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var notches: [ { n: "CPU", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                     { n: "MEM", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                     gpu ? { n: "GPU", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "DSK", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                     gpu ? { n: "VRM", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "SWP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    readonly property real dayf: (now.getHours() + now.getMinutes() / 60) / 24
    onTChanged: view.requestPaint()

    Rectangle { anchors.fill: parent; color: "#1e140c" }
    Repeater { model: 11; Rectangle { y: index * 40; width: p.width; height: 2; color: "#140c06"; opacity: 0.8 } }
    Canvas {   // the view through the door
        id: view; x: 150; y: 70; width: 160; height: 300
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = p.t
            var sky = g.createLinearGradient(0, 0, 0, H * 0.7); sky.addColorStop(0, "#5c9cd0"); sky.addColorStop(1, "#f4dcb0"); g.fillStyle = sky; g.fillRect(0, 0, W, H)
            var sun = Math.max(0, Math.min(1, (p.dayf - 0.25) / 0.5)), sx = sun * W, sy = 40 + Math.pow(sun * 2 - 1, 2) * 120
            g.fillStyle = "rgba(255,240,200,0.95)"; g.beginPath(); g.arc(sx, sy, 14, 0, Math.PI * 2); g.fill()
            g.fillStyle = "#be542c"; g.beginPath(); g.moveTo(0, 200); g.lineTo(10, 200); g.lineTo(18, 120); g.lineTo(58, 120); g.lineTo(64, 200)
            g.lineTo(96, 200); g.lineTo(104, 150); g.lineTo(130, 150); g.lineTo(136, 200); g.lineTo(W, 200); g.lineTo(W, H); g.lineTo(0, H); g.closePath(); g.fill()
            g.fillStyle = "#9a3e1e"; g.fillRect(18, 120, 6, 80); g.fillRect(104, 150, 5, 50)
            g.fillStyle = "#e6c890"; g.fillRect(0, 200, W, H - 200)
            g.fillStyle = "#8c9c6e"; for (var s = 0; s < 9; s++) { g.beginPath(); g.arc((s * 41) % W, 230 + (s * 23) % 60, 5 + s % 3, 0, Math.PI * 2); g.fill() }
            g.fillStyle = "rgba(240,210,160,0.35)"; for (var dd = 0; dd < 20; dd++) g.fillRect(((dd * 53 + t * 30 * (1 + dd % 3)) % (W + 20)) - 10, 180 + (dd * 17) % 110, 3, 1.4)
        }
    }
    Rectangle { x: 132; y: 54; width: 196; height: 18; color: "#4a2e1a"; border.color: "#2a180c" }
    Rectangle { x: 132; y: 54; width: 18; height: 330; color: "#4a2e1a"; border.color: "#2a180c" }
    Rectangle { x: 310; y: 54; width: 18; height: 330; color: "#4a2e1a"; border.color: "#2a180c" }
    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 4; text: Qt.formatTime(p.now, "h:mm"); color: "#f4e2c4"; font.family: p.face; font.weight: Font.Bold; font.pixelSize: 44 }
    Column {   // chalk on the left wall
        x: 14; y: 90; spacing: 8
        Text { text: Qt.formatDate(p.now, "dddd"); color: "#e8dcc8"; font.family: p.face; font.weight: Font.Bold; font.pixelSize: 16 }
        Text { text: Qt.formatDate(p.now, "MMMM d"); color: "#e8dcc8"; font.family: p.face; font.weight: Font.Bold; font.pixelSize: 16 }
        Item { width: 1; height: 14 }
        Text { text: "LOAD"; color: "#aa8c6e"; font.family: p.face; font.weight: Font.Bold; font.pixelSize: 12 }
        Text { text: String(p.d.load || "0").split(" ")[0]; color: "#e8dcc8"; font.family: p.face; font.weight: Font.Bold; font.pixelSize: 22 }
        Text { text: "RIDING"; color: "#aa8c6e"; font.family: p.face; font.weight: Font.Bold; font.pixelSize: 12 }
        Text { text: P.uptime(p.d.uptime); color: "#e8dcc8"; font.family: p.face; font.weight: Font.Bold; font.pixelSize: 15 }
    }
    Column {   // notches on the right
        x: 342; y: 82; spacing: 14
        Repeater { model: p.notches
            Column { spacing: 3
                Text { text: modelData.n + "  " + modelData.s; color: "#e8dcc8"; font.family: p.face; font.weight: Font.Bold; font.pixelSize: modelData.s.length > 8 ? 10 : 13 }
                Row { spacing: 3
                    Repeater { id: nt; property real pf: modelData.f; model: 10; Rectangle { width: 7; height: 18; color: index < Math.round(nt.pf / 10) ? (nt.pf > 85 ? "#e0603c" : "#ec9650") : "#3a2616"; border.color: "#140c06" } } } } }
    }
    Rectangle { y: 384; width: parent.width; height: 56; color: "#2c1c10" }
    Repeater { model: 8; Rectangle { x: index * 60; y: 384; width: 2; height: 56; color: "#140c06" } }
    Timer { interval: 60; running: p.motion; repeat: true; onTriggered: p.t += 0.06 }
}
