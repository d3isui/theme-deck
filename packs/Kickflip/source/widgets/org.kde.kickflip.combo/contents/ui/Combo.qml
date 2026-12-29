import QtQuick
import "../code/parse.js" as P

// A concrete bowl at a skatepark. A skater (a simple board-and-figure silhouette) carves the bowl and pops airs out of the
// lip while idle; the combo string under the time names a trick for how hard the machine is working, with a points total
// (memory in use) and a multiplier (the load). A special meter fills with the processor and catches fire when it's full,
// a balance meter rocks with graphics load (disk without a graphics card), and stickers slapped on the coping carry
// video memory used / total (or swap) and the uptime.
Item {
    id: k
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#161618"
    property color muted: "#606064"
    property color accent: "#f03c8c"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Sedgwick Ave Display"
    property date now: new Date()
    property real t: 0
    implicitWidth: 480
    implicitHeight: 420
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: k.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property real cpu: v(d.cpu)
    readonly property real cores: (d.cores && d.cores.length) ? d.cores.length : 1
    readonly property real ld: parseFloat(String(d.load || "0").split(" ")[0])
    readonly property string trick: cpu > 80 ? "540 Spin + Smith Grind + Manual" : (cpu > 50 ? "Kickflip + Boardslide + Manual" : (cpu > 20 ? "Ollie + 50-50 Grind" : "Ollie"))
    onTChanged: bowl.requestPaint()

    Canvas {
        id: bowl; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = k.t
            g.fillStyle = "#bcbcb6"; g.fillRect(0, 0, W, H)
            for (var i = 0; i < 160; i++) { g.fillStyle = i % 2 ? "rgba(0,0,0,0.06)" : "rgba(255,255,255,0.12)"; g.fillRect((i * 97) % W, (i * 61) % H, 2, 2) }
            var top = 170, bot = H - 10
            var gr = g.createLinearGradient(0, top, 0, bot); gr.addColorStop(0, "#9a9a94"); gr.addColorStop(1, "#d6d6d0")
            g.fillStyle = gr; g.beginPath(); g.moveTo(20, top); g.quadraticCurveTo(20, bot, W / 2, bot); g.quadraticCurveTo(W - 20, bot, W - 20, top); g.closePath(); g.fill()
            g.fillStyle = "#e6e6e0"; g.fillRect(10, top - 8, W - 20, 10)   // coping
            g.strokeStyle = "#7a7a74"; g.lineWidth = 2; g.beginPath(); g.moveTo(10, top + 2); g.lineTo(W - 10, top + 2); g.stroke()
            var ph = (t * 0.25) % 2, s = ph < 1 ? ph : 2 - ph, ang = Math.PI * (0.05 + 0.9 * s)   // the skater carves the bowl
            var rx = (W - 40) / 2, ry = bot - top, cx = W / 2
            var px = cx - rx * Math.cos(ang), py = top + ry * Math.sin(ang)
            var air = 0; if (s < 0.08 || s > 0.92) { var e = s < 0.08 ? (0.08 - s) / 0.08 : (s - 0.92) / 0.08; air = 70 * Math.sin(e * Math.PI / 2) }
            py = Math.min(py, top + ry) - air
            g.save(); g.translate(px, py); g.rotate(ang - Math.PI / 2 + (air > 0 ? t * 6 : 0))
            g.fillStyle = "#161618"; g.fillRect(-14, -3, 28, 4); g.fillStyle = "#f03c8c"; g.beginPath(); g.arc(-9, 3, 2.4, 0, 2 * Math.PI); g.arc(9, 3, 2.4, 0, 2 * Math.PI); g.fill()
            g.strokeStyle = "#161618"; g.lineWidth = 3; g.lineCap = "round"; g.beginPath(); g.moveTo(-6, -3); g.lineTo(-2, -18); g.lineTo(6, -3); g.moveTo(-2, -18); g.lineTo(0, -32); g.stroke()
            g.beginPath(); g.moveTo(0, -28); g.lineTo(-10, -22); g.moveTo(0, -28); g.lineTo(10, -24); g.stroke(); g.fillStyle = "#161618"; g.beginPath(); g.arc(0, -37, 5, 0, 2 * Math.PI); g.fill()
            g.restore()
        }
    }
    Text { x: 18; y: 2; text: Qt.formatTime(k.now, "h:mm"); color: "#161618"; font.family: k.face; font.pixelSize: 72; rotation: -3 }
    Text { x: 22; y: 82; text: Qt.formatDate(k.now, "dddd d MMMM"); color: "#3c3c40"; font.family: k.face; font.pixelSize: 18 }
    Column {
        anchors.right: parent.right; anchors.rightMargin: 18; y: 14; spacing: 4
        Text { anchors.right: parent.right; text: P.bytes(k.d.memUsed) + "  ×" + Math.max(1, Math.round(k.ld * 2)); color: "#f03c8c"; font.family: k.face; font.pixelSize: 28; style: Text.Outline; styleColor: "#161618" }
        Text { anchors.right: parent.right; text: k.trick; color: "#161618"; font.family: k.face; font.pixelSize: 15 }
        Item { width: 1; height: 6 }
        Text { anchors.right: parent.right; text: "SPECIAL · CPU " + P.pct(k.d.cpu) + "%"; color: "#3c3c40"; font.family: k.face; font.pixelSize: 13 }
        Rectangle { anchors.right: parent.right; width: 200; height: 14; color: "#161618"; radius: 2
            Rectangle { x: 2; y: 2; height: 10; width: (parent.width - 4) * k.cpu / 100; radius: 1
                gradient: Gradient { orientation: Gradient.Horizontal; GradientStop { position: 0; color: "#fae63c" } GradientStop { position: 1; color: k.cpu > 95 ? "#fa1e14" : "#fa7814" } }
                opacity: k.cpu > 95 && k.motion ? 0.75 + 0.25 * Math.sin(k.t * 20) : 1 } }
        Text { anchors.right: parent.right; text: (k.gpu ? "BALANCE · GPU " + P.pct(k.d.gpu) : "BALANCE · DISK " + P.pct(k.d.disk)) + "%"; color: "#3c3c40"; font.family: k.face; font.pixelSize: 13 }
        Item { anchors.right: parent.right; width: 200; height: 14
            Rectangle { anchors.verticalCenter: parent.verticalCenter; width: parent.width; height: 4; color: "#161618" }
            Rectangle { width: 10; height: 14; radius: 2; color: "#3caaf0"; border.color: "#161618"
                x: (parent.width - 10) * ((k.gpu ? k.v(k.d.gpu) : k.v(k.d.disk)) / 100) * (k.motion ? 0.9 + 0.1 * Math.sin(k.t * 4) : 1) } }
    }
    Repeater {   // stickers on the coping
        model: [ { c: "#aae628", s: k.gpu ? "VRAM " + P.vram(k.d) : "SWAP " + P.bytes(k.d.swapUsed, 1), x: 40, r: -6 }, { c: "#3caaf0", s: "UP " + P.uptime(k.d.uptime).toUpperCase(), x: 270, r: 5 } ]
        Rectangle { x: modelData.x; y: 148; width: lbl.implicitWidth + 20; height: 30; radius: 4; color: "white"; rotation: modelData.r
            Rectangle { anchors.fill: parent; anchors.margins: 3; radius: 3; color: modelData.c }
            Text { id: lbl; anchors.centerIn: parent; text: modelData.s; color: "#161618"; font.family: k.face; font.pixelSize: 15 } } }
    Timer { interval: 40; running: k.motion; repeat: true; onTriggered: k.t += 0.02 }
}
