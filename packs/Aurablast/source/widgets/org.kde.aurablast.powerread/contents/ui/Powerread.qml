import QtQuick
import "../code/parse.js" as P

// A rocky wasteland at dusk with craters and broken mesas. In the middle a column of golden aura blazes up out of a crater,
// flaring taller and brighter as the processor works, with rocks lifting off the ground around it while idle. Over the whole
// scene sits an amber tactical heads-up display: corner brackets, a target reticle on the aura and a big POWER figure built
// from all four readings that rolls up as the load climbs, with segment bars for processor, memory, graphics load and video
// memory used / total (disk and swap without a graphics card). The time and date sit in the HUD's top strip.
Item {
    id: a
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#f8f0e2"
    property color muted: "#a69480"
    property color accent: "#ffd63c"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Iceland"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: a.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var bars: [ { n: "CPU", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                  { n: "MEM", f: v(d.mem), s: P.bytes(d.memUsed, 1) },
                                  gpu ? { n: "GPU", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "DISK", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                  gpu ? { n: "VRAM", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    readonly property int power: Math.round((bars[0].f * 61 + bars[1].f * 23 + bars[2].f * 41 + bars[3].f * 17) * 1.13 + 128)
    property real shown: 0
    Behavior on shown { NumberAnimation { duration: 1800; easing.type: Easing.OutCubic } }
    onPowerChanged: shown = power
    Component.onCompleted: shown = power
    onTChanged: field.requestPaint()

    Canvas {
        id: field; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height, t = a.t, cpu = a.v(a.d.cpu) / 100
            var sky = g.createLinearGradient(0, 0, 0, H); sky.addColorStop(0, "#2a1e3a"); sky.addColorStop(0.5, "#c86a3a"); sky.addColorStop(1, "#5a3a28"); g.fillStyle = sky; g.fillRect(0, 0, W, H)
            g.fillStyle = "#6a4a36"; g.beginPath(); g.moveTo(0, 250); g.lineTo(40, 190); g.lineTo(90, 196); g.lineTo(110, 250); g.closePath(); g.fill()
            g.beginPath(); g.moveTo(330, 250); g.lineTo(350, 170); g.lineTo(380, 150); g.lineTo(400, 178); g.lineTo(410, 172); g.lineTo(440, 250); g.closePath(); g.fill()
            g.fillStyle = "#4a3426"; g.fillRect(0, 250, W, H - 250)
            g.strokeStyle = "rgba(20,10,6,0.6)"; g.lineWidth = 1.4; for (var c = 0; c < 6; c++) { g.beginPath(); g.moveTo(230, 330); g.lineTo(230 + Math.cos(c * 1.1 + 0.4) * 220, 330 + Math.sin(c * 1.1 + 0.4) * 60 + 30); g.stroke() }
            g.fillStyle = "#2e2018"; g.beginPath(); g.ellipse(170, 318, 120, 26); g.fill()
            var hgt = 120 + 150 * cpu, flick = a.motion ? Math.sin(t * 9) * 6 : 0
            var ag = g.createRadialGradient(230, 330, 4, 230, 330 - hgt * 0.4, hgt * 0.9); ag.addColorStop(0, "rgba(255,250,220,0.95)"); ag.addColorStop(0.35, "rgba(255,214,60,0.7)"); ag.addColorStop(1, "rgba(250,120,30,0)")
            g.fillStyle = ag; g.beginPath(); g.moveTo(190, 330)
            for (var k = 0; k <= 12; k++) { var u = k / 12, xx = 190 + 80 * u, tip = Math.sin(u * Math.PI) * hgt + (k % 2 ? 18 : -8) + flick * (k % 3 - 1); g.lineTo(xx, 330 - tip) }
            g.lineTo(270, 330); g.closePath(); g.fill()
            for (var r = 0; r < 9; r++) { var ph = ((a.motion ? t * 0.25 : 0) + r / 9) % 1, rx = 150 + (r * 47) % 170, ry = 330 - ph * 200; g.fillStyle = "rgba(90,64,46," + (1 - ph).toFixed(2) + ")"; g.fillRect(rx, ry, 5 + r % 3 * 3, 4 + r % 2 * 3) }
        }
    }
    Item { anchors.fill: parent   // HUD
        Repeater { model: 4; Item { x: index % 2 ? 460 - 46 : 10; y: index > 1 ? 440 - 46 : 10; width: 36; height: 36
            Rectangle { x: index % 2 ? 34 : 0; width: 2; height: 36; color: "#ffb028" } Rectangle { y: index > 1 ? 34 : 0; width: 36; height: 2; color: "#ffb028" } } }
        Rectangle { x: 20; y: 18; width: 420; height: 28; color: "#90180c04"; border.color: "#ffb028"; border.width: 1
            Text { x: 10; y: 2; text: Qt.formatTime(a.now, "HH:mm") + "   " + Qt.formatDate(a.now, "ddd dd.MM").toUpperCase(); color: "#ffd63c"; font.family: a.face; font.pixelSize: 22 }
            Text { anchors.right: parent.right; anchors.rightMargin: 10; y: 4; text: "UP " + P.uptime(a.d.uptime).toUpperCase() + "  LD " + String(a.d.load || "0").split(" ")[0]; color: "#ffb028"; font.family: a.face; font.pixelSize: 18 } }
        Item { x: 230 - 40; y: 180 - 40; width: 80; height: 80; rotation: a.motion ? a.t * 20 : 0
            Rectangle { anchors.fill: parent; radius: 40; color: "transparent"; border.color: "#ffb028"; border.width: 1; opacity: 0.8 }
            Repeater { model: 4; Rectangle { x: 39; y: -4; width: 2; height: 12; color: "#ffb028"; transform: Rotation { origin.x: 1; origin.y: 44; angle: index * 90 } } } }
        Text { x: 20; y: 56; text: "POWER"; color: "#ffb028"; font.family: a.face; font.pixelSize: 18; font.letterSpacing: 4 }
        Text { x: 18; y: 70; text: ("00000" + Math.round(a.shown)).slice(-5); color: "#ffd63c"; font.family: a.face; font.pixelSize: 64; style: Text.Outline; styleColor: "#5a2a00" }
        Column { x: 300; y: 60; spacing: 6
            Repeater { model: a.bars
                Column { spacing: 1
                    Row { spacing: 6; Text { text: modelData.n; color: "#ffb028"; font.family: a.face; font.pixelSize: 15; width: 40 } Text { text: modelData.s; color: "#fff4d8"; font.family: a.face; font.pixelSize: 15 } }
                    Row { id: segs; property real pf: modelData.f; spacing: 2
                        Repeater { model: 12; Rectangle { width: 9; height: 7; color: index < Math.round(segs.pf / 100 * 12) ? (index > 9 ? "#ff5a28" : "#ffd63c") : "#40ffb028" } } } } } }
    }
    Timer { interval: 60; running: a.motion; repeat: true; onTriggered: a.t += 0.06 }
}
