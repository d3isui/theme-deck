import QtQuick
import "../code/parse.js" as P

// Through a cab's windshield at night: wet glass, neon signs blurred into smears of magenta, red and teal, steam rising
// from a manhole while idle and the wiper sweeping across every few seconds. On the dash sits the fare meter: red digits
// for the time, and fare-style rows for processor, memory, graphics load and video memory used / total (disk and swap
// without a graphics card), plus load and hours on shift.
Item {
    id: m
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#ece6e2"
    property color muted: "#968c96"
    property color accent: "#f4c41e"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Unica One"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: m.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var fares: [ { n: "CPU", s: Math.round(v(d.cpu)) + "%", f: v(d.cpu) },
                                   { n: "MEMORY", s: P.bytes(d.memUsed, 1) + " / " + P.bytes(d.memTotal, 0), f: v(d.mem) },
                                   gpu ? { n: "GPU", s: Math.round(v(d.gpu)) + "%", f: v(d.gpu) } : { n: "DISK", s: Math.round(v(d.disk)) + "%", f: v(d.disk) },
                                   gpu ? { n: "VRAM", s: P.vram(d), f: v(P.vramPct(d)) } : { n: "SWAP", s: P.bytes(d.swapUsed, 1), f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0 } ]
    readonly property real wipe: motion ? Math.max(0, Math.sin(((t % 6) / 6) * Math.PI * 2 - 1.2)) : 0
    onTChanged: glass.requestPaint()

    Canvas {
        id: glass; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = m.t
            g.fillStyle = "#0c0a10"; g.fillRect(0, 0, W, H)
            g.fillStyle = "#16131c"; for (var b = 0; b < 7; b++) g.fillRect(b * 70 - 10, 40 + (b % 3) * 30, 60, 200)
            var signs = [[60, 80, "230,50,140"], [180, 60, "230,40,40"], [300, 100, "50,200,200"], [390, 70, "244,196,30"], [120, 160, "230,50,140"], [340, 180, "230,40,40"]]
            for (var s = 0; s < signs.length; s++) { var sg = signs[s], fl = 0.55 + 0.45 * Math.sin(t * (1 + s * 0.3) + s)
                var gr = g.createRadialGradient(sg[0], sg[1], 2, sg[0], sg[1], 60); gr.addColorStop(0, "rgba(" + sg[2] + "," + (0.8 * fl).toFixed(2) + ")"); gr.addColorStop(1, "rgba(" + sg[2] + ",0)")
                g.fillStyle = gr; g.fillRect(sg[0] - 60, sg[1] - 60, 120, 120)
                g.fillStyle = "rgba(" + sg[2] + "," + (0.35 * fl).toFixed(2) + ")"; g.fillRect(sg[0] - 3, sg[1], 6, 180 - sg[1] * 0.4) }
            for (var st = 0; st < 5; st++) { var ph = ((t * 0.3 + st * 0.2) % 1); g.fillStyle = "rgba(200,200,210," + (0.25 * (1 - ph)).toFixed(2) + ")"; g.beginPath(); g.arc(230 + Math.sin(t + st) * 14, 250 - ph * 120, 20 + ph * 40, 0, Math.PI * 2); g.fill() }
            g.fillStyle = "rgba(220,230,255,0.25)"; for (var d = 0; d < 50; d++) { var dx = (d * 89) % W, dy = (d * 53) % 260; g.beginPath(); g.arc(dx, dy, 1.4 + (d % 3) * 0.6, 0, Math.PI * 2); g.fill() }
            var ang = -Math.PI * 0.95 + m.wipe * Math.PI * 0.9
            g.strokeStyle = "#060508"; g.lineWidth = 5; g.beginPath(); g.moveTo(W * 0.4, 290); g.lineTo(W * 0.4 + Math.cos(ang) * 300, 290 + Math.sin(ang) * 300); g.stroke()
            g.fillStyle = "#08070a"; g.fillRect(0, 280, W, H - 280)
        }
    }
    Rectangle {   // the fare meter
        x: 20; y: 268; width: parent.width - 40; height: 160; radius: 6; color: "#24222a"; border.color: "#3a3842"; border.width: 2
        Rectangle { x: 12; y: 12; width: 170; height: 64; radius: 3; color: "#160404"
            Text { anchors.centerIn: parent; text: Qt.formatTime(m.now, "HH:mm"); color: "#ff3a2a"; font.family: m.face; font.pixelSize: 56; style: Text.Outline; styleColor: "#5a0a06" } }
        Text { x: 14; y: 84; text: Qt.formatDate(m.now, "ddd MMM d").toUpperCase(); color: "#f4c41e"; font.family: m.face; font.pixelSize: 20 }
        Text { x: 14; y: 108; text: "LOAD " + String(m.d.load || "0").split(" ")[0]; color: "#968c96"; font.family: m.face; font.pixelSize: 16 }
        Text { x: 14; y: 128; text: "ON SHIFT " + P.uptime(m.d.uptime).toUpperCase(); color: "#968c96"; font.family: m.face; font.pixelSize: 16 }
        Column { x: 196; y: 12; spacing: 5
            Repeater { model: m.fares
                Rectangle { width: 210; height: 30; radius: 2; color: "#100e12"
                    Text { x: 8; anchors.verticalCenter: parent.verticalCenter; text: modelData.n; color: "#f4c41e"; font.family: m.face; font.pixelSize: 16 }
                    Text { anchors.right: parent.right; anchors.rightMargin: 8; anchors.verticalCenter: parent.verticalCenter; text: modelData.s; color: modelData.f > 85 ? "#ff3a2a" : "#ff8c7a"; font.family: m.face; font.pixelSize: modelData.s.length > 10 ? 14 : 18 } } } }
    }
    Timer { interval: 60; running: m.motion; repeat: true; onTriggered: m.t += 0.06 }
}
