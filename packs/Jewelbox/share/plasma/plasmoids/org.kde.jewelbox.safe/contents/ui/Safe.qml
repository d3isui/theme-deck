import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A jewel thief's night out. The time is in hot-pink type over a halftone shadow; a safe dial turns to the
// processor's reading; and on a velvet tray each gem lights up brighter as its reading climbs.
Item {
    id: j
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#1e1428"
    property color muted: "#78546e"
    property color accent: "#f04696"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Righteous"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: j.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property var gems: [
        { n: "MEMORY", s: P.pct(d.mem) + "%", f: v(d.mem), c: "#f04696" }
    ].concat(P.hasGpu(d) ? [
        { n: "GRAPHICS", s: P.pct(d.gpu) + "%", f: v(d.gpu), c: "#3cc8b4" },
        { n: "VIDEO MEM", s: P.vram(d).replace(" / ", "/").replace(/\.0G/g, "G"), f: v(P.vramPct(d)), c: "#8c50c8" }] : []).concat([
        { n: "DISK", s: P.pct(d.disk) + "%", f: v(d.disk), c: "#f08c46" }])
    onDChanged: dial.requestPaint()
    // idle: a safecracker's little turn of the dial, and back
    property real crack: 0
    onCrackChanged: dial.requestPaint()
    SequentialAnimation {
        id: crackA
        NumberAnimation { target: j; property: "crack"; to: 0.45; duration: 500; easing.type: Easing.InOutQuad }
        PauseAnimation { duration: 180 }
        NumberAnimation { target: j; property: "crack"; to: -0.2; duration: 420; easing.type: Easing.InOutQuad }
        NumberAnimation { target: j; property: "crack"; to: 0; duration: 380; easing.type: Easing.OutBack }
    }
    Timer { interval: 9000; running: j.motion; repeat: true; onTriggered: crackA.restart() }

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 10
        RowLayout {
            Layout.fillWidth: true; spacing: 12
            Item {
                Layout.fillWidth: true; implicitHeight: 110
                Canvas {   // halftone dots behind the clock
                    anchors.fill: parent
                    onPaint: { var g = getContext("2d"); g.reset(); g.fillStyle = "rgba(250,130,180,0.45)"
                        for (var y = 6; y < height; y += 10) for (var x = (y / 10) % 2 ? 5 : 0; x < width; x += 10) { var r = 2.6 * (1 - x / width); if (r > 0.3) { g.beginPath(); g.arc(x, y, r, 0, 2 * Math.PI); g.fill() } } }
                }
                Text { x: 6; y: 10; text: Qt.formatTime(j.now, "h:mm"); color: "#46327a"; font.family: j.face; font.pixelSize: 68 }
                Text { x: 2; y: 6; text: Qt.formatTime(j.now, "h:mm"); color: "#f04696"; font.family: j.face; font.pixelSize: 68 }
                Text { x: 6; y: 84; text: Qt.formatDate(j.now, "dddd d MMMM").toUpperCase(); color: j.muted; font.family: j.face; font.pixelSize: 13; font.letterSpacing: 2 }
            }
            Canvas {   // the safe dial
                id: dial; width: 110; height: 110
                onPaint: {
                    var g = getContext("2d"); g.reset(); var cx = 55, cy = 55, f = j.v(j.d.cpu) / 100
                    g.fillStyle = "#46327a"; g.beginPath(); g.arc(cx, cy, 52, 0, 2 * Math.PI); g.fill()
                    g.fillStyle = "#c8c0d8"; g.beginPath(); g.arc(cx, cy, 44, 0, 2 * Math.PI); g.fill()
                    g.strokeStyle = "#1e1428"; g.lineWidth = 1.5
                    for (var i = 0; i < 40; i++) { var a = i / 40 * 2 * Math.PI - Math.PI / 2, r0 = i % 5 ? 38 : 33; g.beginPath(); g.moveTo(cx + r0 * Math.cos(a), cy + r0 * Math.sin(a)); g.lineTo(cx + 43 * Math.cos(a), cy + 43 * Math.sin(a)); g.stroke() }
                    g.save(); g.translate(cx, cy); g.rotate(f * 2 * Math.PI + j.crack)
                    g.fillStyle = "#f04696"; g.beginPath(); g.moveTo(-5, 0); g.lineTo(0, -30); g.lineTo(5, 0); g.closePath(); g.fill(); g.restore()
                    g.fillStyle = "#46327a"; g.beginPath(); g.arc(cx, cy, 12, 0, 2 * Math.PI); g.fill()
                    g.fillStyle = "white"; g.font = "bold 11px '" + j.face + "'"; g.textAlign = "center"; g.fillText(Math.round(f * 100), cx, cy + 4)
                }
                Text { anchors.top: parent.bottom; anchors.horizontalCenter: parent.horizontalCenter; text: "CPU"; color: j.muted; font.family: j.face; font.pixelSize: 12 }
            }
        }
        Rectangle {   // the velvet tray
            Layout.fillWidth: true; Layout.topMargin: 10; implicitHeight: 112; radius: 14; color: "#46327a"; border.color: "#1e1428"; border.width: 2
            Row {
                anchors.centerIn: parent; spacing: 18
                Repeater {
                    model: j.gems
                    Column {
                        spacing: 2
                        Canvas {
                            anchors.horizontalCenter: parent.horizontalCenter; width: 56; height: 50
                            property real f: modelData.f
                            property color c: modelData.c
                            onFChanged: requestPaint()
                            onPaint: {
                                var g = getContext("2d"); g.reset(); var cx = 28, cy = 24, r = 22, k = 0.25 + 0.75 * f / 100
                                g.globalAlpha = k
                                g.fillStyle = c; g.beginPath(); g.moveTo(cx - r * 0.55, cy - r * 0.55); g.lineTo(cx + r * 0.55, cy - r * 0.55); g.lineTo(cx + r, cy - r * 0.1); g.lineTo(cx, cy + r); g.lineTo(cx - r, cy - r * 0.1); g.closePath(); g.fill()
                                g.fillStyle = "rgba(255,255,255,0.45)"; g.beginPath(); g.moveTo(cx - r * 0.55, cy - r * 0.55); g.lineTo(cx + r * 0.55, cy - r * 0.55); g.lineTo(cx + r, cy - r * 0.1); g.lineTo(cx - r, cy - r * 0.1); g.closePath(); g.fill()
                                g.globalAlpha = 1; g.strokeStyle = "#1e1428"; g.lineWidth = 1.5; g.beginPath(); g.moveTo(cx - r * 0.55, cy - r * 0.55); g.lineTo(cx + r * 0.55, cy - r * 0.55); g.lineTo(cx + r, cy - r * 0.1); g.lineTo(cx, cy + r); g.lineTo(cx - r, cy - r * 0.1); g.closePath(); g.stroke()
                                if (f > 60) { g.fillStyle = "white"; g.beginPath(); g.moveTo(cx + 12, cy - 22); g.lineTo(cx + 14, cy - 16); g.lineTo(cx + 20, cy - 14); g.lineTo(cx + 14, cy - 12); g.lineTo(cx + 12, cy - 6); g.lineTo(cx + 10, cy - 12); g.lineTo(cx + 4, cy - 14); g.lineTo(cx + 10, cy - 16); g.closePath(); g.fill() }
                            }
                        }
                        Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.s; color: "#fcecd4"; font.family: j.face; font.pixelSize: 14 }
                        Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.n; color: "#c8a0dc"; font.family: j.face; font.pixelSize: 11 }
                    }
                }
            }
        }
    }
}
