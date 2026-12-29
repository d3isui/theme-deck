import QtQuick
import "../code/parse.js" as P

// The carved stone control panel at the foot of the screen. A big red life orb on the left holds memory headroom and a blue
// mana orb on the right processor headroom, each liquid with a rippling surface that sways while idle. Between them, a stone
// panel holds the time in a gold serif over a torchlit backdrop, an experience bar (the load) and a belt of four potion
// slots for graphics load, video memory used / total (disk and swap without a graphics card), uptime and the process count.
Item {
    id: s
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#d6ccba"
    property color muted: "#887e6e"
    property color accent: "#c8aa64"
    property color link; property color neutral; property color negative; property color positive
    property string face: "MedievalSharp"
    property date now: new Date()
    property real t: 0
    implicitWidth: 480
    implicitHeight: 400
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: s.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property real cores: (d.cores && d.cores.length) ? d.cores.length : 1
    readonly property real loadF: Math.min(100, 100 * parseFloat(String(d.load || "0").split(" ")[0]) / cores)

    component Orb: Canvas {
        property real f: 0
        property color liquid: "red"
        property string label: ""
        width: 150; height: 150
        onFChanged: requestPaint()
        Connections { target: s; function onTChanged() { requestPaint() } }
        onPaint: {
            var g = getContext("2d"); g.reset(); var c = 75, R = 64
            g.fillStyle = "#3c3834"; g.beginPath(); g.arc(c, c, R + 10, 0, 2 * Math.PI); g.fill()
            g.strokeStyle = "#c8aa64"; g.lineWidth = 2; g.beginPath(); g.arc(c, c, R + 9, 0, 2 * Math.PI); g.stroke()
            g.save(); g.beginPath(); g.arc(c, c, R, 0, 2 * Math.PI); g.clip()
            g.fillStyle = "#0a0808"; g.fillRect(0, 0, 150, 150)
            var level = c + R - 2 * R * f / 100
            g.fillStyle = liquid; g.beginPath(); g.moveTo(0, 150)
            for (var x = 0; x <= 150; x += 5) g.lineTo(x, level + 3 * Math.sin(x / 14 + s.t * 2))
            g.lineTo(150, 150); g.closePath(); g.fill()
            var gl = g.createRadialGradient(c - 22, c - 26, 2, c, c, R); gl.addColorStop(0, "rgba(255,255,255,0.35)"); gl.addColorStop(0.4, "rgba(255,255,255,0.05)"); gl.addColorStop(1, "rgba(0,0,0,0.4)")
            g.fillStyle = gl; g.fillRect(0, 0, 150, 150); g.restore()
            g.fillStyle = "#f0e6d0"; g.font = "22px '" + s.face + "'"; g.textAlign = "center"; g.fillText(Math.round(f) + "%", c, c + 8)
            g.font = "12px '" + s.face + "'"; g.fillStyle = "#e0d4bc"; g.fillText(label, c, c + 26)
        }
    }

    Rectangle { anchors.fill: parent; color: "#141210"; border.color: "#5a524a"; border.width: 2 }
    Canvas {   // torchlit backdrop and stone
        anchors.fill: parent; anchors.margins: 2
        onPaint: { var g = getContext("2d"); g.reset(); var W = width, H = height
            var tg = g.createRadialGradient(W / 2, 60, 0, W / 2, 60, 200); tg.addColorStop(0, "rgba(230,140,50,0.35)"); tg.addColorStop(1, "rgba(230,140,50,0)"); g.fillStyle = tg; g.fillRect(0, 0, W, H)
            g.fillStyle = "#2c2824"; g.fillRect(0, H - 150, W, 150)
            g.strokeStyle = "rgba(0,0,0,0.5)"; g.lineWidth = 1
            for (var y = H - 150; y < H; y += 25) { g.beginPath(); g.moveTo(0, y); g.lineTo(W, y); g.stroke(); for (var x = (y / 25) % 2 ? 0 : 30; x < W; x += 60) { g.beginPath(); g.moveTo(x, y); g.lineTo(x, y + 25); g.stroke() } }
            g.strokeStyle = "#c8aa64"; g.lineWidth = 2; g.beginPath(); g.moveTo(0, H - 150); g.lineTo(W, H - 150); g.stroke() } }
    Orb { x: 8; y: parent.height - 158; f: 100 - s.v(s.d.mem); liquid: "#b41414"; label: "life · mem " + P.pct(s.d.mem) + "%" }
    Orb { anchors.right: parent.right; anchors.rightMargin: 8; y: parent.height - 158; f: 100 - s.v(s.d.cpu); liquid: "#1e32be"; label: "mana · cpu " + P.pct(s.d.cpu) + "%" }
    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 20; text: Qt.formatTime(s.now, "h:mm"); color: "#e6c88a"; font.family: s.face; font.pixelSize: 72; style: Text.Raised; styleColor: "#3a2410" }
    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 104; text: Qt.formatDate(s.now, "dddd, d MMMM"); color: "#b4a68a"; font.family: s.face; font.pixelSize: 17 }
    Column {
        anchors.horizontalCenter: parent.horizontalCenter; y: parent.height - 136; spacing: 8
        Row { spacing: 6
            Repeater { model: [ { c: "#c89628", s: s.gpu ? P.pct(s.d.gpu) + "%" : P.pct(s.d.disk) + "%", n: s.gpu ? "gpu" : "disk" },
                                { c: "#965ab4", s: s.gpu ? P.vram(s.d).split("/")[0] : P.bytes(s.d.swapUsed, 1), n: s.gpu ? "vram" : "swap" },
                                { c: "#3c8c3c", s: P.uptime(s.d.uptime), n: "up" }, { c: "#b4b4b4", s: String(s.d.procs || 0), n: "procs" } ]
                Rectangle { width: 40; height: 72; color: "#1a1816"; border.color: "#6a625a"
                    Rectangle { anchors.horizontalCenter: parent.horizontalCenter; y: 8; width: 6; height: 6; color: "#8a6a40" }
                    Rectangle { anchors.horizontalCenter: parent.horizontalCenter; y: 14; width: 20; height: 22; radius: 10; color: modelData.c; border.color: "#d0d0d8" }
                    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 40; text: modelData.s; color: "#f0e6d0"; font.family: s.face; font.pixelSize: modelData.s.length > 4 ? 9 : 12 }
                    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 56; text: modelData.n; color: "#887e6e"; font.family: s.face; font.pixelSize: 10 } } } }
        Rectangle { width: 178; height: 8; color: "#0a0908"; border.color: "#6a625a"
            Rectangle { x: 1; y: 1; height: 6; width: (parent.width - 2) * s.loadF / 100; color: "#c8aa64" } }
        Text { anchors.horizontalCenter: parent.horizontalCenter; text: "experience · load " + String(s.d.load || "0").split(" ")[0]; color: "#887e6e"; font.family: s.face; font.pixelSize: 12 }
    }
    Timer { interval: 70; running: s.motion; repeat: true; onTriggered: s.t += 0.05 }
}
