import QtQuick
import "../code/parse.js" as P

// A great rough-hewn stone goblet in a dark hall, burning with blue-white fire that dances while idle and flares higher as
// the processor works. Every so often the flame turns red and spits out a scrap of parchment. Four singed parchment slips
// lie around it — processor, memory, graphics load and video memory used / total (disk and swap without a graphics card) —
// and a fifth, larger slip carries the time, date, load and uptime.
Item {
    id: gb
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#e2e8f4"
    property color muted: "#828ca0"
    property color accent: "#4696ff"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Kalnia"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: gb.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var slips: [ { n: "Processor", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%", x: 16, y: 250, r: -6 },
                                   { n: "Memory", f: v(d.mem), s: P.bytes(d.memUsed, 1), x: 112, y: 318, r: 4 },
                                   gpu ? { n: "Graphics", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%", x: 250, y: 318, r: -3 } : { n: "Disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%", x: 250, y: 318, r: -3 },
                                   gpu ? { n: "Video mem.", f: v(P.vramPct(d)), s: P.vram(d), x: 344, y: 250, r: 6 } : { n: "Swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1), x: 344, y: 250, r: 6 } ]
    readonly property bool red: motion && (t % 12) < 0.8
    onTChanged: fire.requestPaint()

    Rectangle { anchors.fill: parent; radius: 4; gradient: Gradient { GradientStop { position: 0; color: "#0c0e16" } GradientStop { position: 1; color: "#22242e" } } }
    Canvas {
        id: fire; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, t = gb.t, cx = W / 2, h = 70 + gb.v(gb.d.cpu) * 0.8
            var glow = g.createRadialGradient(cx, 120, 10, cx, 120, 190); glow.addColorStop(0, gb.red ? "rgba(255,80,60,0.45)" : "rgba(70,150,255,0.4)"); glow.addColorStop(1, "rgba(0,0,0,0)"); g.fillStyle = glow; g.fillRect(0, 0, W, 300)
            for (var k = 0; k < 7; k++) { var fx = cx - 36 + k * 12, fh = h * (0.6 + 0.4 * Math.abs(Math.sin(t * (2 + k * 0.3) + k))), sw = Math.sin(t * 3 + k) * 8
                g.fillStyle = gb.red ? "rgba(255,90,60,0.8)" : "rgba(70,150,255,0.75)"; g.beginPath(); g.moveTo(fx - 10, 196); g.quadraticCurveTo(fx - 12 + sw, 196 - fh * 0.5, fx + sw, 196 - fh); g.quadraticCurveTo(fx + 12 + sw, 196 - fh * 0.5, fx + 10, 196); g.closePath(); g.fill()
                g.fillStyle = "rgba(220,238,255,0.8)"; g.beginPath(); g.moveTo(fx - 4, 196); g.quadraticCurveTo(fx - 4 + sw * 0.5, 196 - fh * 0.3, fx + sw * 0.6, 196 - fh * 0.55); g.quadraticCurveTo(fx + 4 + sw * 0.5, 196 - fh * 0.3, fx + 4, 196); g.closePath(); g.fill() }
            g.fillStyle = "#6e6e76"; g.beginPath(); g.moveTo(cx - 60, 190); g.lineTo(cx + 60, 190); g.quadraticCurveTo(cx + 52, 236, cx + 14, 246); g.lineTo(cx + 12, 280); g.lineTo(cx + 40, 296); g.lineTo(cx - 40, 296); g.lineTo(cx - 12, 280); g.lineTo(cx - 14, 246); g.quadraticCurveTo(cx - 52, 236, cx - 60, 190); g.closePath(); g.fill()
            g.fillStyle = "rgba(0,0,0,0.25)"; for (var s = 0; s < 14; s++) g.fillRect(cx - 50 + (s * 23) % 100, 198 + (s * 13) % 40, 6, 3)
        }
    }
    Rectangle {   // the big slip
        x: 18; y: 18; width: 160; height: 100; color: "#ecdeba"; rotation: -4; border.color: "#b49660"
        Text { x: 10; y: 2; text: Qt.formatTime(gb.now, "HH:mm"); color: "#2a2016"; font.family: gb.face; font.weight: Font.DemiBold; font.pixelSize: 44 }
        Text { x: 10; y: 54; text: Qt.formatDate(gb.now, "dddd d MMMM"); color: "#5a4630"; font.family: gb.face; font.pixelSize: 13 }
        Text { x: 10; y: 74; text: "load " + String(gb.d.load || "0").split(" ")[0] + " · " + P.uptime(gb.d.uptime); color: "#7a6448"; font.family: gb.face; font.pixelSize: 12 }
    }
    Repeater { model: gb.slips
        Rectangle { x: modelData.x; y: modelData.y; width: 100; height: 74; color: "#ecdeba"; rotation: modelData.r; border.color: "#b49660"
            Rectangle { anchors.right: parent.right; anchors.bottom: parent.bottom; width: 18; height: 14; color: "#2a1e14"; opacity: 0.5; rotation: 30 }
            Text { x: 8; y: 4; text: modelData.n; color: "#5a4630"; font.family: gb.face; font.pixelSize: 13 }
            Text { x: 8; y: 24; text: modelData.s; color: modelData.f > 85 ? "#962818" : "#2a2016"; font.family: gb.face; font.weight: Font.DemiBold; font.pixelSize: modelData.s.length > 7 ? 14 : 22 }
            Rectangle { x: 8; y: 60; width: 84 * modelData.f / 100; height: 3; color: "#4696ff" } } }
    Timer { interval: 60; running: gb.motion; repeat: true; onTriggered: gb.t += 0.06 }
}
