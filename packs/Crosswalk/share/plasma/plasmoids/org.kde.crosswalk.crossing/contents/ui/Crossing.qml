import QtQuick
import "../code/parse.js" as P

// A quiet tree-lined street on a summer morning, a zebra crossing running across it. Four black-and-white striped poles
// stand along the kerb with amber globes on top — processor, memory, graphics load and video memory used / total (disk and
// swap without a graphics card) — each globe blinking while idle and glowing brighter the higher its reading. Leaves stir.
// A white enamel street sign gives the time and date, with load and uptime on a smaller plate beneath.
Item {
    id: c
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#1e2222"
    property color muted: "#686e6e"
    property color accent: "#3c6ea0"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Instrument Sans"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: c.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var poles: [ { n: "CPU", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                   { n: "MEM", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                   gpu ? { n: "GPU", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "DISK", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                   gpu ? { n: "VRAM", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onTChanged: street.requestPaint()

    Canvas {
        id: street; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = c.t
            var sky = g.createLinearGradient(0, 0, 0, 180); sky.addColorStop(0, "#86b4d8"); sky.addColorStop(1, "#dceaf2"); g.fillStyle = sky; g.fillRect(0, 0, W, H)
            for (var k = 0; k < 7; k++) { var tx = k * 72 - 10 + Math.sin(t * 0.6 + k) * 2; g.fillStyle = "#4e6a3a"; g.beginPath(); g.ellipse(tx - 10, 30 + (k % 2) * 10, 92, 120); g.fill()
                g.fillStyle = "#6a8a4a"; g.beginPath(); g.ellipse(tx + 4, 40 + (k % 2) * 10, 60, 80); g.fill(); g.fillStyle = "#4a3a2a"; g.fillRect(tx + 32, 140, 6, 60) }
            g.fillStyle = "#b8b2a4"; g.fillRect(0, 196, W, 14)
            g.fillStyle = "#606264"; g.beginPath(); g.moveTo(0, 210); g.lineTo(W, 210); g.lineTo(W, H); g.lineTo(0, H); g.closePath(); g.fill()
            for (var s = 0; s < 8; s++) { var y0 = 222 + s * 26, h = 14 + s * 1.2; g.fillStyle = "#f6f6f2"; g.beginPath(); g.moveTo(110 - s * 8, y0); g.lineTo(350 + s * 8, y0); g.lineTo(352 + s * 9, y0 + h); g.lineTo(108 - s * 9, y0 + h); g.closePath(); g.fill() }
            g.fillStyle = "#f4f2ea"; g.beginPath(); g.moveTo(370, 214); g.lineTo(440, 214); g.quadraticCurveTo(452, 214, 452, 230); g.lineTo(452, 244); g.lineTo(362, 244); g.lineTo(362, 226); g.quadraticCurveTo(362, 214, 370, 214); g.fill()
            g.fillStyle = "#202224"; g.beginPath(); g.arc(380, 246, 9, 0, Math.PI * 2); g.arc(436, 246, 9, 0, Math.PI * 2); g.fill()
        }
    }
    Row {
        x: 16; y: 118; spacing: 18
        Repeater { model: c.poles
            Column { spacing: 2; width: 52
                Item { width: 52; height: 150
                    Rectangle { anchors.horizontalCenter: parent.horizontalCenter; y: 0; width: 34; height: 34; radius: 17; color: "#faaa28"; opacity: 0.25 + 0.75 * Math.max(0.2, modelData.f / 100) * (c.motion && Math.floor(c.t * 1.2 + index) % 2 ? 0.55 : 1) }
                    Rectangle { anchors.horizontalCenter: parent.horizontalCenter; y: -8; width: 50; height: 50; radius: 25; color: "#faaa28"; opacity: 0.18 * modelData.f / 100 }
                    Repeater { model: 10; Rectangle { x: 23; y: 34 + index * 11.6; width: 6; height: 11.6; color: index % 2 ? "#f6f6f2" : "#1e2020" } } }
                Rectangle { width: 52; height: 34; radius: 3; color: "#f6f6f2"; border.color: "#1e2020"
                    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 1; text: modelData.n; color: "#1e2020"; font.family: c.face; font.weight: Font.Bold; font.pixelSize: 11 }
                    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 15; text: modelData.s; color: "#1e2020"; font.family: c.face; font.pixelSize: modelData.s.length > 6 ? 10 : 13 } } } }
    }
    Rectangle {   // street sign
        x: 286; y: 14; width: 162; height: 84; radius: 6; color: "#f8f8f4"; border.color: "#1e2020"; border.width: 3
        Rectangle { x: 6; y: 50; width: 150; height: 3; color: "#c83228" }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 2; text: Qt.formatTime(c.now, "HH:mm"); color: "#1e2020"; font.family: c.face; font.weight: Font.Bold; font.pixelSize: 40 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 58; text: Qt.formatDate(c.now, "dddd d MMMM").toUpperCase(); color: "#1e2020"; font.family: c.face; font.weight: Font.DemiBold; font.pixelSize: 11; font.letterSpacing: 1 }
    }
    Rectangle { x: 310; y: 102; width: 114; height: 24; radius: 4; color: "#f8f8f4"; border.color: "#1e2020"; border.width: 2
        Text { anchors.centerIn: parent; text: "LOAD " + String(c.d.load || "0").split(" ")[0] + " · " + P.uptime(c.d.uptime).toUpperCase(); color: "#1e2020"; font.family: c.face; font.pixelSize: 10 } }
    Timer { interval: 80; running: c.motion; repeat: true; onTriggered: c.t += 0.08 }
}
