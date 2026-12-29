import QtQuick
import "../code/parse.js" as P

// A washed-out evening sky over a quiet suburb, crossed by utility poles and power lines running off into the distance.
// Four of the lines hum: each one trembles with a standing wave whose height and speed follow its reading — processor,
// memory, graphics load and video memory used / total (disk and swap without a graphics card) — and a red signal lamp on
// the nearest pole blinks while idle. Below, a lone CRT in a dark room shows the time in pale phosphor through scanlines and
// a drifting band of static, with the date, load and uptime.
Item {
    id: wh
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#dee2e0"
    property color muted: "#808486"
    property color accent: "#c81e28"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Syne Mono"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: wh.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var lines: [ { n: "cpu", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                   { n: "mem", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                   gpu ? { n: "gpu", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                   gpu ? { n: "vram", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onTChanged: sky.requestPaint()

    Canvas {
        id: sky; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = wh.t
            var gr = g.createLinearGradient(0, 0, 0, 260); gr.addColorStop(0, "#9a9c9e"); gr.addColorStop(0.7, "#d8d6d0"); gr.addColorStop(1, "#c8b8b0"); g.fillStyle = gr; g.fillRect(0, 0, W, 260)
            g.fillStyle = "#2a2a2c"; for (var r = 0; r < 9; r++) { var rx = r * 54 - 10, rh = 20 + (r * 13) % 24; g.fillRect(rx, 236 - rh, 46, rh + 24); g.beginPath(); g.moveTo(rx - 4, 236 - rh); g.lineTo(rx + 23, 236 - rh - 14); g.lineTo(rx + 50, 236 - rh); g.fill() }
            var poles = [[70, 30, 6], [250, 80, 4], [360, 110, 3], [420, 126, 2]]
            g.fillStyle = "#1a1a1c"
            for (var p = 0; p < poles.length; p++) { var px = poles[p][0], top = poles[p][1], pw = poles[p][2]; g.fillRect(px, top, pw, 260 - top); g.fillRect(px - pw * 5, top + 8, pw * 11, pw * 0.8); g.fillRect(px - pw * 4, top + 8 + pw * 4, pw * 9, pw * 0.7) }
            g.strokeStyle = "rgba(20,20,22,0.55)"; g.lineWidth = 0.8
            for (var b = 0; b < 3; b++) { g.beginPath(); g.moveTo(0, 60 + b * 10); g.quadraticCurveTo(150, 90 + b * 10, 250, 90 + b * 6); g.quadraticCurveTo(320, 104, 420, 134 + b * 2); g.stroke() }
            for (var k = 0; k < 4; k++) { var f = wh.lines[k].f / 100, y0 = 38 + k * 8, amp = 1 + f * 10, sp = 2 + f * 10, x0 = 70 - 30, x1 = 420
                g.strokeStyle = k === 0 ? "#c81e28" : "#141416"; g.lineWidth = 1.6 - k * 0.15; g.beginPath()
                for (var x = 0; x <= W; x += 4) { var u = x / W, base = y0 + 80 * u * (1 - u) * 1.2 + u * 60, wob = (wh.motion ? Math.sin(t * sp) : 0.6) * amp * Math.sin(Math.PI * u * 3)
                    if (x === 0) g.moveTo(x, base + wob); else g.lineTo(x, base + wob) }
                g.stroke() }
            var blink = !wh.motion || Math.sin(t * 2.4) > 0; if (blink) { g.fillStyle = "#e8323c"; g.beginPath(); g.arc(73, 28, 4, 0, Math.PI * 2); g.fill(); g.fillStyle = "rgba(232,50,60,0.25)"; g.beginPath(); g.arc(73, 28, 11, 0, Math.PI * 2); g.fill() }
            g.fillStyle = "#0c0c0e"; g.fillRect(0, 260, W, H - 260)
            g.strokeStyle = "#2c2c30"; g.lineWidth = 3; for (var c = 0; c < 5; c++) { g.beginPath(); g.moveTo(0, 300 + c * 22); g.bezierCurveTo(120, 280 + c * 30, 180, 440, 260 + c * 30, 400 - c * 8); g.stroke() }
        }
    }
    Rectangle { x: 280; y: 148; width: 166; height: 104; color: "#e6e4de"; opacity: 0.9; border.color: "#141416"; border.width: 1 }
    Column { x: 290; y: 156; spacing: 6
        Repeater { model: wh.lines
            Row { spacing: 8
                Rectangle { width: 10; height: 2; y: 7; color: index === 0 ? "#c81e28" : "#141416" }
                Text { text: modelData.n; color: "#141416"; font.family: wh.face; font.pixelSize: 13; width: 40 }
                Text { text: modelData.s; color: "#141416"; font.family: wh.face; font.pixelSize: 13 } } } }
    Rectangle {   // the CRT
        x: 272; y: 280; width: 176; height: 146; radius: 10; color: "#3a3a3e"; border.color: "#1a1a1c"; border.width: 3
        Rectangle { id: scr; x: 12; y: 10; width: 152; height: 106; radius: 14; color: "#0a1210"; clip: true
            Text { anchors.horizontalCenter: parent.horizontalCenter; y: 6; text: Qt.formatTime(wh.now, "HH:mm"); color: "#c8e6dc"; font.family: wh.face; font.pixelSize: 40 }
            Text { anchors.horizontalCenter: parent.horizontalCenter; y: 54; text: Qt.formatDate(wh.now, "ddd dd.MM.yy").toLowerCase(); color: "#a0c4b8"; font.family: wh.face; font.pixelSize: 13 }
            Text { anchors.horizontalCenter: parent.horizontalCenter; y: 74; text: "load " + String(wh.d.load || "0").split(" ")[0] + " · up " + P.uptime(wh.d.uptime); color: "#78a094"; font.family: wh.face; font.pixelSize: 11 }
            Repeater { model: 35; Rectangle { y: index * 3; width: scr.width; height: 1; color: "#000000"; opacity: 0.35 } }
            Rectangle { y: wh.motion ? (wh.t * 30) % (scr.height + 30) - 30 : 40; width: scr.width; height: 14; color: "#c8e6dc"; opacity: 0.08 }
            Rectangle { anchors.fill: parent; radius: 14; color: "transparent"; border.color: "#000000"; border.width: 6; opacity: 0.5 } }
        Rectangle { x: 150; y: 124; width: 8; height: 8; radius: 4; color: "#c81e28" }
        Repeater { model: 5; Rectangle { x: 16 + index * 8; y: 126; width: 4; height: 4; color: "#2a2a2e" } } }
    Text { x: 14; y: 288; text: "line live"; color: "#808486"; font.family: wh.face; font.pixelSize: 13; opacity: wh.motion ? 0.4 + 0.4 * Math.abs(Math.sin(wh.t * 0.7)) : 0.7 }
    Timer { interval: 60; running: wh.motion; repeat: true; onTriggered: wh.t += 0.06 }
}
