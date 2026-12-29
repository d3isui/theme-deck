import QtQuick
import "../code/parse.js" as P

// A great clock face hung in front of a swirling blue time gate. Real hands tell the time on a brass dial with Roman
// numerals; the gate behind it spins slowly while idle, flecked with light. Beneath, four eras are lit like lamps along a
// timeline — each lamp filling with one reading (processor, memory, graphics load and video memory used / total, or disk
// and swap without a graphics card) — and a pendulum swings under the dial.
Item {
    id: t
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#2e241a"
    property color muted: "#786852"
    property color accent: "#aa3c28"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Fondamento"
    property date now: new Date()
    property real spin: 0
    implicitWidth: 440
    implicitHeight: 460
    Timer { interval: 1000; running: true; repeat: true; triggeredOnStart: true; onTriggered: t.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var eras: [
        { n: "processor", f: v(d.cpu), s: P.pct(d.cpu) + "%" },
        { n: "memory", f: v(d.mem), s: P.pct(d.mem) + "%" },
        gpu ? { n: "graphics", f: v(d.gpu), s: P.pct(d.gpu) + "%" } : { n: "disk", f: v(d.disk), s: P.pct(d.disk) + "%" },
        gpu ? { n: "video mem", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]
    onSpinChanged: gate.requestPaint()
    onNowChanged: dial.requestPaint()

    Rectangle { anchors.fill: parent; radius: 10; color: "#0e1230"; border.color: "#d2a650"; border.width: 2 }
    Canvas {   // the gate
        id: gate; x: 20; y: 10; width: parent.width - 40; height: 300
        onPaint: {
            var g = getContext("2d"); g.reset(); var cx = width / 2, cy = height / 2
            for (var r = 140; r > 10; r -= 6) {
                var a0 = t.spin * (1 + (140 - r) / 60) + r * 0.08
                g.strokeStyle = "rgba(" + (60 + (140 - r)) + "," + (120 + (140 - r) / 2) + ",240," + (0.08 + 0.5 * (1 - r / 140)) + ")"
                g.lineWidth = 3; g.beginPath(); g.arc(cx, cy, r, a0, a0 + Math.PI * 1.3); g.stroke() }
            for (var i = 0; i < 26; i++) { var a = i * 2.4 + t.spin * 2, rr = 20 + (i * 37) % 120
                g.fillStyle = "rgba(220,240,255,0.8)"; g.fillRect(cx + rr * Math.cos(a), cy + rr * Math.sin(a), 2, 2) }
        }
    }
    Item {   // pendulum
        x: parent.width / 2; y: 236; width: 1; height: 1
        rotation: t.motion ? 14 * Math.sin(t.spin * 6) : 0
        Rectangle { x: -1.5; width: 3; height: 52; color: "#d2a650" }
        Rectangle { x: -11; y: 48; width: 22; height: 22; radius: 11; color: "#d2a650"; border.color: "#8a6a2a"; border.width: 2
                    Rectangle { anchors.centerIn: parent; width: 8; height: 8; radius: 4; color: "#6edce6" } }
    }
    Canvas {   // the dial
        id: dial; anchors.horizontalCenter: parent.horizontalCenter; y: 30; width: 220; height: 220
        onPaint: {
            var g = getContext("2d"); g.reset(); var c = width / 2, R = 104
            var gr = g.createRadialGradient(c - 30, c - 30, 10, c, c, R); gr.addColorStop(0, "#fbf3dc"); gr.addColorStop(1, "#e2d0a0")
            g.fillStyle = gr; g.beginPath(); g.arc(c, c, R, 0, 2 * Math.PI); g.fill()
            g.lineWidth = 8; g.strokeStyle = "#c8963c"; g.beginPath(); g.arc(c, c, R, 0, 2 * Math.PI); g.stroke()
            g.lineWidth = 2; g.strokeStyle = "#7a5a1e"; g.beginPath(); g.arc(c, c, R - 6, 0, 2 * Math.PI); g.stroke()
            var rn = ["XII", "I", "II", "III", "IIII", "V", "VI", "VII", "VIII", "IX", "X", "XI"]
            g.fillStyle = "#3a2c1c"; g.font = "16px '" + t.face + "'"; g.textAlign = "center"; g.textBaseline = "middle"
            for (var k = 0; k < 12; k++) { var a = k / 12 * 2 * Math.PI - Math.PI / 2; g.fillText(rn[k], c + 80 * Math.cos(a), c + 80 * Math.sin(a)) }
            for (var m = 0; m < 60; m++) { var b = m / 60 * 2 * Math.PI; g.fillRect(c + 94 * Math.cos(b) - 1, c + 94 * Math.sin(b) - 1, 2, 2) }
            var hh = t.now.getHours() % 12, mm = t.now.getMinutes(), ss = t.now.getSeconds()
            function hand(ang, len, wid, col) { g.strokeStyle = col; g.lineWidth = wid; g.lineCap = "round"; g.beginPath(); g.moveTo(c, c); g.lineTo(c + len * Math.cos(ang), c + len * Math.sin(ang)); g.stroke() }
            hand((hh + mm / 60) / 12 * 2 * Math.PI - Math.PI / 2, 50, 6, "#2a1e12")
            hand((mm + ss / 60) / 60 * 2 * Math.PI - Math.PI / 2, 74, 4, "#2a1e12")
            hand(ss / 60 * 2 * Math.PI - Math.PI / 2, 80, 1.5, "#aa3c28")
            g.fillStyle = "#c8963c"; g.beginPath(); g.arc(c, c, 6, 0, 2 * Math.PI); g.fill()
        }
    }
    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 312; text: Qt.formatDate(t.now, "dddd, d MMMM"); color: "#f0e4c4"; font.family: t.face; font.pixelSize: 17 }
    Rectangle { x: 34; y: 368; width: parent.width - 68; height: 2; color: "#d2a650" }   // the timeline
    Row {
        x: 22; y: 346; spacing: 0
        Repeater { model: t.eras
            Column { width: (440 - 44) / 4; spacing: 2
                Item { width: parent.width; height: 46
                    Rectangle { anchors.centerIn: parent; width: 40; height: 40; radius: 20; color: "#0e1230"; border.color: "#d2a650"; border.width: 2 }
                    Rectangle { anchors.centerIn: parent; width: 10 + 26 * modelData.f / 100; height: width; radius: width / 2; color: "#6edce6"; opacity: 0.4 + 0.6 * modelData.f / 100
                                Behavior on width { enabled: t.motion; NumberAnimation { duration: 600 } } } }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.s; color: "#f0e4c4"; font.family: t.face; font.pixelSize: modelData.s.length > 6 ? 13 : 17 }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.n; color: "#a0a8d0"; font.family: t.face; font.pixelSize: 12 } } }
    }
    Timer { interval: 60; running: t.motion; repeat: true; onTriggered: t.spin += 0.01 }
}
