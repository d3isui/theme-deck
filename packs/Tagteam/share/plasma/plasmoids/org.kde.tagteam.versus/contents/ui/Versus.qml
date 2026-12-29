import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A three-on-three crossover HUD. Processor and memory lead in fat slanted lifebars glowing cyan to yellow to orange,
// each with thin blue partner bars underneath for graphics load and video memory used / total; the clock sits under a
// big red-and-silver X, and the hyper meters at the bottom wear hexagonal LEVEL badges that count up with the load.
Item {
    id: vs
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#f0f4fc"
    property color muted: "#96a0c4"
    property color accent: "#faec28"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Squada One"
    property date now: new Date()
    implicitWidth: 460
    implicitHeight: 320
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: vs.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property real cpu: v(d.cpu)
    readonly property real mem: v(d.mem)
    readonly property real s1: gpu ? v(d.gpu) : v(d.disk)
    readonly property real s2: gpu ? v(P.vramPct(d)) : (Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0)
    readonly property string n1: gpu ? "GPU" : "DISK"
    readonly property string n2: gpu ? "VRAM" : "SWAP"
    readonly property string l2: gpu ? P.vram(d) : Math.round(s2) + "%"
    function lvl(f) { return Math.max(1, Math.min(5, Math.ceil(f / 20))) }
    onDChanged: hud.requestPaint()

    Canvas {
        id: hud; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height
            var bg = g.createRadialGradient(W / 2, H / 2, 10, W / 2, H / 2, W * 0.75); bg.addColorStop(0, "#2a3a70"); bg.addColorStop(1, "#0e1228"); g.fillStyle = bg; g.fillRect(0, 0, W, H)
            g.fillStyle = "rgba(255,255,255,0.05)"
            for (var a = 0; a < 16; a++) { var t = a / 16 * 2 * Math.PI; g.beginPath(); g.moveTo(W / 2, H / 2); g.lineTo(W / 2 + 600 * Math.cos(t), H / 2 + 600 * Math.sin(t)); g.lineTo(W / 2 + 600 * Math.cos(t + 0.08), H / 2 + 600 * Math.sin(t + 0.08)); g.closePath(); g.fill() }
            function par(x, y, w, h, k) { g.beginPath(); g.moveTo(x + k, y); g.lineTo(x + w + k, y); g.lineTo(x + w, y + h); g.lineTo(x, y + h); g.closePath() }
            function parR(x, y, w, h, k) { g.beginPath(); g.moveTo(x, y); g.lineTo(x + w, y); g.lineTo(x + w + k, y + h); g.lineTo(x + k, y + h); g.closePath() }
            var bw = W / 2 - 62, by = 16
            function life(x, f, right) {
                g.fillStyle = "#0a0e22"; if (right) parR(x - 4, by - 4, bw + 4, 38, -14); else par(x, by - 4, bw + 4, 38, 14); g.fill()
                g.strokeStyle = "#3ce6f0"; g.lineWidth = 2; g.stroke()
                var fw = (bw - 10) * f / 100, gr = g.createLinearGradient(0, by, 0, by + 22)
                gr.addColorStop(0, "#fffcc8"); gr.addColorStop(0.3, "#faec28"); gr.addColorStop(1, "#f4aa14"); g.fillStyle = gr
                if (right) { parR(x + 4, by, fw, 20, -8) } else { par(x + bw - fw - 4, by, fw, 20, 8) } g.fill()
                g.fillStyle = "#2878f0"; var a1 = (bw - 30) * (right ? vs.s2 : vs.s1) / 100
                if (right) g.fillRect(x + 4, by + 24, a1, 5); else g.fillRect(x + bw - 12 - a1, by + 24, a1, 5)
            }
            life(10, vs.cpu, false); life(W / 2 + 54, vs.mem, true)
            // the X
            function bar(x0, y0, x1, y1, t, col) { g.fillStyle = col; g.beginPath(); g.moveTo(x0 - t, y0); g.lineTo(x0 + t, y0); g.lineTo(x1 + t, y1); g.lineTo(x1 - t, y1); g.closePath(); g.fill() }
            var cx = W / 2
            bar(cx + 26, 6, cx - 26, 76, 11, "#ced4e2"); bar(cx + 26, 6, cx - 26, 76, 3, "#ffffff")
            bar(cx - 26, 6, cx + 26, 76, 11, "#e61e32"); bar(cx - 26, 6, cx + 26, 76, 3, "#ff8a96")
            // hyper meters with LEVEL hexagons
            function hexg(hx, hy, r) { g.beginPath(); for (var k = 0; k < 6; k++) { var an = Math.PI / 3 * k; g.lineTo(hx + r * Math.cos(an), hy + r * Math.sin(an)) } g.closePath() }
            var my = H - 40
            g.fillStyle = "#0a0e22"; par(70, my, W / 2 - 100, 16, 6); g.fill(); parR(W / 2 + 30, my, W / 2 - 100, 16, 6); g.fill()
            g.fillStyle = "#2878f0"; var h1 = (W / 2 - 108) * vs.s1 / 100, h2 = (W / 2 - 108) * vs.s2 / 100
            g.fillRect(74, my + 3, h1, 10); g.fillRect(W - 74 - h2, my + 3, h2, 10)
            hexg(42, my + 8, 32); g.fillStyle = "#0a0e22"; g.fill(); g.strokeStyle = "#3ce6f0"; g.lineWidth = 2.5; g.stroke()
            hexg(W - 42, my + 8, 32); g.fill(); g.stroke()
        }
    }
    Text { x: 30; y: 18; text: "CPU " + P.pct(d.cpu) + "%"; color: "#ffffff"; style: Text.Outline; styleColor: "#0e1228"; font.family: vs.face; font.pixelSize: 18 }
    Text { anchors.right: parent.right; anchors.rightMargin: 30; y: 18; text: "MEM " + P.pct(d.mem) + "%"; color: "#ffffff"; style: Text.Outline; styleColor: "#0e1228"; font.family: vs.face; font.pixelSize: 18 }
    Text { x: 22; y: 56; text: vs.n1 + " " + Math.round(vs.s1) + "%"; color: "#96c8ff"; font.family: vs.face; font.pixelSize: 15 }
    Text { anchors.right: parent.right; anchors.rightMargin: 22; y: 56; text: vs.n2 + " " + vs.l2; color: "#96c8ff"; font.family: vs.face; font.pixelSize: 15 }
    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 82; text: "TIME"; color: "#e61e32"; font.family: vs.face; font.pixelSize: 16; font.letterSpacing: 3; style: Text.Outline; styleColor: "#ffffff" }
    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 100; text: Qt.formatTime(vs.now, "h:mm"); color: "#ffffff"; font.family: vs.face; font.pixelSize: 64; style: Text.Outline; styleColor: "#0e1228" }
    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 176; text: Qt.formatDate(vs.now, "dddd d MMMM").toUpperCase(); color: "#3ce6f0"; font.family: vs.face; font.pixelSize: 18; font.letterSpacing: 2 }
    Column {
        x: 22; y: 118; spacing: 0
        Text { text: (info.cores || "?") + " CORES"; color: "#faec28"; font.family: vs.face; font.pixelSize: 26; font.italic: true }
        Text { text: "LOAD " + String(d.load || "0").split(" ")[0]; color: "#f0f4fc"; font.family: vs.face; font.pixelSize: 16 }
    }
    Column {
        anchors.right: parent.right; anchors.rightMargin: 22; y: 118; spacing: 0
        Text { anchors.right: parent.right; text: "UP " + P.uptime(d.uptime); color: "#faec28"; font.family: vs.face; font.pixelSize: 26; font.italic: true }
        Text { anchors.right: parent.right; text: (isFinite(Number(d.cpuTemp)) && d.cpuTemp !== undefined ? Math.round(d.cpuTemp) + "°C" : "--") + " CPU"; color: "#f0f4fc"; font.family: vs.face; font.pixelSize: 16 }
    }
    Text { x: 42 - width / 2; y: parent.height - 62; text: "LEVEL"; color: "#f0f4fc"; font.family: vs.face; font.pixelSize: 13; font.italic: true }
    Text { x: 42 - width / 2; y: parent.height - 50; text: vs.lvl(vs.s1); color: "#3ce6f0"; font.family: vs.face; font.pixelSize: 36; font.italic: true }
    Text { x: parent.width - 42 - width / 2; y: parent.height - 62; text: "LEVEL"; color: "#f0f4fc"; font.family: vs.face; font.pixelSize: 13; font.italic: true }
    Text { x: parent.width - 42 - width / 2; y: parent.height - 50; text: vs.lvl(vs.s2); color: "#3ce6f0"; font.family: vs.face; font.pixelSize: 36; font.italic: true }
    Item {   // idle: a glint sweeps across the X now and then
        x: vs.width / 2 - 44; y: 4; width: 88; height: 74; clip: true; z: 3
        Rectangle {
            id: xglint; width: 16; height: 120; y: -24; x: -40; rotation: 25; opacity: 0.8
            gradient: Gradient { orientation: Gradient.Horizontal
                GradientStop { position: 0; color: "#00ffffff" } GradientStop { position: 0.5; color: "#ccffffff" } GradientStop { position: 1; color: "#00ffffff" } }
        }
        NumberAnimation { id: xglintA; target: xglint; property: "x"; from: -40; to: 120; duration: 700; easing.type: Easing.InOutQuad }
        Timer { interval: 7000; running: vs.motion; repeat: true; onTriggered: xglintA.restart() }
    }
}
