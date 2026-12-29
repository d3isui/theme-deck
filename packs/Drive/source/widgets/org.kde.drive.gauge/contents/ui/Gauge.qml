import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A modern fighter's HUD. Processor (crimson-pink) and memory (electric blue) fill thin slanted lifebars out from a
// magenta timer that holds the clock; under each, six slanted drive segments charge with graphics load and video memory
// used / total. The day is splashed across the middle in chrome split into cyan and red, and the corner gauges carry
// the processor and graphics temperatures.
Item {
    id: dv
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#f0f2fa"
    property color muted: "#969cba"
    property color accent: "#ec50c8"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Saira ExtraCondensed"
    property date now: new Date()
    implicitWidth: 460
    implicitHeight: 320
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: dv.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property real s1: gpu ? v(d.gpu) : v(d.disk)
    readonly property real s2: gpu ? v(P.vramPct(d)) : (Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0)
    readonly property string l1: gpu ? "GPU " + P.pct(d.gpu) + "%" : "DISK " + P.pct(d.disk) + "%"
    readonly property string l2: gpu ? "VRAM " + P.vram(d) : "SWAP " + Math.round(s2) + "%"
    readonly property real t1: v(d.cpuTemp)
    readonly property real t2: gpu ? v(d.gpuTemp) : 0
    onDChanged: hud.requestPaint()
    // idle: the broadcast glitches now and then: the colour split jumps apart and snaps back
    property real glitch: 0
    SequentialAnimation {
        id: glitchA
        NumberAnimation { target: dv; property: "glitch"; to: 1; duration: 60; easing.type: Easing.Linear }
        NumberAnimation { target: dv; property: "glitch"; to: -0.4; duration: 70; easing.type: Easing.Linear }
        NumberAnimation { target: dv; property: "glitch"; to: 0.7; duration: 60; easing.type: Easing.Linear }
        NumberAnimation { target: dv; property: "glitch"; to: 0; duration: 180; easing.type: Easing.OutQuad }
    }
    Timer { interval: 6000; running: dv.motion; repeat: true; onTriggered: glitchA.restart() }

    Canvas {
        id: hud; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height
            var bg = g.createLinearGradient(0, 0, W, H); bg.addColorStop(0, "#101222"); bg.addColorStop(1, "#1e2240"); g.fillStyle = bg; g.fillRect(0, 0, W, H)
            g.strokeStyle = "rgba(255,255,255,0.04)"; g.lineWidth = 1
            for (var s = -H; s < W; s += 22) { g.beginPath(); g.moveTo(s, H); g.lineTo(s + H * 0.5, 0); g.stroke() }
            function par(x, y, w, h, k) { g.beginPath(); g.moveTo(x + k, y); g.lineTo(x + w, y); g.lineTo(x + w - k, y + h); g.lineTo(x, y + h); g.closePath() }
            var bw = (W - 150) / 2 - 6, by = 22, bh = 16
            // lifebars, filling out from the timer
            g.fillStyle = "#0a0c18"; par(10, by - 2, bw + 4, bh + 4, 8); g.fill(); par(W - 14 - bw, by - 2, bw + 4, bh + 4, 8); g.fill()
            var f1 = bw * v(d.cpu) / 100, f2 = bw * v(d.mem) / 100
            g.fillStyle = "#00dcff"; par(12 + bw - f1 - 2, by - 1, f1, bh, 6); g.fill(); g.fillStyle = "#e82460"; par(12 + bw - f1, by, f1, bh, 6); g.fill()
            g.fillStyle = "#ff2850"; par(W - 12 - bw + 2, by + 1, f2, bh, 6); g.fill(); g.fillStyle = "#286ee6"; par(W - 12 - bw, by, f2, bh, 6); g.fill()
            // drive segments
            function segs(x0, f, fromRight) {
                var n = 6, sw = 18, lit = f / 100 * n
                for (var i = 0; i < n; i++) {
                    var x = fromRight ? W - x0 - (i + 1) * (sw + 4) : x0 + i * (sw + 4)
                    g.fillStyle = "#0a0c18"; par(x, 52, sw, 9, 3); g.fill()
                    var fr = Math.max(0, Math.min(1, lit - i)); if (fr > 0) { g.fillStyle = i % 2 ? "#d2f446" : "#82dc28"; par(fromRight ? x + sw * (1 - fr) : x, 52, sw * fr, 9, 3); g.fill() }
                }
            }
            segs(42, dv.s1, false); segs(42, dv.s2, true)
            // corner temperature gauges
            function tg(x, f, col, fromRight) {
                g.strokeStyle = "#e6e8f0"; g.lineWidth = 1.5; par(x, H - 36, 120, 18, 8); g.stroke()
                g.fillStyle = col; var fw = 116 * f / 100; par(fromRight ? x + 2 + 116 - fw : x + 2, H - 34, fw, 14, 7); g.fill()
            }
            tg(56, dv.t1, "#e82460", false); if (dv.gpu) tg(W - 176, dv.t2, "#286ee6", true)
        }
    }
    // magenta timer with a split
    Text { anchors.horizontalCenter: parent.horizontalCenter; anchors.horizontalCenterOffset: -2; y: 4; text: Qt.formatTime(dv.now, "hh:mm"); color: "#00dcff"; opacity: 0.7; font.family: dv.face; font.pixelSize: 52; font.weight: Font.Bold }
    Text { anchors.horizontalCenter: parent.horizontalCenter; anchors.horizontalCenterOffset: 2; y: 4; text: Qt.formatTime(dv.now, "hh:mm"); color: "#ff2850"; opacity: 0.7; font.family: dv.face; font.pixelSize: 52; font.weight: Font.Bold }
    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 4; text: Qt.formatTime(dv.now, "hh:mm"); color: "#f070d8"; style: Text.Outline; styleColor: "#ffffff"; font.family: dv.face; font.pixelSize: 52; font.weight: Font.Bold }
    Text { x: 14; y: 2; text: "CPU  " + P.pct(d.cpu) + "%"; color: "#f0f2fa"; font.family: dv.face; font.pixelSize: 16; font.weight: Font.Bold; font.letterSpacing: 1 }
    Text { anchors.right: parent.right; anchors.rightMargin: 14; y: 2; text: "MEM  " + P.pct(d.mem) + "%"; color: "#f0f2fa"; font.family: dv.face; font.pixelSize: 16; font.weight: Font.Bold; font.letterSpacing: 1 }
    Text { x: 42; y: 64; text: dv.l1; color: "#d2f446"; font.family: dv.face; font.pixelSize: 15; font.weight: Font.Bold }
    Text { anchors.right: parent.right; anchors.rightMargin: 42; y: 64; text: dv.l2; color: "#d2f446"; font.family: dv.face; font.pixelSize: 15; font.weight: Font.Bold }
    Item {
        anchors.horizontalCenter: parent.horizontalCenter; y: 104; width: day.implicitWidth; height: day.implicitHeight
        Text { x: -4 - 10 * dv.glitch; text: day.text; color: "#00dcff"; opacity: 0.75; font: day.font }
        Text { x: 4 + 10 * dv.glitch; text: day.text; color: "#ff2850"; opacity: 0.75; font: day.font }
        Text {
            id: day; text: Qt.formatDate(dv.now, "dddd").toUpperCase(); font.family: dv.face; font.pixelSize: 92; font.weight: Font.Bold; font.italic: true; font.letterSpacing: 4
            color: "#e6e8f2"; style: Text.Outline; styleColor: "#8a90a8"
        }
    }
    Text { x: 14; anchors.bottom: parent.bottom; anchors.bottomMargin: 10; text: isFinite(Number(d.cpuTemp)) && d.cpuTemp !== undefined ? Math.round(d.cpuTemp) + "°" : "--"; color: "#e82460"; font.family: dv.face; font.pixelSize: 36; font.weight: Font.Bold }
    Text { x: 56; anchors.bottom: parent.bottom; anchors.bottomMargin: 42; text: "CPU TEMP"; color: "#969cba"; font.family: dv.face; font.pixelSize: 13; font.letterSpacing: 2 }
    Text { visible: dv.gpu; anchors.right: parent.right; anchors.rightMargin: 14; anchors.bottom: parent.bottom; anchors.bottomMargin: 10; text: Math.round(dv.t2) + "°"; color: "#286ee6"; font.family: dv.face; font.pixelSize: 36; font.weight: Font.Bold }
    Text { visible: dv.gpu; anchors.right: parent.right; anchors.rightMargin: 56; anchors.bottom: parent.bottom; anchors.bottomMargin: 42; text: "GPU TEMP"; color: "#969cba"; font.family: dv.face; font.pixelSize: 13; font.letterSpacing: 2 }
}
