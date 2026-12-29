import QtQuick
import "../code/parse.js" as P

// A ferris wheel on a seaside boardwalk turning slowly while idle against a candy-blue sky, its rim bulbs chasing. Four of
// its gondolas are painted in candy colours — processor, memory, graphics load and video memory used / total (disk and swap
// without a graphics card) — and each lights up as full as its reading. Boardwalk planks run along the bottom and a pink
// carnival sign shows the time and date, with load and uptime.
Item {
    id: w
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#321a28"
    property color muted: "#826474"
    property color accent: "#dc3c82"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Lobster"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: w.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var cars: [ { n: "cpu", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%", c: "#f46eaa" },
                                  { n: "memory", f: v(d.mem), s: P.bytes(d.memUsed, 1), c: "#5ad2b4" },
                                  gpu ? { n: "gpu", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%", c: "#fadc46" } : { n: "disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%", c: "#fadc46" },
                                  gpu ? { n: "vram", f: v(P.vramPct(d)), s: P.vram(d), c: "#5a96f0" } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1), c: "#5a96f0" } ]
    onTChanged: wheel.requestPaint()

    Canvas {
        id: wheel; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = w.t, cx = 290, cy = 180, R = 130, rot = t * 0.12
            var sky = g.createLinearGradient(0, 0, 0, H); sky.addColorStop(0, "#8cc8ec"); sky.addColorStop(1, "#fce0ec"); g.fillStyle = sky; g.fillRect(0, 0, W, H)
            g.fillStyle = "#6eb4d8"; g.fillRect(0, 330, W, 20)
            g.strokeStyle = "#f4f0f4"; g.lineWidth = 6; g.beginPath(); g.moveTo(cx - 70, 360); g.lineTo(cx, cy); g.lineTo(cx + 70, 360); g.stroke()
            g.strokeStyle = "#dc3c82"; g.lineWidth = 4; g.beginPath(); g.arc(cx, cy, R, 0, Math.PI * 2); g.stroke()
            g.lineWidth = 1.4; g.strokeStyle = "#f4f0f4"; for (var s = 0; s < 16; s++) { var a = rot + s * Math.PI / 8; g.beginPath(); g.moveTo(cx, cy); g.lineTo(cx + Math.cos(a) * R, cy + Math.sin(a) * R); g.stroke() }
            for (var b = 0; b < 32; b++) { var ab = rot + b * Math.PI / 16; g.fillStyle = (b + Math.floor(t * 4)) % 3 === 0 ? "#fff8c8" : "#fadc46"; g.beginPath(); g.arc(cx + Math.cos(ab) * R, cy + Math.sin(ab) * R, 3, 0, Math.PI * 2); g.fill() }
            for (var c = 0; c < 8; c++) { var ac = rot + c * Math.PI / 4, gx = cx + Math.cos(ac) * R, gy = cy + Math.sin(ac) * R, car = c % 2 === 0 ? w.cars[c / 2] : null
                g.strokeStyle = "#f4f0f4"; g.lineWidth = 2; g.beginPath(); g.moveTo(gx, gy); g.lineTo(gx, gy + 10); g.stroke()
                g.fillStyle = car ? "#ffffff" : "#e8d8e0"; g.fillRect(gx - 16, gy + 10, 32, 24)
                if (car) { var fh = 24 * Math.max(0.08, car.f / 100); g.fillStyle = car.c; g.fillRect(gx - 16, gy + 34 - fh, 32, fh) }
                g.strokeStyle = "#dc3c82"; g.lineWidth = 1.4; g.strokeRect(gx - 16, gy + 10, 32, 24) }
            g.fillStyle = "#fadc46"; g.beginPath(); g.arc(cx, cy, 10, 0, Math.PI * 2); g.fill()
            g.fillStyle = "#c4a06e"; g.fillRect(0, 360, W, H - 360); g.strokeStyle = "rgba(90,60,30,0.4)"; g.lineWidth = 1; for (var p = 0; p < W; p += 18) { g.beginPath(); g.moveTo(p, 360); g.lineTo(p, H); g.stroke() }
        }
    }
    Rectangle {   // sign
        x: 14; y: 14; width: 150; height: 130; radius: 14; color: "#f46eaa"; border.color: "#fadc46"; border.width: 4
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 6; text: Qt.formatTime(w.now, "h:mm"); color: "#fffaf0"; font.family: w.face; font.pixelSize: 50; style: Text.Raised; styleColor: "#a02a62" }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 66; text: Qt.formatDate(w.now, "dddd"); color: "#fffaf0"; font.family: w.face; font.pixelSize: 17 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 88; text: Qt.formatDate(w.now, "MMMM d"); color: "#fffaf0"; font.family: w.face; font.pixelSize: 17 }
    }
    Column { x: 18; y: 160; spacing: 4
        Repeater { model: w.cars
            Row { spacing: 6
                Rectangle { width: 14; height: 14; radius: 7; color: modelData.c; border.color: "#dc3c82" }
                Text { text: modelData.n + "  " + modelData.s; color: "#321a28"; font.family: w.face; font.pixelSize: 15 } } }
        Item { width: 1; height: 6 }
        Text { text: "load " + String(w.d.load || "0").split(" ")[0]; color: "#826474"; font.family: w.face; font.pixelSize: 14 }
        Text { text: "open " + P.uptime(w.d.uptime); color: "#826474"; font.family: w.face; font.pixelSize: 14 }
    }
    Timer { interval: 70; running: w.motion; repeat: true; onTriggered: w.t += 0.07 }
}
