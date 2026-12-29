import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A 2D arcade fighter's HUD. Processor and memory face off in steel-rimmed lifebars that fill out from the round timer
// (the clock, in a yellow box); orange call-outs report the core count and the temperature like combo bonuses, and
// graphics load and video memory used / total charge the blue super meters along the bottom.
Item {
    id: r
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#ecf0fa"
    property color muted: "#96a0be"
    property color accent: "#fcde28"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Changa One"
    property date now: new Date()
    implicitWidth: 460
    implicitHeight: 320
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: r.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property real cpu: v(d.cpu)
    readonly property real mem: v(d.mem)
    readonly property real s1: gpu ? v(d.gpu) : v(d.disk)
    readonly property real s2: gpu ? v(P.vramPct(d)) : (Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0)
    readonly property string l1: gpu ? "GPU " + P.pct(d.gpu) + "%" : "DISK " + P.pct(d.disk) + "%"
    readonly property string l2: gpu ? "VRAM " + P.vram(d) : "SWAP " + Math.round(s2) + "%"
    readonly property string cores: (info.cores || ((d.cores || []).length) || "?") + ""
    readonly property string temp: isFinite(Number(d.cpuTemp)) && d.cpuTemp !== undefined ? Math.round(d.cpuTemp) + "°C" : "--"
    onDChanged: hud.requestPaint()

    Canvas {
        id: hud; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height
            var bg = g.createLinearGradient(0, 0, 0, H); bg.addColorStop(0, "#161a30"); bg.addColorStop(1, "#262c4c"); g.fillStyle = bg; g.fillRect(0, 0, W, H)
            g.fillStyle = "rgba(255,255,255,0.035)"; for (var y = 0; y < H; y += 3) g.fillRect(0, y, W, 1)
            var bw = (W - 140) / 2 - 8, by = 40
            function bar(x, w, f, fromRight) {
                g.fillStyle = "#e6eaf4"; g.fillRect(x - 2, by - 2, w + 4, 22); g.fillStyle = "#40445a"; g.fillRect(x - 1, by + 18, w + 2, 2)
                g.fillStyle = "#3a1824"; g.fillRect(x, by, w, 18)
                var fw = w * f / 100, fx = fromRight ? x + w - fw : x
                g.fillStyle = "#fcde28"; g.fillRect(fromRight ? fx - 6 : fx + fw, by, Math.min(6, w - fw), 18)
                g.fillStyle = "#3cdc46"; g.fillRect(fx, by, fw, 18); g.fillStyle = "#b0ffaa"; g.fillRect(fx, by + 2, fw, 3)
            }
            bar(16, bw, r.cpu, true); bar(W - 16 - bw, bw, r.mem, false)
            g.fillStyle = "#a0a6b6"; g.fillRect(W / 2 - 62, 10, 124, 70); g.fillStyle = "#0a0c14"; g.fillRect(W / 2 - 58, 14, 116, 62)
            // name plates
            g.fillStyle = "#a0a6b6"; g.fillRect(W / 2 - 70 - 96, by + 24, 96, 18); g.fillRect(W / 2 + 70, by + 24, 96, 18)
            // super meters
            var sy = H - 40, sw = (W - 152) / 2 - 22
            function sup(x, w, f, fromRight) {
                g.fillStyle = "#e6eaf4"; g.fillRect(x - 2, sy - 2, w + 4, 16); g.fillStyle = "#0a0c14"; g.fillRect(x, sy, w, 12)
                var fw = w * f / 100; g.fillStyle = "#2896ff"; g.fillRect(fromRight ? x + w - fw : x, sy, fw, 12)
                g.fillStyle = "#a6d8ff"; g.fillRect(fromRight ? x + w - fw : x, sy + 2, fw, 2)
            }
            sup(76, sw, r.s1, false); sup(W - 76 - sw, sw, r.s2, true)
            function wedge(x, flip) { g.fillStyle = "#ff8414"; g.beginPath(); if (!flip) { g.moveTo(x, sy + 22); g.lineTo(x + 44, sy - 20); g.lineTo(x + 44, sy + 22) } else { g.moveTo(x + 44, sy + 22); g.lineTo(x, sy - 20); g.lineTo(x, sy + 22) } g.closePath(); g.fill() }
            wedge(16, false); wedge(W - 60, true)
            g.fillStyle = "#e6eaf4"; g.font = "16px '" + r.face + "'"; g.textAlign = "center"; g.fillText("VS", W / 2, sy + 12)
        }
    }
    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 12; text: Qt.formatTime(r.now, "h:mm"); color: "#fcde28"; font.family: r.face; font.pixelSize: 50; style: Text.Outline; styleColor: "#6a4a00" }
    Text { x: 18; y: 4; text: Math.round(r.cpu * 1000).toLocaleString(Qt.locale("en_US"), "f", 0).replace(/,/g, ""); color: "#3ce6dc"; font.family: r.face; font.pixelSize: 26 }
    Text { anchors.right: parent.right; anchors.rightMargin: 18; y: 4; text: Math.round(r.mem * 1000) + ""; color: "#3ce6dc"; font.family: r.face; font.pixelSize: 26 }
    Text { x: parent.width / 2 - 70 - 96; width: 96; y: 64; horizontalAlignment: Text.AlignHCenter; text: "CPU " + P.pct(d.cpu) + "%"; color: "#0a0c14"; font.family: r.face; font.pixelSize: 15 }
    Text { x: parent.width / 2 + 70; width: 96; y: 64; horizontalAlignment: Text.AlignHCenter; text: "MEM " + P.pct(d.mem) + "%"; color: "#0a0c14"; font.family: r.face; font.pixelSize: 15 }
    Row {
        id: combo; transformOrigin: Item.Left   // idle: the combo call-out pops now and then
        SequentialAnimation { id: comboA; NumberAnimation { target: combo; property: "scale"; to: 1.14; duration: 120; easing.type: Easing.OutQuad } NumberAnimation { target: combo; property: "scale"; to: 1; duration: 380; easing.type: Easing.OutBack } }
        Timer { interval: 7000; running: r.motion; repeat: true; onTriggered: comboA.restart() }
        x: 18; y: 116; spacing: 6
        Text { text: r.cores; color: "#3ce6dc"; font.family: r.face; font.pixelSize: 34; style: Text.Outline; styleColor: "#0a0c14" }
        Text { anchors.baseline: parent.children[0].baseline; text: "CORE COMBO"; color: "#ff8414"; font.family: r.face; font.pixelSize: 26; style: Text.Outline; styleColor: "#0a0c14" }
    }
    Text { x: 48; y: 158; text: (String(d.load || "0").split(" ")[0]) + " load"; color: "#3ce6dc"; font.family: r.face; font.pixelSize: 20 }
    Text { anchors.right: parent.right; anchors.rightMargin: 18; y: 122; text: "THERMAL BONUS"; color: "#ff8414"; font.family: r.face; font.pixelSize: 26; style: Text.Outline; styleColor: "#0a0c14" }
    Text { anchors.right: parent.right; anchors.rightMargin: 30; y: 158; text: r.temp; color: "#3ce6dc"; font.family: r.face; font.pixelSize: 20 }
    Column { anchors.horizontalCenter: parent.horizontalCenter; y: 196; spacing: 0
        Text { anchors.horizontalCenter: parent.horizontalCenter; text: "ROUND TIME"; color: "#96a0be"; font.family: r.face; font.pixelSize: 13; font.letterSpacing: 3 }
        Text { anchors.horizontalCenter: parent.horizontalCenter; text: P.uptime(d.uptime); color: "#ecf0fa"; font.family: r.face; font.pixelSize: 24 }
    }
    Text { x: 76; y: parent.height - 66; text: r.l1; color: "#ecf0fa"; font.family: r.face; font.pixelSize: 16 }
    Text { anchors.right: parent.right; anchors.rightMargin: 76; y: parent.height - 66; text: r.l2; color: "#ecf0fa"; font.family: r.face; font.pixelSize: 16 }
    Text { x: 40; y: parent.height - 50; text: Math.min(3, Math.floor(r.s1 / 34)) + ""; color: "#fcde28"; font.family: r.face; font.pixelSize: 26; style: Text.Outline; styleColor: "#0a0c14" }
    Text { anchors.right: parent.right; anchors.rightMargin: 40; y: parent.height - 50; text: Math.min(3, Math.floor(r.s2 / 34)) + ""; color: "#fcde28"; font.family: r.face; font.pixelSize: 26; style: Text.Outline; styleColor: "#0a0c14" }
}
