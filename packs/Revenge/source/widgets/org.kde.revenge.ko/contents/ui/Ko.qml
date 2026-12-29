import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A brush-painted fighter HUD. Processor and memory square up in glossy orange-to-red lifebars set in silver, either
// side of a red K.O. badge holding the clock; a sumi stroke carries each name. Along the bottom, round revenge gauges
// and segmented super bars charge with graphics load and video memory used / total, shouting SUPER! when full.
Item {
    id: k
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#f0ece6"
    property color muted: "#aaa49e"
    property color accent: "#ffa228"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Caveat Brush"
    property date now: new Date()
    implicitWidth: 460
    implicitHeight: 320
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: k.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property real cpu: v(d.cpu)
    readonly property real mem: v(d.mem)
    readonly property real s1: gpu ? v(d.gpu) : v(d.disk)
    readonly property real s2: gpu ? v(P.vramPct(d)) : (Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0)
    readonly property string l1: gpu ? "GPU " + P.pct(d.gpu) + "%" : "Disk " + P.pct(d.disk) + "%"
    readonly property string l2: gpu ? "VRAM " + P.vram(d) : "Swap " + Math.round(s2) + "%"
    function grade(f) { return f >= 85 ? "Ultra!" : f >= 60 ? "Great" : f >= 30 ? "Good" : "Calm" }
    onDChanged: hud.requestPaint()

    Canvas {
        id: hud; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height
            var bg = g.createRadialGradient(W / 2, H * 0.4, 20, W / 2, H / 2, W * 0.7); bg.addColorStop(0, "#3a3634"); bg.addColorStop(1, "#141212"); g.fillStyle = bg; g.fillRect(0, 0, W, H)
            function stroke(x, y, w, h, col) {
                g.fillStyle = col; g.beginPath(); g.moveTo(x, y + h * 0.55); g.quadraticCurveTo(x + w * 0.3, y, x + w, y + h * 0.25)
                g.lineTo(x + w * 0.86, y + h * 0.62); g.quadraticCurveTo(x + w * 0.45, y + h, x, y + h * 0.55); g.closePath(); g.fill()
                g.beginPath(); g.arc(x + w * 1.03, y + h * 0.7, h * 0.08, 0, 7); g.fill(); g.beginPath(); g.arc(x + w * 0.95, y + h * 0.98, h * 0.05, 0, 7); g.fill()
            }
            var bw = (W - 120) / 2 - 10, by = 26
            function bar(x, w, f, fromRight) {
                var sg = g.createLinearGradient(0, by - 4, 0, by + 22); sg.addColorStop(0, "#f4f4f8"); sg.addColorStop(0.5, "#9a9ca6"); sg.addColorStop(1, "#e0e2e8")
                g.fillStyle = sg; g.fillRect(x - 4, by - 4, w + 8, 26); g.fillStyle = "#1a0806"; g.fillRect(x, by, w, 18)
                var fw = w * f / 100, fx = fromRight ? x + w - fw : x
                var bg2 = g.createLinearGradient(0, by, 0, by + 18); bg2.addColorStop(0, "#ffd070"); bg2.addColorStop(0.35, "#ffa228"); bg2.addColorStop(0.6, "#dc2414"); bg2.addColorStop(1, "#8a1008")
                g.fillStyle = bg2; g.fillRect(fx, by, fw, 18)
            }
            bar(16, bw, k.cpu, true); bar(W - 16 - bw, bw, k.mem, false)
            // K.O. badge
            g.fillStyle = "#e6e6ec"; g.fillRect(W / 2 - 54, 6, 108, 74); g.fillStyle = "#3a0a0a"; g.fillRect(W / 2 - 50, 10, 100, 66)
            g.strokeStyle = "#c41212"; g.lineWidth = 2; g.strokeRect(W / 2 - 46, 14, 92, 58)
            stroke(14, 58, 150, 34, "#c41212"); stroke(W - 170, 58, 150, 34, "#c41212")
            stroke(10, H - 80, 190, 56, "#0c0a0a"); stroke(W - 206, H - 80, 190, 56, "#0c0a0a")
            // revenge rings
            function ringG(cx, cy, f, col) {
                g.fillStyle = "#0c0a0a"; g.beginPath(); g.arc(cx, cy, 30, 0, 7); g.fill(); g.strokeStyle = "#c4c6cc"; g.lineWidth = 2; g.beginPath(); g.arc(cx, cy, 30, 0, 7); g.stroke()
                g.strokeStyle = "#3a3634"; g.lineWidth = 8; g.beginPath(); g.arc(cx, cy, 22, 0, 7); g.stroke()
                g.strokeStyle = col; g.beginPath(); g.arc(cx, cy, 22, -Math.PI / 2, -Math.PI / 2 + 2 * Math.PI * f / 100); g.stroke()
            }
            ringG(44, H - 44, k.s1, "#6ed23c"); ringG(W - 44, H - 44, k.s2, "#f078a0")
            function segs(x, w, f, fromRight) {
                var n = 4, sw = (w - (n - 1) * 5) / n, lit = f / 100 * n
                for (var i = 0; i < n; i++) {
                    var sx = fromRight ? x + w - (i + 1) * sw - i * 5 : x + i * (sw + 5)
                    g.fillStyle = "#0c0a0a"; g.fillRect(sx - 1, H - 34, sw + 2, 14)
                    var fr = Math.max(0, Math.min(1, lit - i)); g.fillStyle = "#3ca0fa"; g.fillRect(fromRight ? sx + sw * (1 - fr) : sx, H - 33, sw * fr, 12)
                    g.fillStyle = "rgba(255,255,255,0.35)"; g.fillRect(fromRight ? sx + sw * (1 - fr) : sx, H - 33, sw * fr, 2)
                }
            }
            segs(82, 130, k.s1, false); segs(W - 212, 130, k.s2, true)
        }
    }
    Text {   // idle: the K.O. badge flashes now and then
        id: kolabel
        SequentialAnimation { id: koA
            NumberAnimation { target: kolabel; property: "scale"; to: 1.35; duration: 110 } NumberAnimation { target: kolabel; property: "scale"; to: 1; duration: 300; easing.type: Easing.OutBack } }
        Timer { interval: 6000; running: k.motion; repeat: true; onTriggered: koA.restart() }
        anchors.horizontalCenter: parent.horizontalCenter; y: 13; text: "K.O."; color: "#e8b63c"; font.family: k.face; font.pixelSize: 16; font.letterSpacing: 2 }
    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 26; text: Qt.formatTime(k.now, "h:mm"); color: "#ffffff"; style: Text.Outline; styleColor: "#c41212"; font.family: k.face; font.pixelSize: 44 }
    Text { x: 28; y: 58; text: "Processor"; color: "#ffffff"; font.family: k.face; font.pixelSize: 26 }
    Text { anchors.right: parent.right; anchors.rightMargin: 34; y: 58; text: "Memory"; color: "#ffffff"; font.family: k.face; font.pixelSize: 26 }
    Column {
        x: 22; y: 104; spacing: -4
        Text { text: P.pct(d.cpu) + "% Load"; color: "#f0ece6"; font.family: k.face; font.pixelSize: 26 }
        Text { text: k.grade(k.cpu); color: "#64c8ff"; font.family: k.face; font.pixelSize: 22 }
    }
    Column {
        anchors.right: parent.right; anchors.rightMargin: 22; y: 104; spacing: -4
        Text { anchors.right: parent.right; text: P.pct(d.mem) + "% Load"; color: "#f0ece6"; font.family: k.face; font.pixelSize: 26 }
        Text { anchors.right: parent.right; text: k.grade(k.mem); color: "#64c8ff"; font.family: k.face; font.pixelSize: 22 }
    }
    Text { anchors.horizontalCenter: parent.horizontalCenter; y: 160; text: Qt.formatDate(k.now, "dddd d MMMM"); color: "#aaa49e"; font.family: k.face; font.pixelSize: 30; opacity: 0.85 }
    Text { x: 84; y: parent.height - 66; text: k.l1; color: "#f0ece6"; font.family: k.face; font.pixelSize: 19 }
    Text { anchors.right: parent.right; anchors.rightMargin: 84; y: parent.height - 66; text: k.l2; color: "#f0ece6"; font.family: k.face; font.pixelSize: 19 }
    Text { anchors.horizontalCenter: parent.horizontalCenter; y: parent.height - 52; text: "Super!"; color: "#3ca0fa"; opacity: Math.max(k.s1, k.s2) >= 75 ? 1 : 0.25; style: Text.Outline; styleColor: "#ffffff"; font.family: k.face; font.pixelSize: 30; font.italic: true }
}
