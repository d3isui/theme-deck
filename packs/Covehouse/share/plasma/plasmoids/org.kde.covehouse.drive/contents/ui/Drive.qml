import QtQuick
import "../code/parse.js" as P

// A grey stone house high above a misty cove, seen from the end of a long winding drive. Sea mist rolls in and out while
// idle and the swell breaks below. Four banks of rhododendron line the drive, each blooming crimson as far as its reading —
// processor, memory, graphics load and video memory used / total (disk and swap without a graphics card). A cream card,
// edged in black, holds the time, date, load and uptime in a fine hand.
Item {
    id: c
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#1c2026"
    property color muted: "#646c74"
    property color accent: "#aa1a2e"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Elsie"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: c.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var banks: [ { n: "processor", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                   { n: "memory", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                   gpu ? { n: "graphics", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                   gpu ? { n: "video mem.", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onTChanged: cove.requestPaint()

    Canvas {
        id: cove; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = c.t
            var sky = g.createLinearGradient(0, 0, 0, 200); sky.addColorStop(0, "#8a98a2"); sky.addColorStop(1, "#d8dee0"); g.fillStyle = sky; g.fillRect(0, 0, W, H)
            g.fillStyle = "#466e82"; g.fillRect(0, 130, W, 70)
            g.strokeStyle = "rgba(240,244,246,0.6)"; g.lineWidth = 1.4; for (var w = 0; w < 5; w++) { var wy = 150 + w * 10; g.beginPath(); for (var x = 0; x <= W; x += 10) g.lineTo(x, wy + Math.sin(x * 0.05 + t * 1.2 + w) * 2); g.stroke() }
            g.fillStyle = "#5a5e5a"; g.beginPath(); g.moveTo(170, 140); g.lineTo(260, 110); g.lineTo(W, 120); g.lineTo(W, 200); g.lineTo(170, 200); g.closePath(); g.fill()
            g.fillStyle = "#7a7e82"; g.fillRect(250, 50, 150, 70); g.beginPath(); g.moveTo(240, 52); g.lineTo(325, 22); g.lineTo(410, 52); g.closePath(); g.fill()
            g.fillStyle = "#4a4e52"; g.fillRect(270, 12, 10, 26); g.fillRect(370, 12, 10, 26)
            g.fillStyle = "#3a3e42"; for (var i = 0; i < 10; i++) g.fillRect(262 + (i % 5) * 28, 62 + Math.floor(i / 5) * 28, 12, 18)
            g.fillStyle = "#4e6a50"; g.fillRect(0, 200, W, H - 200)
            g.fillStyle = "#c8c0a8"; g.beginPath(); g.moveTo(120, H); g.quadraticCurveTo(160, 300, 230, 240); g.quadraticCurveTo(280, 210, 320, 200); g.lineTo(340, 204); g.quadraticCurveTo(300, 220, 270, 250); g.quadraticCurveTo(210, 310, 200, H); g.closePath(); g.fill()
            g.fillStyle = "#324a38"; g.fillRect(0, 200, 120, H); g.fillRect(340, 200, W - 340, H)
            for (var m = 0; m < 4; m++) { var mx = ((t * 12 + m * 140) % (W + 300)) - 150; g.fillStyle = "rgba(230,234,236," + (0.25 + 0.15 * Math.sin(t * 0.3 + m)).toFixed(2) + ")"; g.beginPath(); g.ellipse(mx, 120 + m * 30, 260, 50); g.fill() }
        }
    }
    Repeater { model: c.banks
        Item { x: index < 2 ? 6 : 346; y: 210 + (index % 2) * 112; width: 108; height: 108
            Repeater { id: bush; property real pf: modelData.f; model: 14
                Rectangle { property bool open: index < Math.round(bush.pf / 100 * 14) || index === 0
                    x: 6 + (index * 37) % 86; y: 8 + (index * 23) % 60; width: 18; height: 18; radius: 9; color: open ? "#aa1a2e" : "#3e5a44"; border.color: open ? "#7a0e20" : "#2a4032" } }
            Rectangle { y: 78; width: 108; height: 30; radius: 3; color: "#f4f2ec"; opacity: 0.9
                Text { x: 6; y: 0; text: modelData.n; color: "#1c2026"; font.family: c.face; font.pixelSize: 12 }
                Text { x: 6; y: 14; text: modelData.s; color: "#aa1a2e"; font.family: c.face; font.pixelSize: 13 } } } }
    Rectangle {   // the card
        x: 14; y: 14; width: 210; height: 104; color: "#f8f4ea"; border.color: "#1c1c1c"; border.width: 3
        Text { x: 14; y: 0; text: Qt.formatTime(c.now, "h:mm"); color: "#1c2026"; font.family: c.face; font.pixelSize: 52 }
        Text { x: 14; y: 58; text: Qt.formatDate(c.now, "dddd, d MMMM"); color: "#3a3e44"; font.family: c.face; font.italic: true; font.pixelSize: 15 }
        Text { x: 14; y: 80; text: "load " + String(c.d.load || "0").split(" ")[0] + "  ·  kept " + P.uptime(c.d.uptime); color: "#646c74"; font.family: c.face; font.pixelSize: 12 }
    }
    Timer { interval: 80; running: c.motion; repeat: true; onTriggered: c.t += 0.08 }
}
