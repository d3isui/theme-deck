import QtQuick
import "../code/parse.js" as P

// A smoky café at night: a ceiling fan turns slowly overhead while idle, smoke drifts, and through a Moorish arch a
// searchlight sweeps over a foggy airfield where a propeller plane's beacon blinks. On the wall hangs a departures board
// with clacking letters: the time and date at the top, then a line each for processor, memory, graphics load and video
// memory used / total (disk and swap without a graphics card) with a status, plus load and uptime.
Item {
    id: c
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#eae4d8"
    property color muted: "#928c80"
    property color accent: "#e8be6e"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Satisfy"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: c.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var rows: [ { n: "Processor", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                  { n: "Memory", f: v(d.mem), s: P.bytes(d.memUsed, 1) + " / " + P.bytes(d.memTotal, 0) },
                                  gpu ? { n: "Graphics", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "Disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                  gpu ? { n: "Video memory", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "Swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    function status(f) { return f > 85 ? "DELAYED" : (f > 50 ? "BOARDING" : "ON TIME") }
    onTChanged: room.requestPaint()

    Canvas {
        id: room; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = c.t
            g.fillStyle = "#2a2622"; g.fillRect(0, 0, W, H)
            var ax = 300, aw = 140
            g.fillStyle = "#4a4640"; g.beginPath(); g.moveTo(ax, 330); g.lineTo(ax, 150); g.quadraticCurveTo(ax, 80, ax + aw / 2, 60); g.quadraticCurveTo(ax + aw, 80, ax + aw, 150); g.lineTo(ax + aw, 330); g.closePath(); g.fill()
            g.save(); g.clip()
            g.fillStyle = "#6a6c70"; g.fillRect(ax, 60, aw, 270)
            var sa = Math.sin(t * 0.4) * 0.6; g.fillStyle = "rgba(240,240,230,0.25)"; g.beginPath(); g.moveTo(ax + aw / 2, 300); g.lineTo(ax + aw / 2 + Math.sin(sa - 0.12) * 300, 300 - Math.cos(sa - 0.12) * 300); g.lineTo(ax + aw / 2 + Math.sin(sa + 0.12) * 300, 300 - Math.cos(sa + 0.12) * 300); g.closePath(); g.fill()
            g.fillStyle = "#2a2a2c"; g.fillRect(ax + 20, 270, 100, 8); g.fillRect(ax + 62, 256, 16, 16); g.fillRect(ax + 50, 266, 40, 3)
            if (Math.floor(t * 1.5) % 2 === 0) { g.fillStyle = "#ff5040"; g.beginPath(); g.arc(ax + 70, 254, 3, 0, Math.PI * 2); g.fill() }
            g.fillStyle = "rgba(220,220,214,0.25)"; for (var f = 0; f < 5; f++) g.fillRect(ax, 250 + f * 16 + Math.sin(t + f) * 4, aw, 10)
            g.restore()
            g.strokeStyle = "#c8c2b4"; g.lineWidth = 3; g.beginPath(); g.moveTo(ax, 330); g.lineTo(ax, 150); g.quadraticCurveTo(ax, 80, ax + aw / 2, 60); g.quadraticCurveTo(ax + aw, 80, ax + aw, 150); g.lineTo(ax + aw, 330); g.stroke()
            g.fillStyle = "rgba(210,206,196,0.08)"; for (var s = 0; s < 6; s++) { var ph = (t * 0.05 + s * 0.17) % 1; g.beginPath(); g.arc(80 + s * 40 + Math.sin(t * 0.5 + s) * 20, 330 - ph * 300, 30 + ph * 30, 0, Math.PI * 2); g.fill() }
            g.save(); g.translate(150, 26); g.scale(1, 0.25); g.rotate(t * 0.8); g.fillStyle = "#18140f"
            for (var b = 0; b < 4; b++) { g.rotate(Math.PI / 2); g.fillRect(0, -7, 90, 14) } g.restore()
            g.fillStyle = "#18140f"; g.fillRect(146, 0, 8, 24); g.beginPath(); g.arc(150, 26, 8, 0, Math.PI * 2); g.fill()
        }
    }
    Rectangle {   // departures board
        x: 14; y: 58; width: 276; height: 280; radius: 4; color: "#121210"; border.color: "#6a5a3c"; border.width: 3
        Text { x: 14; y: 0; text: Qt.formatTime(c.now, "h:mm"); color: "#e8be6e"; font.family: c.face; font.pixelSize: 54 }
        Text { x: 130; y: 14; text: Qt.formatDate(c.now, "dddd"); color: "#c8c2b4"; font.family: c.face; font.pixelSize: 18 }
        Text { x: 130; y: 36; text: Qt.formatDate(c.now, "d MMMM"); color: "#c8c2b4"; font.family: c.face; font.pixelSize: 16 }
        Rectangle { x: 10; y: 66; width: 256; height: 1; color: "#6a5a3c" }
        Column { x: 12; y: 74; spacing: 6
            Repeater { model: c.rows
                Rectangle { width: 252; height: 40; radius: 2; color: "#1e1c18"
                    Text { x: 8; y: 0; text: modelData.n; color: "#eae4d8"; font.family: c.face; font.pixelSize: 18 }
                    Text { x: 8; y: 20; text: modelData.s; color: "#928c80"; font.family: c.face; font.pixelSize: 13 }
                    Rectangle { anchors.right: parent.right; anchors.rightMargin: 6; anchors.verticalCenter: parent.verticalCenter; width: 84; height: 22; radius: 2; color: "#2a261e"
                        Text { anchors.centerIn: parent; text: c.status(modelData.f); color: modelData.f > 85 ? "#e85a46" : "#e8be6e"; font.family: c.face; font.pixelSize: 14 } } } } }
    }
    Text { x: 18; y: 350; text: "load " + String(c.d.load || "0").split(" ")[0]; color: "#c8c2b4"; font.family: c.face; font.pixelSize: 20 }
    Text { x: 18; y: 378; text: "waiting " + P.uptime(c.d.uptime); color: "#c8c2b4"; font.family: c.face; font.pixelSize: 20 }
    Rectangle { x: 0; y: 410; width: parent.width; height: 30; color: "#1a1612" }
    Timer { interval: 70; running: c.motion; repeat: true; onTriggered: c.t += 0.07 }
}
