import QtQuick
import "../code/parse.js" as P

// The final duel, seen from above. A ring of flat stones marks a circle in a cemetery of wooden crosses under a scorching
// sun; three black silhouettes stand on its edge, each with a draw meter beside it that fills with a reading — processor,
// memory and graphics load (disk without a graphics card). In the centre lies an open pocket watch showing the time, its
// second hand sweeping, and dust devils blow across while idle. The other readings are stamped on a wanted-style bill.
Item {
    id: s
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#18120e"
    property color muted: "#785a36"
    property color accent: "#aa1e18"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Smokum"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 1000; running: true; repeat: true; triggeredOnStart: true; onTriggered: s.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var duel: [ { n: "CPU", f: v(d.cpu) }, { n: "MEM", f: v(d.mem) }, gpu ? { n: "GPU", f: v(d.gpu) } : { n: "DISK", f: v(d.disk) } ]
    onTChanged: ground.requestPaint()
    onNowChanged: ground.requestPaint()

    Canvas {
        id: ground; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, cx = W / 2, cy = 226
            var sun = g.createRadialGradient(cx, cy, 30, cx, cy, 300); sun.addColorStop(0, "#f4c446"); sun.addColorStop(1, "#d8781e"); g.fillStyle = sun; g.fillRect(0, 0, W, H)
            g.strokeStyle = "rgba(120,60,10,0.25)"; g.lineWidth = 1; for (var c = 0; c < 18; c++) { g.beginPath(); g.moveTo((c * 97) % W, (c * 61) % H); g.lineTo((c * 97) % W + 20, (c * 61) % H + 12); g.lineTo((c * 97) % W + 26, (c * 61) % H + 30); g.stroke() }
            g.fillStyle = "#18120e"; for (var x = 0; x < 10; x++) { var gx = 20 + (x * 61) % 240, gy = 360 + (x * 37) % 50; g.fillRect(gx, gy, 3, 16); g.fillRect(gx - 5, gy + 4, 13, 3) }
            g.fillStyle = "#c89a5a"; g.beginPath(); g.arc(cx, cy, 120, 0, 2 * Math.PI); g.fill()
            g.fillStyle = "#8a6a44"; for (var k = 0; k < 28; k++) { var a = k / 28 * 2 * Math.PI; g.beginPath(); g.ellipse(cx + 124 * Math.cos(a) - 6, cy + 124 * Math.sin(a) - 4, 12, 8); g.fill() }
            for (var p = 0; p < 3; p++) { var pa = -Math.PI / 2 + p * 2 * Math.PI / 3, px = cx + 98 * Math.cos(pa), py = cy + 98 * Math.sin(pa)
                g.fillStyle = "#18120e"; g.beginPath(); g.ellipse(px - 18, py - 6, 36, 12); g.fill(); g.beginPath(); g.arc(px, py, 8, 0, 2 * Math.PI); g.fill()
                g.strokeStyle = "#18120e"; g.lineWidth = 3; g.beginPath(); g.moveTo(px, py); g.lineTo(px + 14 * Math.cos(pa + Math.PI), py + 14 * Math.sin(pa + Math.PI)); g.stroke()
                var f = s.duel[p].f / 100, bx = px - 30, by = p === 0 ? py - 44 : py + 24
                g.fillStyle = "rgba(24,18,14,0.6)"; g.fillRect(bx, by, 60, 8); g.fillStyle = "#aa1e18"; g.fillRect(bx + 1, by + 1, 58 * f, 6)
                g.fillStyle = "#18120e"; g.font = "18px '" + s.face + "'"; g.textAlign = "center"; g.fillText(s.duel[p].n + " " + Math.round(s.duel[p].f) + "%", bx + 30, p === 0 ? by - 4 : by + 26) }
            g.fillStyle = "#c8a050"; g.beginPath(); g.arc(cx, cy, 44, 0, 2 * Math.PI); g.fill()   // the watch
            g.fillStyle = "#f4ecd4"; g.beginPath(); g.arc(cx, cy, 38, 0, 2 * Math.PI); g.fill()
            g.fillStyle = "#c8a050"; g.beginPath(); g.ellipse(cx + 46, cy - 34, 34, 68); g.fill(); g.fillStyle = "#a07a30"; g.beginPath(); g.ellipse(cx + 51, cy - 27, 24, 54); g.fill()
            g.fillStyle = "#c8a050"; g.fillRect(cx - 4, cy - 50, 8, 8)
            for (var m = 0; m < 12; m++) { var ma = m / 12 * 2 * Math.PI; g.fillStyle = "#18120e"; g.fillRect(cx + 32 * Math.cos(ma) - 1, cy + 32 * Math.sin(ma) - 1, 2, 2) }
            var hh = s.now.getHours() % 12, mm = s.now.getMinutes(), ss = s.now.getSeconds()
            function hand(ang, len, w, col) { g.strokeStyle = col; g.lineWidth = w; g.lineCap = "round"; g.beginPath(); g.moveTo(cx, cy); g.lineTo(cx + len * Math.cos(ang), cy + len * Math.sin(ang)); g.stroke() }
            hand((hh + mm / 60) / 12 * 2 * Math.PI - Math.PI / 2, 18, 3, "#18120e"); hand(mm / 60 * 2 * Math.PI - Math.PI / 2, 27, 2, "#18120e"); hand(ss / 60 * 2 * Math.PI - Math.PI / 2, 30, 1, "#aa1e18")
            for (var dd = 0; dd < 2; dd++) { var dx = ((s.t * (20 + dd * 12) + dd * 200) % (W + 120)) - 60, dy = 60 + dd * 280
                for (var r = 0; r < 6; r++) { g.strokeStyle = "rgba(220,170,100," + (0.3 - r * 0.04) + ")"; g.lineWidth = 2; g.beginPath(); g.ellipse(dx - 6 - r * 2, dy - r * 8, 12 + r * 4, 6); g.stroke() } }
        }
    }
    Text { x: 18; y: 8; text: Qt.formatTime(s.now, "h:mm"); color: "#18120e"; font.family: s.face; font.pixelSize: 48 }
    Text { x: 20; y: 62; text: Qt.formatDate(s.now, "dddd d MMMM").toUpperCase(); color: "#5a3a1a"; font.family: s.face; font.pixelSize: 16 }
    Rectangle { anchors.right: parent.right; anchors.rightMargin: 14; anchors.bottom: parent.bottom; anchors.bottomMargin: 12; width: 170; height: 84; color: "#f0dcae"; border.color: "#18120e"; rotation: 3
        Column { anchors.centerIn: parent; spacing: 1
            Repeater { model: [ s.gpu ? "VIDEO MEM " + P.vram(s.d) : "SWAP " + P.bytes(s.d.swapUsed, 1), "LOAD " + String(s.d.load || "0").split(" ")[0], "UP " + P.uptime(s.d.uptime).toUpperCase() ]
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData; color: "#18120e"; font.family: s.face; font.pixelSize: 16 } } } }
    Timer { interval: 60; running: s.motion; repeat: true; onTriggered: s.t += 0.05 }
}
