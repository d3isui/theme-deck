import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A votive candle in a painted glass. The flame grows and flickers faster with processor load, the wax is your
// free memory burning down, and the halo behind it throws more rays the harder the graphics card works.
Item {
    id: c
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#faecd6"
    property color muted: "#b6988e"
    property color accent: "#e8be32"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Rubik Dirt"
    property date now: new Date()
    readonly property color gold: "#e8be32"
    readonly property color pink: "#f44678"
    readonly property color cyan: "#3cc8e8"
    implicitWidth: 380
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: c.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property real cpu: v(d.cpu)
    readonly property real wax: 100 - v(d.mem)
    readonly property real gpu: v(d.gpu)
    property real flick: 0
    Timer {   // stepped (about 12 a second) instead of a full-speed animation: a Canvas redraw is not free
        interval: 83; repeat: true; running: (c.visible) && c.motion
        onTriggered: { var lo = 0, span = (6.283) - lo; c.flick = lo + ((c.flick - lo) + span * 83 / (Math.max(400, 1600 - c.cpu * 10))) % span }
    }
    onFlickChanged: art.requestPaint()

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 6
        Canvas {
            id: art
            Layout.alignment: Qt.AlignHCenter
            width: 260; height: 300
            onPaint: {
                var g = getContext("2d"); g.reset()
                var cx = width / 2, glassTop = 120, glassBot = 290, gw = 96
                var flameH = 24 + c.cpu * 0.5, fy = glassTop + (glassBot - glassTop - 20) * (1 - c.wax / 100) + 10
                // the halo: rays from the flame, more with graphics load
                var n = P.hasGpu(c.d) ? 12 + Math.round(c.gpu * 0.36) : 24
                for (var i = 0; i < n; i++) {
                    var a = -Math.PI / 2 + (i - (n - 1) / 2) * (Math.PI * 1.6 / n)
                    var r0 = 34, r1 = i % 2 ? 92 : 118
                    g.beginPath(); g.moveTo(cx + r0 * Math.cos(a), fy - flameH / 2 + r0 * Math.sin(a)); g.lineTo(cx + r1 * Math.cos(a), fy - flameH / 2 + r1 * Math.sin(a))
                    g.strokeStyle = i % 3 ? c.gold : (i % 6 ? c.cyan : c.pink); g.lineWidth = i % 3 ? 2 : 2.6; g.globalAlpha = 0.85; g.stroke()
                }
                g.globalAlpha = 1
                // the glass, with a painted band of hibiscus
                g.fillStyle = Qt.rgba(1, 1, 1, 0.10); g.strokeStyle = c.gold; g.lineWidth = 2
                g.beginPath(); g.moveTo(cx - gw / 2, glassTop); g.lineTo(cx + gw / 2, glassTop); g.lineTo(cx + gw / 2 - 4, glassBot); g.lineTo(cx - gw / 2 + 4, glassBot); g.closePath(); g.fill(); g.stroke()
                // wax
                g.fillStyle = "#f6ead2"; g.fillRect(cx - gw / 2 + 5, fy + 6, gw - 10, glassBot - fy - 8)
                for (var f = 0; f < 3; f++) {   // flowers on the glass
                    var fx = cx - 28 + f * 28, fyy = glassBot - 36
                    g.fillStyle = c.pink
                    for (var p = 0; p < 5; p++) { var pa = -Math.PI / 2 + p * 2 * Math.PI / 5; g.beginPath(); g.arc(fx + 5 * Math.cos(pa), fyy + 5 * Math.sin(pa), 5, 0, 2 * Math.PI); g.fill() }
                    g.fillStyle = "#ffdc50"; g.beginPath(); g.arc(fx, fyy, 2, 0, 2 * Math.PI); g.fill()
                }
                // wick and flame
                g.fillStyle = "#3a2a20"; g.fillRect(cx - 1, fy - 2, 2, 9)
                var sway = Math.sin(c.flick) * 3 * (0.3 + c.cpu / 100)
                var fl = g.createRadialGradient(cx, fy - flameH * 0.3, 2, cx, fy - flameH * 0.4, flameH * 0.7)
                fl.addColorStop(0, "#ffffff"); fl.addColorStop(0.35, "#ffe27a"); fl.addColorStop(0.75, "#ff9a3c"); fl.addColorStop(1, "rgba(255,120,40,0)")
                g.fillStyle = fl
                g.beginPath(); g.moveTo(cx, fy + 2)
                g.bezierCurveTo(cx - 13, fy - flameH * 0.3, cx - 5 + sway, fy - flameH * 0.8, cx + sway, fy - flameH)
                g.bezierCurveTo(cx + 5 + sway, fy - flameH * 0.8, cx + 13, fy - flameH * 0.3, cx, fy + 2); g.fill()
            }
        }
        Text { Layout.alignment: Qt.AlignHCenter; text: Qt.formatTime(c.now, "h:mm"); color: c.gold; font.family: c.face; font.pixelSize: 50 }
        Text { Layout.alignment: Qt.AlignHCenter; text: Qt.formatDate(c.now, "dddd d MMMM").toUpperCase(); color: c.text; font.family: c.face; font.pixelSize: 14; font.letterSpacing: 2 }
        GridLayout {
            Layout.fillWidth: true; Layout.topMargin: 8
            columns: 4; columnSpacing: 10; rowSpacing: 4
            Text { text: "FLAME"; color: c.muted; font.family: c.face; font.pixelSize: 13 }
            Text { text: P.pct(c.d.cpu) + "%"; color: c.text; font.family: c.face; font.pixelSize: 15; Layout.fillWidth: true }
            Text { text: "WAX LEFT"; color: c.muted; font.family: c.face; font.pixelSize: 13 }
            Text { text: Math.round(c.wax) + "%"; color: c.text; font.family: c.face; font.pixelSize: 15 }
            Text { visible: P.hasGpu(c.d); text: "HALO"; color: c.muted; font.family: c.face; font.pixelSize: 13 }
            Text { visible: P.hasGpu(c.d); text: P.pct(c.d.gpu) + "%"; color: c.pink; font.family: c.face; font.pixelSize: 15 }
            Text { visible: P.hasGpu(c.d); text: "VRAM"; color: c.muted; font.family: c.face; font.pixelSize: 13 }
            Text { visible: P.hasGpu(c.d); text: P.vram(c.d); color: c.cyan; font.family: c.face; font.pixelSize: 15 }
        }
    }
}
