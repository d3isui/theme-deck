import QtQuick
import "../code/parse.js" as P

// A long corridor of green linoleum running away to a far door, warm lamps hanging along it — one lamp for each meter,
// glowing as strongly as processor, memory, graphics load and video memory used / total (disk and swap without a graphics
// card). While idle a little wooden spool rolls slowly along the floor and small lights rise and drift like fireflies,
// more of them as the processor works. The time, date, load and uptime are written on a duty board by the door.
Item {
    id: c
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#222c22"
    property color muted: "#687666"
    property color accent: "#468254"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Rosarivo"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: c.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var lamps: [ { n: "processor", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                   { n: "memory", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                   gpu ? { n: "graphics", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                   gpu ? { n: "video mem.", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onTChanged: hall.requestPaint()

    Canvas {
        id: hall; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = c.t, vx = W / 2, vy = 150
            g.fillStyle = "#cfc6a4"; g.fillRect(0, 0, W, H)
            g.fillStyle = "#b8ae8a"; g.beginPath(); g.moveTo(0, 0); g.lineTo(vx - 40, vy - 40); g.lineTo(vx - 40, vy + 40); g.lineTo(0, H); g.closePath(); g.fill()
            g.beginPath(); g.moveTo(W, 0); g.lineTo(vx + 40, vy - 40); g.lineTo(vx + 40, vy + 40); g.lineTo(W, H); g.closePath(); g.fill()
            g.fillStyle = "#e4dcc0"; g.beginPath(); g.moveTo(0, 0); g.lineTo(W, 0); g.lineTo(vx + 40, vy - 40); g.lineTo(vx - 40, vy - 40); g.closePath(); g.fill()
            g.fillStyle = "#7eae8a"; g.beginPath(); g.moveTo(0, H); g.lineTo(W, H); g.lineTo(vx + 40, vy + 40); g.lineTo(vx - 40, vy + 40); g.closePath(); g.fill()
            g.strokeStyle = "rgba(60,90,66,0.35)"; g.lineWidth = 1
            for (var k = 1; k < 8; k++) { var yy = vy + 40 + (H - vy - 40) * Math.pow(k / 8, 1.8); var hw = 40 + (W / 2 - 40) * Math.pow(k / 8, 1.8); g.beginPath(); g.moveTo(vx - hw, yy); g.lineTo(vx + hw, yy); g.stroke() }
            g.fillStyle = "#5a4630"; g.fillRect(vx - 18, vy - 30, 36, 70)
            var sp = ((t * 0.05) % 1), sx = 60 + sp * 300, sy = H - 50 - sp * 120, ss = 9 - sp * 5   // the spool
            g.save(); g.translate(sx, sy); g.rotate(t * 1.5); g.fillStyle = "#96683c"; g.beginPath(); g.arc(0, 0, ss, 0, Math.PI * 2); g.fill()
            g.fillStyle = "#e8dcb8"; g.beginPath(); g.arc(0, 0, ss * 0.6, 0, Math.PI * 2); g.fill(); g.fillStyle = "#5a3e22"; g.fillRect(-1, -ss, 2, ss * 2); g.restore()
            var n = 6 + Math.round(c.v(c.d.cpu) / 8)
            for (var i = 0; i < n; i++) { var ph = (t * 0.08 + i * 0.137) % 1, fx = 80 + ((i * 97) % 300) + Math.sin(t + i) * 10, fy = H - 40 - ph * 330
                var al = Math.sin(ph * Math.PI) * (0.6 + 0.4 * Math.sin(t * 3 + i))
                g.fillStyle = "rgba(255,230,140," + (al * 0.25).toFixed(2) + ")"; g.beginPath(); g.arc(fx, fy, 6, 0, Math.PI * 2); g.fill()
                g.fillStyle = "rgba(255,240,180," + al.toFixed(2) + ")"; g.beginPath(); g.arc(fx, fy, 2, 0, Math.PI * 2); g.fill() }
        }
    }
    Row {
        x: 30; y: 0; spacing: 34
        Repeater { model: c.lamps
            Column { width: 76; spacing: 0
                Rectangle { anchors.horizontalCenter: parent.horizontalCenter; width: 2; height: 24; color: "#3a3a34" }
                Rectangle { anchors.horizontalCenter: parent.horizontalCenter; width: 40; height: 16; radius: 3; color: "#3a3a34" }
                Rectangle { anchors.horizontalCenter: parent.horizontalCenter; width: 22; height: 14; radius: 7; color: Qt.rgba(1, 0.9, 0.55, 0.25 + 0.75 * modelData.f / 100) }
                Item { width: 1; height: 6 }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.n; color: "#3a3a2c"; font.family: c.face; font.italic: true; font.pixelSize: 13 }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.s; color: "#222c22"; font.family: c.face; font.pixelSize: modelData.s.length > 7 ? 14 : 20 } } }
    }
    Rectangle {   // duty board
        x: parent.width - 168; y: 300; width: 152; height: 120; radius: 2; color: "#2c3a2e"; border.color: "#96683c"; border.width: 4
        Text { x: 12; y: 6; text: Qt.formatTime(c.now, "h:mm"); color: "#f0e8ce"; font.family: c.face; font.pixelSize: 44 }
        Text { x: 12; y: 58; text: Qt.formatDate(c.now, "dddd, MMMM d"); color: "#c8d2b4"; font.family: c.face; font.pixelSize: 13 }
        Text { x: 12; y: 80; text: "load " + String(c.d.load || "0").split(" ")[0]; color: "#c8d2b4"; font.family: c.face; font.pixelSize: 12 }
        Text { x: 12; y: 96; text: "on watch " + P.uptime(c.d.uptime); color: "#c8d2b4"; font.family: c.face; font.pixelSize: 12 }
    }
    Timer { interval: 70; running: c.motion; repeat: true; onTriggered: c.t += 0.07 }
}
