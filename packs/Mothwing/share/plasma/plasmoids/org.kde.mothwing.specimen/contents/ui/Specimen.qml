import QtQuick
import "../code/parse.js" as P

// A specimen drawer: one large moth pinned to a cream card under glass, its four wing panels shaded by processor, memory,
// graphics load and video memory used / total (disk and swap without a graphics card), its wings trembling very slightly
// while idle. A typed specimen label carries the time and date; small labels under each wing give the readings; load and
// uptime are written on the drawer's brass card holder.
Item {
    id: s
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#1e242c"
    property color muted: "#6a7480"
    property color accent: "#96643c"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Bellefair"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: s.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var wings: [ { n: "processor", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                   { n: "memory", f: v(d.mem), s: P.bytes(d.memUsed, 1) + " / " + P.bytes(d.memTotal, 0) },
                                   gpu ? { n: "graphics", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                   gpu ? { n: "video memory", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onWingsChanged: bug.requestPaint()
    onTChanged: bug.requestPaint()

    Rectangle { anchors.fill: parent; color: "#4a3a2c"; radius: 4 }
    Rectangle { x: 12; y: 12; width: parent.width - 24; height: parent.height - 64; color: "#efe9dc"; border.color: "#2e2418"; border.width: 2 }
    Canvas {
        id: bug; x: 12; y: 12; width: parent.width - 24; height: 300
        onPaint: {
            var g = getContext("2d"); g.reset(); var cx = width / 2, cy = 150, fl = s.motion ? Math.sin(s.t * 2.3) * 0.02 : 0
            function wing(side, upper, f) {
                g.save(); g.translate(cx, cy); g.scale(side * (1 + fl), 1)
                g.beginPath()
                if (upper) { g.moveTo(0, -18); g.bezierCurveTo(60, -90, 170, -70, 176, -24); g.bezierCurveTo(130, 4, 60, 6, 0, 0) }
                else { g.moveTo(0, 0); g.bezierCurveTo(70, 6, 130, 30, 110, 84); g.bezierCurveTo(70, 100, 20, 50, 0, 18) }
                g.closePath()
                var lo = upper ? [214, 186, 140] : [190, 160, 120], hi = [120, 70, 44]
                var k = f / 100, c = [Math.round(lo[0] + (hi[0] - lo[0]) * k), Math.round(lo[1] + (hi[1] - lo[1]) * k), Math.round(lo[2] + (hi[2] - lo[2]) * k)]
                g.fillStyle = "rgb(" + c.join(",") + ")"; g.fill(); g.strokeStyle = "rgba(60,40,20,0.6)"; g.lineWidth = 1; g.stroke()
                g.fillStyle = "rgba(60,40,24,0.35)"
                if (upper) { g.beginPath(); g.arc(118, -40, 9, 0, Math.PI * 2); g.fill(); g.strokeStyle = "rgba(250,240,220,0.8)"; g.beginPath(); g.arc(118, -40, 5, 0, Math.PI * 2); g.stroke() }
                else { for (var i = 0; i < 4; i++) { g.beginPath(); g.arc(40 + i * 16, 30 + i * 9, 2.4, 0, Math.PI * 2); g.fill() } }
                g.restore()
            }
            wing(-1, true, s.wings[0].f); wing(1, true, s.wings[1].f); wing(-1, false, s.wings[2].f); wing(1, false, s.wings[3].f)
            g.fillStyle = "#3c2a1c"; g.beginPath(); g.ellipse(cx - 7, cy - 30, 14, 92); g.fill()
            g.strokeStyle = "#3c2a1c"; g.lineWidth = 1.4; g.beginPath(); g.moveTo(cx - 2, cy - 28); g.quadraticCurveTo(cx - 20, cy - 60, cx - 30, cy - 62); g.moveTo(cx + 2, cy - 28); g.quadraticCurveTo(cx + 20, cy - 60, cx + 30, cy - 62); g.stroke()
            g.fillStyle = "#a8a8b0"; g.beginPath(); g.arc(cx, cy - 14, 3, 0, Math.PI * 2); g.fill()
        }
    }
    Repeater { model: s.wings
        Column { x: index % 2 ? s.width - 136 : 28; y: index < 2 ? 22 : 262; spacing: 0
            Text { text: modelData.n; color: "#6a5a48"; font.family: s.face; font.italic: true; font.pixelSize: 14; anchors.right: index % 2 ? parent.right : undefined }
            Text { text: modelData.s; color: "#1e242c"; font.family: s.face; font.pixelSize: modelData.s.length > 9 ? 14 : 22; anchors.right: index % 2 ? parent.right : undefined } } }
    Rectangle {   // the label
        anchors.horizontalCenter: parent.horizontalCenter; y: 300; width: 220; height: 64; color: "#fbf8ef"; border.color: "#8a7a62"
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 0; text: Qt.formatTime(s.now, "HH:mm"); color: "#1e242c"; font.family: s.face; font.pixelSize: 40 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 44; text: Qt.formatDate(s.now, "d MMMM yyyy"); color: "#6a5a48"; font.family: s.face; font.italic: true; font.pixelSize: 13 }
    }
    Rectangle {   // brass card holder
        anchors.horizontalCenter: parent.horizontalCenter; y: parent.height - 44; width: 260; height: 32; radius: 3; color: "#b8964e"; border.color: "#6e5426"
        Rectangle { anchors.fill: parent; anchors.margins: 4; color: "#f4efe2" }
        Text { anchors.centerIn: parent; text: "load " + String(s.d.load || "0").split(" ")[0] + "   ·   kept " + P.uptime(s.d.uptime); color: "#3a3024"; font.family: s.face; font.pixelSize: 15 }
    }
    Timer { interval: 80; running: s.motion; repeat: true; onTriggered: s.t += 0.08 }
}
