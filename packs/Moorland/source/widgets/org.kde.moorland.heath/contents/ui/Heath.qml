import QtQuick
import "../code/parse.js" as P

// The open moor under a running grey sky: heather and bog cotton tossing, a lone thorn tree bent by the wind that sways
// harder while idle, clouds racing, and a farmhouse on the ridge with one lit window. Four dry-stone cairns stand on the
// heath, each piled as high as its reading — processor, memory, graphics load and video memory used / total (disk and swap
// without a graphics card). The time, date, load and uptime are cut into a stone gatepost.
Item {
    id: m
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#242228"
    property color muted: "#6e6a70"
    property color accent: "#78466e"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Cormorant Unicase"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: m.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var cairns: [ { n: "cpu", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                    { n: "memory", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                    gpu ? { n: "gpu", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                    gpu ? { n: "vram", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onTChanged: moor.requestPaint()

    Canvas {
        id: moor; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = m.t
            var sky = g.createLinearGradient(0, 0, 0, 200); sky.addColorStop(0, "#5a6068"); sky.addColorStop(1, "#b8b8bc"); g.fillStyle = sky; g.fillRect(0, 0, W, H)
            g.fillStyle = "rgba(70,74,82,0.55)"; for (var c = 0; c < 5; c++) { var cx = ((t * 30 + c * 130) % (W + 200)) - 100; g.beginPath(); g.ellipse(cx, 20 + c * 18, 160, 34); g.fill() }
            g.fillStyle = "#6e7a5a"; g.beginPath(); g.moveTo(0, 170); g.quadraticCurveTo(200, 130, W, 160); g.lineTo(W, H); g.lineTo(0, H); g.closePath(); g.fill()
            g.fillStyle = "#3a3630"; g.fillRect(330, 128, 60, 26); g.beginPath(); g.moveTo(326, 130); g.lineTo(360, 112); g.lineTo(394, 130); g.closePath(); g.fill()
            g.fillStyle = "rgba(250,210,130,0.9)"; g.fillRect(344, 136, 8, 8)
            g.fillStyle = "#8a5a82"; for (var h = 0; h < 120; h++) { var hx = (h * 37) % W, hy = 200 + (h * 23) % 220; g.beginPath(); g.ellipse(hx + Math.sin(t * 2 + h) * 2, hy, 12, 6); g.fill() }
            g.fillStyle = "rgba(240,238,230,0.9)"; for (var b = 0; b < 30; b++) { var bx = (b * 71) % W, by = 196 + (b * 41) % 200; g.beginPath(); g.arc(bx + Math.sin(t * 3 + b) * 3, by, 2.4, 0, Math.PI * 2); g.fill() }
            var sw = Math.sin(t * 1.4) * 0.06 + 0.32; g.save(); g.translate(70, 240); g.strokeStyle = "#2a241e"; g.lineWidth = 8; g.beginPath(); g.moveTo(0, 0); g.quadraticCurveTo(20, -60, 90 * Math.cos(-sw), -100); g.stroke()
            g.lineWidth = 3; for (var k = 0; k < 6; k++) { g.beginPath(); g.moveTo(30 + k * 10, -50 - k * 8); g.lineTo(80 + k * 14 + Math.sin(t * 2 + k) * 4, -60 - k * 8 + 8); g.stroke() } g.restore()
        }
    }
    Rectangle {   // gatepost
        x: parent.width - 150; y: 180; width: 132; height: 150; color: "#8a8a84"; border.color: "#5a5a54"
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 6; text: Qt.formatTime(m.now, "HH:mm"); color: "#2a2a28"; font.family: m.face; font.weight: Font.DemiBold; font.pixelSize: 42 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 60; text: Qt.formatDate(m.now, "dddd"); color: "#2a2a28"; font.family: m.face; font.pixelSize: 16 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 80; text: Qt.formatDate(m.now, "d MMMM"); color: "#2a2a28"; font.family: m.face; font.pixelSize: 16 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 108; text: "load " + String(m.d.load || "0").split(" ")[0]; color: "#3a3a38"; font.family: m.face; font.pixelSize: 13 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 126; text: P.uptime(m.d.uptime); color: "#3a3a38"; font.family: m.face; font.pixelSize: 13 }
    }
    Row {
        x: 16; y: 270; spacing: 6
        Repeater { model: m.cairns
            Column { width: 66; spacing: 2
                Item { width: 66; height: 110
                    Repeater { model: Math.max(1, Math.round(modelData.f / 10))
                        Rectangle { x: 33 - (30 - index * 2.2) / 2 + ((index % 2) ? 2 : -2); y: 110 - (index + 1) * 10.5; width: 30 - index * 2.2; height: 10; radius: 4; color: index % 3 === 0 ? "#9a9890" : (index % 3 === 1 ? "#86847c" : "#aaa8a0"); border.color: "#5a5a54" } } }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.n; color: "#f0eee8"; font.family: m.face; font.weight: Font.DemiBold; font.pixelSize: 14 }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.s; color: "#f0eee8"; font.family: m.face; font.pixelSize: modelData.s.length > 6 ? 12 : 16 } } }
    }
    Timer { interval: 70; running: m.motion; repeat: true; onTriggered: m.t += 0.07 }
}
