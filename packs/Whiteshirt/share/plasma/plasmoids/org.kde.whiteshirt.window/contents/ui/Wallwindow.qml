import QtQuick
import "../code/parse.js" as P

// A bare white wall in black and white. Daylight from a window off to the side lays a soft triangle of light across it that
// swings slowly round with the hour of the day, and dust drifts in the beam while idle. A dark jacket hangs on a hook. Pinned
// to the wall, a photographic step wedge: four grey patches that darken with their readings — processor, memory, graphics
// load and video memory used / total (disk and swap without a graphics card) — and a typed caption with the time, date,
// load and uptime.
Item {
    id: w
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#141414"
    property color muted: "#6e6c68"
    property color accent: "#282828"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Cutive"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: w.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var chips: [ { n: "processor", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                   { n: "memory", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                   gpu ? { n: "graphics", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                   gpu ? { n: "video mem.", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    readonly property real dayf: (now.getHours() + now.getMinutes() / 60) / 24
    onTChanged: wall.requestPaint()

    Canvas {
        id: wall; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = w.t
            g.fillStyle = "#cfcdc8"; g.fillRect(0, 0, W, H)
            var sw = (w.dayf - 0.5) * 160
            g.fillStyle = "rgba(250,249,246,0.95)"; g.beginPath(); g.moveTo(W, 0); g.lineTo(W, H); g.lineTo(60 + sw, H); g.lineTo(220 + sw * 0.4, 0); g.closePath(); g.fill()
            var gr = g.createLinearGradient(60 + sw, 0, 160 + sw, 0); gr.addColorStop(0, "rgba(207,205,200,1)"); gr.addColorStop(1, "rgba(207,205,200,0)"); g.fillStyle = gr; g.beginPath(); g.moveTo(60 + sw, H); g.lineTo(140 + sw, H); g.lineTo(260 + sw * 0.4, 0); g.lineTo(220 + sw * 0.4, 0); g.closePath(); g.fill()
            g.fillStyle = "rgba(255,255,255,0.7)"; for (var i = 0; i < 20; i++) g.fillRect(200 + (i * 47 + Math.sin(t * 0.3 + i) * 30) % 220, (i * 61 + t * 6) % H, 1.4, 1.4)
            g.fillStyle = "#b8b6b0"; g.fillRect(0, 404, W, 36)
            g.fillStyle = "#1a1a1c"; g.fillRect(52, 32, 6, 10)
            g.beginPath(); g.moveTo(55, 40); g.lineTo(22, 70); g.lineTo(14, 250); g.lineTo(98, 250); g.lineTo(90, 70); g.closePath(); g.fill()
            g.fillStyle = "#2e2e30"; g.beginPath(); g.moveTo(55, 44); g.lineTo(42, 120); g.lineTo(55, 128); g.lineTo(68, 120); g.closePath(); g.fill()
        }
    }
    Rectangle {   // step wedge
        x: 140; y: 40; width: 290; height: 170; color: "#faf9f6"; border.color: "#8a8884"
        Row { x: 12; y: 12; spacing: 10
            Repeater { model: w.chips
                Column { spacing: 4
                    Rectangle { width: 59; height: 90; color: Qt.rgba(1 - 0.92 * modelData.f / 100, 1 - 0.92 * modelData.f / 100, 1 - 0.92 * modelData.f / 100, 1); border.color: "#3a3a3a"
                        Behavior on color { enabled: w.motion; ColorAnimation { duration: 700 } } }
                    Text { text: modelData.n; color: "#141414"; font.family: w.face; font.pixelSize: 11 }
                    Text { text: modelData.s; color: "#141414"; font.family: w.face; font.pixelSize: modelData.s.length > 7 ? 10 : 14 } } } }
    }
    Rectangle {   // caption
        x: 140; y: 280; width: 290; height: 108; color: "#faf9f6"; border.color: "#8a8884"; rotation: -0.5
        Text { x: 14; y: 4; text: Qt.formatTime(w.now, "HH:mm"); color: "#141414"; font.family: w.face; font.pixelSize: 54 }
        Text { x: 14; y: 66; text: Qt.formatDate(w.now, "dddd, d MMMM yyyy").toLowerCase(); color: "#3a3a38"; font.family: w.face; font.pixelSize: 13 }
        Text { x: 14; y: 84; text: "load " + String(w.d.load || "0").split(" ")[0] + "  ·  " + P.uptime(w.d.uptime) + " of daylight"; color: "#6e6c68"; font.family: w.face; font.pixelSize: 12 }
    }
    Timer { interval: 100; running: w.motion; repeat: true; onTriggered: w.t += 0.1 }
}
