import QtQuick
import "../code/parse.js" as P

// A brass instrument the size of a pocket watch, open on a dark sky full of aurora curtains that ripple and drift while
// idle. Its face is ringed with thirty-six small symbols; four needles — processor, memory, graphics load and video memory
// used / total (disk and swap without a graphics card) — swing slowly round to their readings and settle with a little
// tremble. The time and date are engraved on the lid, with the readings, load and uptime listed beside it.
Item {
    id: n
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#e2ecf0"
    property color muted: "#8296aa"
    property color accent: "#5ae6a0"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Spectral"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: n.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var hands: [ { n: "processor", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%", c: "#2a1e14", w: 4, l: 70 },
                                   { n: "memory", f: v(d.mem), s: P.bytes(d.memUsed, 1) + " / " + P.bytes(d.memTotal, 0), c: "#6e2824", w: 3, l: 82 },
                                   gpu ? { n: "graphics", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%", c: "#2a5a74", w: 3, l: 60 } : { n: "disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%", c: "#2a5a74", w: 3, l: 60 },
                                   gpu ? { n: "video memory", f: v(P.vramPct(d)), s: P.vram(d), c: "#5a3a7a", w: 2, l: 88 } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1), c: "#5a3a7a", w: 2, l: 88 } ]
    onTChanged: sky.requestPaint()

    Canvas {
        id: sky; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = n.t
            g.fillStyle = "#08101e"; g.fillRect(0, 0, W, H)
            g.fillStyle = "rgba(255,255,255,0.7)"; for (var s = 0; s < 70; s++) g.fillRect((s * 97) % W, (s * 53) % H, 1.2, 1.2)
            for (var c = 0; c < 3; c++) { var col = c === 1 ? "150,110,220" : "90,230,160"
                for (var x = 0; x < W; x += 3) { var y0 = 30 + c * 40 + Math.sin(x * 0.012 + t * 0.6 + c) * 30 + Math.sin(x * 0.03 - t * 0.4) * 10
                    var gr = g.createLinearGradient(0, y0, 0, y0 + 140); gr.addColorStop(0, "rgba(" + col + ",0)"); gr.addColorStop(0.2, "rgba(" + col + "," + (0.2 + 0.12 * Math.sin(x * 0.05 + t + c)).toFixed(2) + ")"); gr.addColorStop(1, "rgba(" + col + ",0)")
                    g.fillStyle = gr; g.fillRect(x, y0, 3, 140) } }
            g.fillStyle = "#e8eef2"; g.beginPath(); g.moveTo(0, H); g.lineTo(0, 400); g.lineTo(120, 380); g.lineTo(260, 404); g.lineTo(W, 390); g.lineTo(W, H); g.closePath(); g.fill()
        }
    }
    Item {   // the instrument
        x: 20; y: 120; width: 220; height: 220
        Rectangle { anchors.fill: parent; radius: 110; color: "#c8a050"; border.color: "#7a5a24"; border.width: 3 }
        Rectangle { anchors.fill: parent; anchors.margins: 12; radius: 98; color: "#f2eadc" }
        Repeater { model: 36
            Item { x: 110 + 88 * Math.sin(index * Math.PI / 18) - 4; y: 110 - 88 * Math.cos(index * Math.PI / 18) - 4; width: 8; height: 8
                Rectangle { anchors.centerIn: parent; width: [6, 2, 6, 5][index % 4]; height: [2, 6, 6, 5][index % 4]; radius: index % 4 === 3 ? 3 : 0; rotation: index * 10 + (index % 4 === 2 ? 45 : 0); color: "#5a4020" } } }
        Repeater { model: n.hands
            Rectangle { x: 110 - modelData.w / 2; y: 110 - modelData.l; width: modelData.w; height: modelData.l; radius: modelData.w / 2; color: modelData.c; antialiasing: true
                transform: Rotation { origin.x: modelData.w / 2; origin.y: modelData.l; angle: 360 * modelData.f / 100 + (n.motion ? Math.sin(n.t * 3 + index) * 1.2 : 0)
                    Behavior on angle { enabled: n.motion; SpringAnimation { spring: 1.4; damping: 0.12 } } } } }
        Rectangle { x: 100; y: 100; width: 20; height: 20; radius: 10; color: "#7a5a24" }
    }
    Column {
        x: 256; y: 112; spacing: 4
        Text { text: Qt.formatTime(n.now, "HH:mm"); color: "#f0f6f8"; font.family: n.face; font.weight: Font.Medium; font.pixelSize: 54 }
        Text { text: Qt.formatDate(n.now, "dddd d MMMM"); color: "#5ae6a0"; font.family: n.face; font.italic: true; font.pixelSize: 15 }
        Item { width: 1; height: 8 }
        Repeater { model: n.hands
            Row { spacing: 6
                Rectangle { width: 10; height: 3; color: modelData.c === "#2a1e14" ? "#c8a050" : modelData.c; anchors.verticalCenter: parent.verticalCenter }
                Text { text: modelData.n + "  " + modelData.s; color: "#c8d6e0"; font.family: n.face; font.pixelSize: 13 } } }
        Item { width: 1; height: 4 }
        Text { text: "load " + String(n.d.load || "0").split(" ")[0] + "  ·  north " + P.uptime(n.d.uptime); color: "#8296aa"; font.family: n.face; font.italic: true; font.pixelSize: 13 }
    }
    Timer { interval: 70; running: n.motion; repeat: true; onTriggered: n.t += 0.07 }
}
