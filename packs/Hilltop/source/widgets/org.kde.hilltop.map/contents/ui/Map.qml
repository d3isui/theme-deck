import QtQuick
import "../code/parse.js" as P

// An island map. Round green hills roll under a sky-blue backdrop with puffy clouds drifting by while idle; a dotted path
// winds between five level dots that light up yellow as each reading climbs past them (processor), and a little bouncing
// marker walks the path. A chunky outlined clock sits in the sky, and a row of sprite counters along the bottom keeps
// memory, graphics load and video memory used / total (disk and swap without a graphics card) and the load.
Item {
    id: m
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#181e28"
    property color muted: "#606e7e"
    property color accent: "#1e82dc"
    property color link; property color neutral; property color negative; property color positive
    property string face: "DynaPuff"
    property date now: new Date()
    property real tick: 0
    implicitWidth: 460
    implicitHeight: 420
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: m.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var nodes: [[50, 280], [130, 236], [220, 268], [310, 220], [400, 250]]
    readonly property real cpuF: v(d.cpu)
    onTickChanged: world.requestPaint()
    onCpuFChanged: world.requestPaint()

    Rectangle { anchors.fill: parent; radius: 14; border.color: "#181e28"; border.width: 4
                gradient: Gradient { GradientStop { position: 0; color: "#5ab4f8" } GradientStop { position: 1; color: "#b4e2fc" } } }
    Canvas {
        id: world; anchors.fill: parent; anchors.margins: 4
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = m.tick
            function cloud(x, y, s) { g.fillStyle = "white"; g.strokeStyle = "#181e28"; g.lineWidth = 2
                g.beginPath(); g.arc(x, y, 12 * s, Math.PI * 0.5, Math.PI * 1.5); g.arc(x + 16 * s, y - 10 * s, 14 * s, Math.PI, Math.PI * 2); g.arc(x + 34 * s, y, 12 * s, Math.PI * 1.5, Math.PI * 0.5); g.closePath(); g.fill(); g.stroke() }
            cloud((40 + t * 12) % (W + 80) - 40, 160, 1); cloud((260 + t * 8) % (W + 80) - 40, 130, 0.8)
            function hill(cx, r, col) { g.fillStyle = col; g.strokeStyle = "#181e28"; g.lineWidth = 3
                g.beginPath(); g.arc(cx, H - 60, r, Math.PI, 0); g.lineTo(cx + r, H); g.lineTo(cx - r, H); g.closePath(); g.fill(); g.stroke()
                g.fillStyle = "rgba(255,255,255,0.25)"; g.beginPath(); g.ellipse(cx - r * 0.5, H - 60 - r * 0.8, r * 0.4, r * 0.18); g.fill() }
            hill(90, 120, "#3ca83c"); hill(360, 140, "#50be46"); hill(230, 90, "#64c850")
            g.setLineDash([6, 6]); g.strokeStyle = "#f0e0a0"; g.lineWidth = 4
            g.beginPath(); g.moveTo(m.nodes[0][0], m.nodes[0][1]); for (var i = 1; i < m.nodes.length; i++) g.lineTo(m.nodes[i][0] * W / 452, m.nodes[i][1]); g.stroke(); g.setLineDash([])
            for (var k = 0; k < m.nodes.length; k++) { var lit = (k + 1) * 20 <= m.cpuF + 10
                g.fillStyle = lit ? "#fad232" : "#d23232"; g.strokeStyle = "#181e28"; g.lineWidth = 3
                g.beginPath(); g.arc(m.nodes[k][0] * W / 452, m.nodes[k][1], 10, 0, 2 * Math.PI); g.fill(); g.stroke() }
            var seg = Math.floor(t * 0.5) % 4, f = (t * 0.5) % 1, a = m.nodes[seg], b = m.nodes[seg + 1]
            var px = (a[0] + (b[0] - a[0]) * f) * W / 452, py = a[1] + (b[1] - a[1]) * f - 14 - 8 * Math.abs(Math.sin(t * 6))
            g.fillStyle = "white"; g.strokeStyle = "#181e28"; g.lineWidth = 2.5; g.beginPath(); g.arc(px, py, 7, 0, 2 * Math.PI); g.fill(); g.stroke()
            g.fillStyle = "#181e28"; g.fillRect(px - 3, py - 2, 2, 4); g.fillRect(px + 1, py - 2, 2, 4)
        }
    }
    Text { x: 24; y: 14; text: Qt.formatTime(m.now, "h:mm"); color: "white"; font.family: m.face; font.weight: Font.Bold; font.pixelSize: 64; style: Text.Outline; styleColor: "#181e28" }
    Text { x: 28; y: 88; text: Qt.formatDate(m.now, "dddd d MMM"); color: "white"; font.family: m.face; font.weight: Font.DemiBold; font.pixelSize: 17; style: Text.Outline; styleColor: "#181e28" }
    Rectangle { anchors.right: parent.right; anchors.rightMargin: 22; y: 20; width: 96; height: 70; radius: 10; color: "#fff8e0"; border.color: "#181e28"; border.width: 3
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 4; text: P.pct(m.d.cpu) + "%"; color: "#181e28"; font.family: m.face; font.weight: Font.Bold; font.pixelSize: 28 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 42; text: "processor"; color: "#606e7e"; font.family: m.face; font.weight: Font.DemiBold; font.pixelSize: 12 } }
    Row {
        x: 16; y: parent.height - 62; spacing: 8
        Repeater {
            model: [ { c: "#3c6ee6", n: "MEM", s: P.pct(m.d.mem) + "%" },
                     m.gpu ? { c: "#fad232", n: "GPU", s: P.pct(m.d.gpu) + "%" } : { c: "#fad232", n: "DISK", s: P.pct(m.d.disk) + "%" },
                     m.gpu ? { c: "#e664be", n: "VRAM", s: P.vram(m.d) } : { c: "#e664be", n: "SWAP", s: P.bytes(m.d.swapUsed, 1) },
                     { c: "#e63232", n: "LOAD", s: String(m.d.load || "0").split(" ")[0] } ]
            Rectangle { width: (460 - 32 - 24) / 4; height: 46; radius: 10; color: "#fff8e0"; border.color: "#181e28"; border.width: 3
                Rectangle { x: 8; anchors.verticalCenter: parent.verticalCenter; width: 18; height: 18; radius: 9; color: modelData.c; border.color: "#181e28"; border.width: 2 }
                Column { x: 32; anchors.verticalCenter: parent.verticalCenter
                    Text { text: modelData.s; color: "#181e28"; font.family: m.face; font.weight: Font.Bold; font.pixelSize: modelData.s.length > 6 ? 11 : 16 }
                    Text { text: modelData.n; color: "#606e7e"; font.family: m.face; font.weight: Font.DemiBold; font.pixelSize: 10 } } } }
    }
    Timer { interval: 50; running: m.motion; repeat: true; onTriggered: m.tick += 0.03 }
}
