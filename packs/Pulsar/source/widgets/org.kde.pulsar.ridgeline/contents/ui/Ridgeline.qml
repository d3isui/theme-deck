import QtQuick
import "../code/parse.js" as P

// A cold monochrome oscilloscope on black: a fine graticule, one bright trace of the processor scrolling right to left as a
// new sample arrives every few seconds, a dimmer dashed trace for memory beneath it, and a phosphor dot riding the leading
// edge that pulses while idle. Underneath, in small plain type: the time, date, and processor, memory, graphics load and
// video memory used / total (disk and swap without a graphics card), load and uptime.
Item {
    id: r
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#ecece8"
    property color muted: "#82827e"
    property color accent: "#ecece8"
    property color link; property color neutral; property color negative; property color positive
    property string face: "IBM Plex Sans Condensed"
    property date now: new Date()
    property var hist: []
    implicitWidth: 460
    implicitHeight: 440
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    property real ph: 0
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true
        onTriggered: { r.now = new Date(); var h = r.hist.slice()
            if (h.length === 0) for (var k = 0; k < 59; k++) h.push([r.v(r.d.cpu) * (0.6 + 0.8 * Math.random()), r.v(r.d.mem)])
            h.push([r.v(r.d.cpu), r.v(r.d.mem)]); while (h.length > 60) h.shift(); r.hist = h; scope.requestPaint() } }
    Timer { interval: 60; running: r.motion; repeat: true; onTriggered: r.ph += 0.12 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var rows: [ ["CPU", Math.round(v(d.cpu)) + "%"], ["MEM", P.bytes(d.memUsed, 1) + " / " + P.bytes(d.memTotal, 0)],
                                  gpu ? ["GPU", Math.round(v(d.gpu)) + "%"] : ["DISK", Math.round(v(d.disk)) + "%"], gpu ? ["VRAM", P.vram(d)] : ["SWAP", P.bytes(d.swapUsed, 1)],
                                  ["LOAD", String(d.load || "0").split(" ")[0]], ["UP", P.uptime(d.uptime)] ]

    Rectangle { anchors.fill: parent; color: "#060606" }
    Rectangle { x: 40; y: 26; width: 380; height: 290; radius: 10; color: "#0b0b0b"; border.color: "#2a2a28"; border.width: 2 }
    Canvas {
        id: scope; x: 50; y: 36; width: 360; height: 270
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height
            g.strokeStyle = "rgba(236,236,232,0.10)"; g.lineWidth = 1
            for (var gx = 0; gx <= 10; gx++) { g.beginPath(); g.moveTo(gx * W / 10, 0); g.lineTo(gx * W / 10, H); g.stroke() }
            for (var gy = 0; gy <= 8; gy++) { g.beginPath(); g.moveTo(0, gy * H / 8); g.lineTo(W, gy * H / 8); g.stroke() }
            g.strokeStyle = "rgba(236,236,232,0.22)"; g.beginPath(); g.moveTo(W / 2, 0); g.lineTo(W / 2, H); g.moveTo(0, H / 2); g.lineTo(W, H / 2); g.stroke()
            var n = r.hist.length; if (n < 2) return
            g.strokeStyle = "rgba(236,236,232,0.45)"; g.lineWidth = 1; g.setLineDash([4, 4]); g.beginPath()
            for (var i = 0; i < n; i++) { var x = W - (n - 1 - i) * W / 59, y = H - 8 - r.hist[i][1] / 100 * (H - 16); if (i) g.lineTo(x, y); else g.moveTo(x, y) } g.stroke(); g.setLineDash([])
            g.strokeStyle = "rgba(236,236,232,0.25)"; g.lineWidth = 5; g.beginPath()
            for (var j = 0; j < n; j++) { var x2 = W - (n - 1 - j) * W / 59, y2 = H - 8 - r.hist[j][0] / 100 * (H - 16); if (j) g.lineTo(x2, y2); else g.moveTo(x2, y2) } g.stroke()
            g.strokeStyle = "#ecece8"; g.lineWidth = 1.4; g.stroke()
        }
    }
    Rectangle { x: 50 + 360 - 5; y: 36 + 270 - 8 - r.v(r.d.cpu) / 100 * 254 - 5; width: 10; height: 10; radius: 5; color: "#ffffff"; opacity: r.motion ? 0.55 + 0.45 * Math.sin(r.ph) : 1 }
    Text { x: 56; y: 40; text: "CPU ——   MEM - - -"; color: "#82827e"; font.family: r.face; font.pixelSize: 10; font.letterSpacing: 2 }
    Text { x: 40; y: 330; text: Qt.formatTime(r.now, "HH:mm"); color: "#ecece8"; font.family: r.face; font.pixelSize: 40; font.letterSpacing: 4 }
    Text { x: 42; y: 378; text: Qt.formatDate(r.now, "dd.MM.yyyy  dddd").toUpperCase(); color: "#82827e"; font.family: r.face; font.pixelSize: 11; font.letterSpacing: 3 }
    Grid { x: 228; y: 334; columns: 2; rowSpacing: 3; columnSpacing: 10
        Repeater { model: r.rows
            Row { spacing: 6; width: 96
                Text { text: modelData[0]; color: "#82827e"; font.family: r.face; font.pixelSize: 10; font.letterSpacing: 2; width: 34 }
                Text { text: modelData[1]; color: "#ecece8"; font.family: r.face; font.pixelSize: modelData[1].length > 9 ? 9 : 11 } } } }
}
