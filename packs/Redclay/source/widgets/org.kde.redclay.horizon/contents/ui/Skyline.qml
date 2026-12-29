import QtQuick
import "../code/parse.js" as P

// A vast molten-orange sunset over rolling red clay fields, a great oak and a split-rail fence black against it. The sun
// sinks slowly and heat haze drifts while idle. Four magnolia buds grow on a branch across the foreground — processor,
// memory, graphics load and video memory used / total (disk and swap without a graphics card) — each opening wider the
// higher its reading. The time stands huge in silhouette, with the date, load and uptime beneath.
Item {
    id: r
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#fae4cc"
    property color muted: "#be8c6e"
    property color accent: "#f08232"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Berkshire Swash"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: r.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var buds: [ { n: "processor", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                  { n: "memory", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                  gpu ? { n: "graphics", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                  gpu ? { n: "video mem.", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onTChanged: sky.requestPaint()

    Canvas {
        id: sky; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = r.t
            var gr = g.createLinearGradient(0, 0, 0, 260); gr.addColorStop(0, "#3a0e10"); gr.addColorStop(0.45, "#c8401c"); gr.addColorStop(0.8, "#f8902c"); gr.addColorStop(1, "#fcc46a"); g.fillStyle = gr; g.fillRect(0, 0, W, H)
            var sy = 170 + (t * 0.6) % 40; g.fillStyle = "rgba(255,220,140,0.95)"; g.beginPath(); g.arc(150, sy, 46, 0, Math.PI * 2); g.fill()
            g.fillStyle = "rgba(255,200,120,0.12)"; for (var hz = 0; hz < 6; hz++) g.fillRect(0, 200 + hz * 8 + Math.sin(t * 2 + hz) * 2, W, 2)
            g.fillStyle = "#18100c"; g.beginPath(); g.moveTo(0, 240); g.quadraticCurveTo(160, 220, 300, 236); g.quadraticCurveTo(400, 244, W, 232); g.lineTo(W, H); g.lineTo(0, H); g.closePath(); g.fill()
            g.fillRect(330, 140, 14, 100)
            g.beginPath(); g.moveTo(250, 160); g.quadraticCurveTo(250, 90, 320, 84); g.quadraticCurveTo(350, 60, 380, 84); g.quadraticCurveTo(450, 84, 440, 150); g.quadraticCurveTo(420, 170, 380, 160); g.quadraticCurveTo(340, 176, 300, 162); g.quadraticCurveTo(260, 176, 250, 160); g.fill()
            g.fillRect(0, 226, 220, 3); g.fillRect(0, 214, 220, 3); for (var p = 0; p < 6; p++) g.fillRect(10 + p * 40, 206, 4, 30)
            g.fillStyle = "#7a2e18"; g.fillRect(0, 300, W, H - 300)
            g.strokeStyle = "rgba(40,14,8,0.5)"; g.lineWidth = 2; for (var f = 0; f < 6; f++) { g.beginPath(); g.moveTo(0, 310 + f * 22); g.quadraticCurveTo(W / 2, 300 + f * 24, W, 312 + f * 22); g.stroke() }
        }
    }
    Text { x: 20; y: 6; text: Qt.formatTime(r.now, "h:mm"); color: "#1a0c08"; font.family: r.face; font.pixelSize: 84 }
    Text { x: 22; y: 106; text: Qt.formatDate(r.now, "dddd, MMMM d"); color: "#2a120a"; font.family: r.face; font.pixelSize: 20 }
    Text { x: 22; y: 134; text: "load " + String(r.d.load || "0").split(" ")[0] + "  ·  " + P.uptime(r.d.uptime) + " since sunup"; color: "#3a1a0e"; font.family: r.face; font.pixelSize: 14 }
    Rectangle { x: 0; y: 262; width: parent.width; height: 5; radius: 2; color: "#2a1a10"; rotation: -2 }
    Row {
        x: 24; y: 230; spacing: 28
        Repeater { model: r.buds
            Column { spacing: 2; width: 86
                Item { width: 86; height: 60
                    Repeater { id: petals; property real pf: modelData.f; model: 5
                        Rectangle { property real open: 0.15 + 0.85 * petals.pf / 100; x: 43 - 7; y: 34 - 22; width: 14; height: 26; radius: 7; color: "#f6eedc"; border.color: "#c8b498"
                            transformOrigin: Item.Bottom; rotation: (index - 2) * 22 * open
                            Behavior on rotation { enabled: r.motion; NumberAnimation { duration: 700 } } } }
                    Rectangle { x: 39; y: 36; width: 8; height: 8; radius: 4; color: "#8aa050" }
                    Rectangle { x: 42; y: 44; width: 3; height: 14; color: "#2a1a10" } }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.n; color: "#fae4cc"; font.family: r.face; font.pixelSize: 14 }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.s; color: "#fcc46a"; font.family: r.face; font.pixelSize: modelData.s.length > 6 ? 13 : 18 } } }
    }
    Timer { interval: 80; running: r.motion; repeat: true; onTriggered: r.t += 0.08 }
}
