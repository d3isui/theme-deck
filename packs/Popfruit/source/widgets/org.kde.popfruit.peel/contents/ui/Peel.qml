import QtQuick
import "../code/parse.js" as P

// A pop-art silkscreen grid on a white gallery wall: four square prints of the same simple pear, each pulled in a different
// loud colour pair and printed slightly off-register. Each print's colour is squeegeed up from the bottom as far as its
// reading — processor, memory, graphics load and video memory used / total (disk and swap without a graphics card) — and
// while idle the black key layer slides a few pixels in and out like a silkscreen pass. The time and date are signed below.
Item {
    id: b
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#0e0e0e"
    property color muted: "#6e6e6a"
    property color accent: "#c89600"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Urbanist"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: b.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var quarters: [ { n: "processor", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                      { n: "memory", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                      gpu ? { n: "graphics", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                      gpu ? { n: "video mem.", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    readonly property var inks: [ ["#fad632", "#e6428c"], ["#3cc8dc", "#fa8c28"], ["#e6428c", "#64c850"], ["#fa8c28", "#3c64dc"] ]
    onTChanged: prints.requestPaint()
    onQuartersChanged: prints.requestPaint()

    Rectangle { anchors.fill: parent; color: "#fdfdfb"; border.color: "#e4e4e0" }
    Canvas {
        id: prints; x: 20; y: 14; width: 420; height: 316
        onPaint: {
            var g = getContext("2d"); g.reset(); var off = b.motion ? Math.sin(b.t * 0.8) * 3 : 2, S = 150
            function pear(px, py, dx) { g.beginPath(); g.moveTo(px + 75 + dx, py + 30); g.bezierCurveTo(px + 100 + dx, py + 30, px + 98 + dx, py + 66, px + 108 + dx, py + 86)
                g.bezierCurveTo(px + 124 + dx, py + 116, px + 104 + dx, py + 140, px + 75 + dx, py + 140); g.bezierCurveTo(px + 46 + dx, py + 140, px + 26 + dx, py + 116, px + 42 + dx, py + 86)
                g.bezierCurveTo(px + 52 + dx, py + 66, px + 50 + dx, py + 30, px + 75 + dx, py + 30); g.closePath() }
            for (var q = 0; q < 4; q++) { var px = 50 + (q % 2) * (S + 20), py = (q > 1 ? S + 12 : 0), f = b.quarters[q].f / 100, ink = b.inks[q]
                g.fillStyle = "#f2f2ee"; g.fillRect(px, py, S, S)
                g.fillStyle = ink[1]; g.fillRect(px, py + S * (1 - Math.max(0.04, f)), S, S * Math.max(0.04, f))
                g.save(); g.beginPath(); g.rect(px, py, S, S); g.clip()
                pear(px + 16, py - 2, 0); g.fillStyle = ink[0]; g.fill()
                g.strokeStyle = "#0e0e0e"; g.lineWidth = 3; pear(px + 16, py - 2, off); g.stroke()
                g.beginPath(); g.moveTo(px + 91 + off, py + 28); g.quadraticCurveTo(px + 94 + off, py + 16, px + 102 + off, py + 12); g.lineWidth = 3; g.stroke()
                g.fillStyle = "#0e0e0e"; g.beginPath(); g.ellipse(px + 102 + off, py + 10, 20, 9); g.fill()
                g.restore()
                g.strokeStyle = "#0e0e0e"; g.lineWidth = 1; g.strokeRect(px, py, S, S) }
        }
    }
    Repeater { model: b.quarters
        Column { x: 20 + 50 + (index % 2) * 170 + 6; y: 14 + (index > 1 ? 162 : 0) + 4
            Text { text: modelData.n; color: "#0e0e0e"; font.family: b.face; font.weight: Font.DemiBold; font.pixelSize: 11 }
            Text { text: modelData.s; color: "#0e0e0e"; font.family: b.face; font.weight: Font.Bold; font.pixelSize: modelData.s.length > 6 ? 13 : 17 } } }
    Text { x: 30; y: 338; text: Qt.formatTime(b.now, "HH:mm"); color: "#0e0e0e"; font.family: b.face; font.weight: Font.Bold; font.pixelSize: 60 }
    Text { x: 220; y: 356; text: Qt.formatDate(b.now, "dddd d MMMM"); color: "#0e0e0e"; font.family: b.face; font.italic: true; font.pixelSize: 18; rotation: -4 }
    Text { x: 222; y: 388; text: "load " + String(b.d.load || "0").split(" ")[0] + "  ·  edition of " + P.uptime(b.d.uptime); color: "#6e6e6a"; font.family: b.face; font.pixelSize: 12 }
    Timer { interval: 90; running: b.motion; repeat: true; onTriggered: b.t += 0.09 }
}
