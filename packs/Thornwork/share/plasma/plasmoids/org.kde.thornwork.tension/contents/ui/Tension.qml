import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A gothic anime fighter HUD. A black medallion ringed with spikes holds the clock in blackletter; thin pale-salmon
// lifebars for processor and memory run out from it under rows of black thorns, with electric-blue tension gauges for
// graphics load and video memory used / total beneath. A gold blackletter call-out names the pressure on the machine.
Item {
    id: tn
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#ece6dc"
    property color muted: "#a09692"
    property color accent: "#f0ac96"
    property color link; property color neutral; property color negative; property color positive
    property string face: "UnifrakturCook"
    property date now: new Date()
    implicitWidth: 460
    implicitHeight: 320
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: tn.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property real cpu: v(d.cpu)
    readonly property real mem: v(d.mem)
    readonly property real s1: gpu ? v(d.gpu) : v(d.disk)
    readonly property real s2: gpu ? v(P.vramPct(d)) : (Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0)
    readonly property string l1: gpu ? "GPU " + P.pct(d.gpu) + "%" : "DISK " + P.pct(d.disk) + "%"
    readonly property string l2: gpu ? "VRAM " + P.vram(d) : "SWAP " + Math.round(s2) + "%"
    readonly property real peak: Math.max(cpu, mem, s1)
    readonly property string call: peak >= 85 ? "Overdrive" : peak >= 60 ? "Pressure" : peak >= 30 ? "Footsies" : "Stillness"
    onDChanged: hud.requestPaint()

    Canvas {
        id: hud; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height
            var bg = g.createLinearGradient(0, 0, 0, H); bg.addColorStop(0, "#d8cfc6"); bg.addColorStop(0.55, "#b4a4a2"); bg.addColorStop(1, "#6a5e66"); g.fillStyle = bg; g.fillRect(0, 0, W, H)
            g.strokeStyle = "rgba(40,30,36,0.12)"; g.lineWidth = 1
            for (var i = 0; i < 14; i++) { g.beginPath(); g.moveTo(0, 120 + i * 14); g.bezierCurveTo(W * 0.3, 100 + i * 16, W * 0.6, 150 + i * 10, W, 110 + i * 15); g.stroke() }
            var cx = W / 2, cy = 62, bw = W / 2 - 70, by = 44
            // thorns along the bars
            g.fillStyle = "#0e0c0e"
            function thorns(x0, x1) { for (var x = x0; x < x1 - 4; x += 12) { var hh = ((x - x0) / 12) % 2 ? 6 : 12; g.beginPath(); g.moveTo(x, by - 2); g.lineTo(x + 3, by - 2 - hh); g.lineTo(x + 6, by - 2); g.closePath(); g.fill() } }
            thorns(12, 12 + bw); thorns(W - 12 - bw, W - 12)
            g.fillRect(10, by - 3, bw + 4, 18); g.fillRect(W - 14 - bw, by - 3, bw + 4, 18)
            var f1 = bw * tn.cpu / 100, f2 = bw * tn.mem / 100
            g.fillStyle = "#3a2a2a"; g.fillRect(12, by, bw, 10); g.fillRect(W - 12 - bw, by, bw, 10)
            g.fillStyle = "#f0ac96"; g.fillRect(12 + bw - f1, by, f1, 10); g.fillRect(W - 12 - bw, by, f2, 10)
            g.fillStyle = "#fcd8c8"; g.fillRect(12 + bw - f1, by, f1, 2); g.fillRect(W - 12 - bw, by, f2, 2)
            // tension gauges
            var ty = by + 24, tw = bw - 40
            g.fillStyle = "#0e0c0e"; g.fillRect(12 + bw - tw - 2, ty - 2, tw + 4, 14); g.fillRect(W - 12 - bw - 2, ty - 2, tw + 4, 14)
            var t1 = tw * tn.s1 / 100, t2 = tw * tn.s2 / 100
            g.fillStyle = "#2882f0"; g.fillRect(12 + bw - t1, ty, t1, 10); g.fillRect(W - 12 - bw, ty, t2, 10)
            g.fillStyle = "#82c4ff"; g.fillRect(12 + bw - t1, ty, t1, 2); g.fillRect(W - 12 - bw, ty, t2, 2)
            // medallion
            g.fillStyle = "#0e0c0e"; g.beginPath()
            for (var k = 0; k < 32; k++) { var a = Math.PI * k / 16 - Math.PI / 2, r = k % 2 ? 40 : (k % 4 ? 52 : 60); g.lineTo(cx + r * Math.cos(a), cy + r * Math.sin(a)) }
            g.closePath(); g.fill()
            g.strokeStyle = "#f0ac96"; g.lineWidth = 1.5; g.beginPath(); g.arc(cx, cy, 34, 0, 7); g.stroke()
            g.strokeStyle = "#ece6dc"; g.lineWidth = 0.8; g.beginPath(); g.arc(cx, cy, 30, 0, 7); g.stroke()
        }
    }
    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 46; text: Qt.formatTime(tn.now, "h:mm"); color: "#ece6dc"; font.family: tn.face; font.pixelSize: 28; font.weight: Font.Bold }
    Text { x: 14; y: 2; text: "CPU " + P.pct(d.cpu) + "%"; color: "#0e0c0e"; font.family: "Saira ExtraCondensed"; font.pixelSize: 15; font.weight: Font.Bold; font.letterSpacing: 2 }
    Text { anchors.right: parent.right; anchors.rightMargin: 14; y: 2; text: "MEM " + P.pct(d.mem) + "%"; color: "#0e0c0e"; font.family: "Saira ExtraCondensed"; font.pixelSize: 15; font.weight: Font.Bold; font.letterSpacing: 2 }
    Text { x: 14; y: 84; text: tn.l1; color: "#1c3c70"; font.family: "Saira ExtraCondensed"; font.pixelSize: 15; font.weight: Font.Bold; font.letterSpacing: 1; font.italic: true }
    Text { anchors.right: parent.right; anchors.rightMargin: 14; y: 84; text: tn.l2; color: "#1c3c70"; font.family: "Saira ExtraCondensed"; font.pixelSize: 15; font.weight: Font.Bold; font.letterSpacing: 1; font.italic: true }
    Text {   // idle: the call-out swaggers now and then
        id: callout
        SequentialAnimation { id: swaggerA
            NumberAnimation { target: callout; property: "rotation"; to: -9; duration: 160; easing.type: Easing.OutQuad }
            NumberAnimation { target: callout; property: "rotation"; to: 1; duration: 200; easing.type: Easing.InOutQuad }
            NumberAnimation { target: callout; property: "rotation"; to: -4; duration: 260; easing.type: Easing.OutBack } }
        Timer { interval: 8000; running: tn.motion; repeat: true; onTriggered: swaggerA.restart() }
        x: 22; y: 132; text: tn.call; color: "#f0c828"; style: Text.Outline; styleColor: "#0e0c0e"; font.family: tn.face; font.pixelSize: 58; font.weight: Font.Bold; rotation: -4 }
    Text { anchors.right: parent.right; anchors.rightMargin: 22; y: 214; text: Qt.formatDate(tn.now, "dddd, d MMMM"); color: "#ece6dc"; style: Text.Outline; styleColor: "#0e0c0e"; font.family: tn.face; font.pixelSize: 24; font.weight: Font.Bold }
    Text { anchors.right: parent.right; anchors.rightMargin: 22; anchors.bottom: parent.bottom; anchors.bottomMargin: 14; text: "up " + P.uptime(d.uptime) + "   ·   load " + String(d.load || "0").split(" ")[0]; color: "#ece6dc"; font.family: "Saira ExtraCondensed"; font.pixelSize: 16; font.weight: Font.Bold; font.letterSpacing: 2 }
}
