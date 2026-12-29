import QtQuick
import "../code/parse.js" as P

// A schoolroom sampler worked in red thread on linen, stretched in a plain wooden frame. The time is stitched across the
// middle in big cross-stitch digits; four rows below are stitched as far as their readings — processor, memory, graphics
// load and video memory used / total (disk and swap without a graphics card) — with a needle and thread still hanging from
// the last stitch, swaying while idle. A border of tiny crosses runs round, and the date, load and uptime are stitched small.
Item {
    id: s
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#1e1e20"
    property color muted: "#6a6864"
    property color accent: "#6e1e28"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Lustria"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: s.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var rows: [ { n: "Processor", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                  { n: "Memory", f: v(d.mem), s: P.bytes(d.memUsed, 1) + " / " + P.bytes(d.memTotal, 0) },
                                  gpu ? { n: "Graphics", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "Disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                  gpu ? { n: "Video memory", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "Swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    // 3x5 cross-stitch digits
    readonly property var font5: ({ "0": "111101101101111", "1": "010110010010111", "2": "111001111100111", "3": "111001111001111", "4": "101101111001001",
                                     "5": "111100111001111", "6": "111100111101111", "7": "111001010010010", "8": "111101111101111", "9": "111101111001111", ":": "000010000010000" })
    readonly property string hhmm: Qt.formatTime(now, "HH:mm")
    onHhmmChanged: cloth.requestPaint()
    onRowsChanged: cloth.requestPaint()

    Rectangle { anchors.fill: parent; color: "#8a6a4a"; radius: 2; border.color: "#5a4028"; border.width: 4 }
    Canvas {
        id: cloth; x: 16; y: 16; width: parent.width - 32; height: parent.height - 32
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, c = 8
            g.fillStyle = "#eee8da"; g.fillRect(0, 0, W, H)
            g.strokeStyle = "rgba(0,0,0,0.05)"; g.lineWidth = 1; for (var x = 0; x < W; x += 4) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, H); g.stroke() } for (var y = 0; y < H; y += 4) { g.beginPath(); g.moveTo(0, y); g.lineTo(W, y); g.stroke() }
            function cross(px, py, col, cc) { cc = cc || c; g.strokeStyle = col; g.lineWidth = cc > 9 ? 2.4 : 1.6; g.beginPath(); g.moveTo(px + 1, py + 1); g.lineTo(px + cc - 1, py + cc - 1); g.moveTo(px + cc - 1, py + 1); g.lineTo(px + 1, py + cc - 1); g.stroke() }
            for (var b = 0; b < W / c - 1; b += 2) { cross(b * c + 4, 4, "#962832"); cross(b * c + 4, H - 12, "#962832") }
            for (var b2 = 2; b2 < H / c - 2; b2 += 2) { cross(4, b2 * c + 4, "#962832"); cross(W - 12, b2 * c + 4, "#962832") }
            var str = s.hhmm, D = 12, x0 = (W - str.length * 4 * D) / 2 + D / 2
            for (var i = 0; i < str.length; i++) { var p = s.font5[str.charAt(i)] || ""
                for (var k = 0; k < 15; k++) if (p.charAt(k) === "1") cross(x0 + i * 4 * D + (k % 3) * D, 22 + Math.floor(k / 3) * D, "#6e1e28", D) }
            for (var r = 0; r < s.rows.length; r++) { var n = Math.round(s.rows[r].f / 100 * 30)
                for (var j = 0; j < 30; j++) { if (j < n) cross(54 + j * c, 166 + r * 52, s.rows[r].f > 85 ? "#6e1e28" : "#2a4a6e")
                    else { g.fillStyle = "rgba(0,0,0,0.12)"; g.fillRect(54 + j * c + 3, 166 + r * 52 + 3, 2, 2) } } }
        }
    }
    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 112; text: Qt.formatDate(s.now, "dddd, the d") + " of " + Qt.formatDate(s.now, "MMMM yyyy"); color: "#6e1e28"; font.family: s.face; font.pixelSize: 15 }
    Repeater { model: s.rows
        Item { x: 70; y: 160 + index * 52; width: 320; height: 18
            Text { text: modelData.n; color: "#1e1e20"; font.family: s.face; font.pixelSize: 13 }
            Text { anchors.right: parent.right; text: modelData.s; color: "#5a5854"; font.family: s.face; font.pixelSize: 12 } } }
    Item {   // the needle
        property real px: 70 + 8 * 30 + 4; x: px; y: 344; width: 2; height: 60
        Rectangle { width: 2; height: 30; color: "#9a9ca0"; rotation: s.motion ? Math.sin(s.t) * 6 : 4; transformOrigin: Item.Top }
        Rectangle { x: -1; y: 0; width: 1.4; height: 50; color: "#962832"; rotation: s.motion ? Math.sin(s.t + 0.6) * 12 : 10; transformOrigin: Item.Top }
    }
    Text { x: 30; y: 398; text: "load " + String(s.d.load || "0").split(" ")[0] + "  ·  " + P.uptime(s.d.uptime) + " at her work"; color: "#6a6864"; font.family: s.face; font.italic: true; font.pixelSize: 12 }
    Timer { interval: 120; running: s.motion; repeat: true; onTriggered: s.t += 0.12 }
}
