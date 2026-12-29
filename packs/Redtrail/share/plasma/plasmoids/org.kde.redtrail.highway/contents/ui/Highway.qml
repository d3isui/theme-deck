import QtQuick
import "../code/parse.js" as P

// A neon megacity at night seen from an elevated highway running away to a vanishing point. Signs flicker on the towers and
// the lane markings rush past while idle. Down four lanes, red tail-light streaks race toward the horizon, each stretched as
// long as its reading — processor, memory, graphics load and video memory used / total (disk and swap without a graphics
// card). The time is set in a leaning bold face across the sky, with the date, load and uptime on a road sign.
Item {
    id: h
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#f0eef2"
    property color muted: "#8c8896"
    property color accent: "#ec1e24"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Fugaz One"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: h.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var lanes: [ { n: "CPU", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                   { n: "MEM", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                   gpu ? { n: "GPU", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "DISK", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                   gpu ? { n: "VRAM", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onTChanged: road.requestPaint()

    Canvas {
        id: road; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = h.t, vx = 230, vy = 170
            var sky = g.createLinearGradient(0, 0, 0, vy); sky.addColorStop(0, "#07070c"); sky.addColorStop(1, "#2a1426"); g.fillStyle = sky; g.fillRect(0, 0, W, H)
            var towers = [[0, 60, 50], [44, 30, 40], [80, 90, 36], [120, 50, 30], [300, 40, 34], [330, 80, 44], [370, 20, 50], [414, 70, 46]]
            for (var k = 0; k < towers.length; k++) { var tx = towers[k][0], ty = towers[k][1], tw = towers[k][2]; g.fillStyle = "#0e0e16"; g.fillRect(tx, ty, tw, vy - ty + 20)
                for (var wy = ty + 8; wy < vy; wy += 9) for (var wx = tx + 4; wx < tx + tw - 4; wx += 7) if (((wx * 7 + wy * 3 + k) % 11) < 3) { g.fillStyle = (wx + wy) % 3 ? "rgba(250,170,50,0.7)" : "rgba(60,220,240,0.6)"; g.fillRect(wx, wy, 3, 4) } }
            var signs = [[50, 100, "#ec1e24"], [340, 110, "#3cdcf0"], [128, 74, "#f0a0e0"], [388, 60, "#faaa32"]]
            for (var s = 0; s < signs.length; s++) { var on = !h.motion || Math.sin(t * (3 + s) + s * 2) > -0.7; if (!on) continue; g.fillStyle = signs[s][2]; g.fillRect(signs[s][0], signs[s][1], 6, 34); g.shadowColor = signs[s][2]; g.shadowBlur = 10; g.fillRect(signs[s][0], signs[s][1], 6, 34); g.shadowBlur = 0 }
            g.fillStyle = "#16161e"; g.beginPath(); g.moveTo(vx - 6, vy); g.lineTo(vx + 6, vy); g.lineTo(W + 80, H); g.lineTo(-80, H); g.closePath(); g.fill()
            g.strokeStyle = "#3a3a46"; g.lineWidth = 3; g.beginPath(); g.moveTo(vx - 6, vy); g.lineTo(-80, H); g.moveTo(vx + 6, vy); g.lineTo(W + 80, H); g.stroke()
            for (var m = 0; m < 3; m++) { var lx = -80 + (W + 160) * (m + 1) / 4
                for (var dsh = 0; dsh < 8; dsh++) { var p = ((dsh / 8 + (h.motion ? t * 0.5 : 0)) % 1), p2 = Math.min(1, p + 0.05), ease = function(q) { return q * q }
                    g.strokeStyle = "rgba(240,240,230,0.5)"; g.lineWidth = 1 + 3 * ease(p); g.beginPath(); g.moveTo(vx + (lx - vx) * ease(p), vy + (H - vy) * ease(p)); g.lineTo(vx + (lx - vx) * ease(p2), vy + (H - vy) * ease(p2)); g.stroke() } }
            for (var i = 0; i < 4; i++) { var cxL = -80 + (W + 160) * (i + 0.5) / 4, f = Math.max(0.04, h.lanes[i].f / 100), q0 = 0.95, q1 = 0.95 - 0.85 * f
                var x0 = vx + (cxL - vx) * q0 * q0, y0 = vy + (H - vy) * q0 * q0, x1 = vx + (cxL - vx) * q1 * q1, y1 = vy + (H - vy) * q1 * q1
                var gr = g.createLinearGradient(x0, y0, x1, y1); gr.addColorStop(0, "rgba(255,230,220,1)"); gr.addColorStop(0.1, "rgba(236,30,36,0.95)"); gr.addColorStop(1, "rgba(236,30,36,0)")
                g.strokeStyle = gr; g.lineCap = "round"; g.lineWidth = 8; g.beginPath(); g.moveTo(x0, y0); g.lineTo(x1, y1); g.stroke()
                g.lineWidth = 2; g.strokeStyle = "rgba(255,240,230,0.8)"; g.beginPath(); g.moveTo(x0, y0); g.lineTo(x0 + (x1 - x0) * 0.15, y0 + (y1 - y0) * 0.15); g.stroke() }
        }
    }
    Repeater { model: h.lanes
        Rectangle { x: 8 + index * 112; y: 408; width: 106; height: 26; radius: 3; color: "#c007070c"; border.color: "#ec1e24"; border.width: 1
            Text { anchors.centerIn: parent; text: modelData.n + " " + modelData.s; color: "#f0eef2"; font.family: h.face; font.pixelSize: (modelData.n + modelData.s).length > 9 ? 11 : 14 } } }
    Text { x: 14; y: 2; text: Qt.formatTime(h.now, "HH:mm"); color: "#ec1e24"; font.family: h.face; font.pixelSize: 70; style: Text.Outline; styleColor: "#3a0004" }
    Rectangle { x: 300; y: 186; width: 146; height: 64; color: "#1e6a3a"; border.color: "#f0f0f0"; border.width: 2; radius: 4
        Text { x: 10; y: 4; text: Qt.formatDate(h.now, "ddd d MMM").toUpperCase(); color: "#ffffff"; font.family: h.face; font.pixelSize: 15 }
        Text { x: 10; y: 24; text: "LOAD " + String(h.d.load || "0").split(" ")[0]; color: "#ffffff"; font.family: h.face; font.pixelSize: 12 }
        Text { x: 10; y: 40; text: "RIDING " + P.uptime(h.d.uptime).toUpperCase(); color: "#ffffff"; font.family: h.face; font.pixelSize: 12 } }
    Timer { interval: 50; running: h.motion; repeat: true; onTriggered: h.t += 0.05 }
}
