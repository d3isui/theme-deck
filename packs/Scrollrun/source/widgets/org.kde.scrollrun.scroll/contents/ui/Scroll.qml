import QtQuick
import "../code/parse.js" as P

// A forest village at dawn: layers of tall trees, rooftops in the mist and leaves blowing past while idle. Across the top a
// training scroll is unrolled on its wooden rods, and four brush strokes are painted across it as long as their readings —
// processor, memory, graphics load and video memory used / total (disk and swap without a graphics card). At the noodle
// stand below, a bowl steams harder the busier the processor; the time is painted on the stand's cloth banner.
Item {
    id: s
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#281c14"
    property color muted: "#7c6854"
    property color accent: "#f0781e"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Mogra"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: s.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var strokes: [ { n: "processor", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                     { n: "memory", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                     gpu ? { n: "graphics", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                     gpu ? { n: "video mem.", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onTChanged: woods.requestPaint()

    Canvas {
        id: woods; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = s.t
            var sky = g.createLinearGradient(0, 0, 0, H); sky.addColorStop(0, "#f6c27a"); sky.addColorStop(0.5, "#f4dcae"); sky.addColorStop(1, "#c8d8b0"); g.fillStyle = sky; g.fillRect(0, 0, W, H)
            g.fillStyle = "#f8eed0"; g.beginPath(); g.arc(360, 230, 46, 0, Math.PI * 2); g.fill()
            var layers = [["#9ab48a", 210, 90], ["#6e9466", 250, 70], ["#3e6e46", 300, 56]]
            for (var L = 0; L < 3; L++) { g.fillStyle = layers[L][0]; for (var tr = -1; tr < 12; tr++) { var tx = tr * layers[L][2] + (L * 23) % 40, ty = layers[L][1]
                g.fillRect(tx + 18, ty - 20, 8 + L * 2, H); g.beginPath(); g.ellipse(tx - 10, ty - 90 + (tr % 3) * 12, 64, 110); g.fill() } }
            g.fillStyle = "#3a2a20"; for (var r = 0; r < 4; r++) { g.beginPath(); g.moveTo(40 + r * 110, 300); g.lineTo(80 + r * 110, 280); g.lineTo(120 + r * 110, 300); g.closePath(); g.fill() }
            g.fillStyle = "#6a4a30"; g.fillRect(0, 330, W, H - 330)
            for (var lf = 0; lf < 12; lf++) { var lx = (lf * 71 + t * 40) % (W + 40) - 20, ly = (lf * 47 + t * 10 + Math.sin(t + lf) * 14) % 320
                g.save(); g.translate(lx, ly); g.rotate(t + lf); g.fillStyle = lf % 2 ? "#5a9a3a" : "#e0902a"; g.beginPath(); g.ellipse(-5, -2.5, 10, 5); g.fill(); g.restore() }
        }
    }
    Rectangle { x: 14; y: 12; width: 432; height: 176; color: "#f2e4c0"
        Rectangle { x: -6; y: -6; width: 12; height: 188; radius: 6; color: "#7a4a24" }
        Rectangle { x: 426; y: -6; width: 12; height: 188; radius: 6; color: "#7a4a24" }
        Column { x: 18; y: 10; spacing: 4
            Repeater { model: s.strokes
                Item { width: 400; height: 38
                    Text { x: 0; y: 0; text: modelData.n; color: "#5a3a20"; font.family: s.face; font.pixelSize: 14 }
                    Text { anchors.right: parent.right; y: 0; text: modelData.s; color: "#b4281e"; font.family: s.face; font.pixelSize: 15 }
                    Canvas { x: 0; y: 18; width: 400; height: 18; property real f: modelData.f; onFChanged: requestPaint()
                        onPaint: { var g = getContext("2d"); g.reset(); var L = Math.max(8, 396 * f / 100)
                            g.fillStyle = "#1e1814"; g.beginPath(); g.moveTo(2, 9); g.quadraticCurveTo(4, 2, 14, 3); g.lineTo(L - 10, 5); g.quadraticCurveTo(L, 7, L - 2, 12); g.lineTo(14, 15); g.quadraticCurveTo(2, 15, 2, 9); g.fill()
                            g.fillStyle = "rgba(30,24,20,0.4)"; for (var k = 0; k < 6; k++) g.fillRect(L - 6 + k * 2, 6 + (k % 3) * 2, 1, 1) } } } } } }
    Item {   // noodle stand
        x: 250; y: 230; width: 200; height: 200
        Rectangle { x: 0; y: 0; width: 200; height: 54; color: "#b4281e"
            Text { anchors.horizontalCenter: parent.horizontalCenter; y: -2; text: Qt.formatTime(s.now, "HH:mm"); color: "#fbefd6"; font.family: s.face; font.pixelSize: 40 } }
        Repeater { model: 5; Rectangle { x: 6 + index * 40; y: 54; width: 30; height: 36; color: index % 2 ? "#e8d8b4" : "#f4e8c8"
            Text { anchors.centerIn: parent; text: [Qt.formatDate(s.now, "ddd"), Qt.formatDate(s.now, "d"), Qt.formatDate(s.now, "MMM"), "up", P.uptime(s.d.uptime).split(" ")[0]][index]; color: "#3a2414"; font.family: s.face; font.pixelSize: 11 } } }
        Rectangle { x: 0; y: 150; width: 200; height: 14; color: "#7a4a24" }
        Rectangle { x: 70; y: 120; width: 60; height: 32; radius: 16; color: "#fbefd6"; border.color: "#b4281e"; border.width: 3 }
        Repeater { model: 3; Canvas { x: 72 + index * 18; y: 60; width: 20; height: 60; property real ph: s.t * (1 + s.v(s.d.cpu) / 50) + index; onPhChanged: requestPaint()
            onPaint: { var g = getContext("2d"); g.reset(); g.strokeStyle = "rgba(255,255,255,0.8)"; g.lineWidth = 2.4; g.beginPath(); for (var y = 58; y > 4; y -= 4) g.lineTo(10 + Math.sin(y * 0.15 + ph * 2) * 5, y); g.stroke() } } }
    }
    Timer { interval: 70; running: s.motion; repeat: true; onTriggered: s.t += 0.07 }
}
