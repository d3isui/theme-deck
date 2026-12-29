import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// The time in bevelled chrome beside a crystal star. Each long point of the star is a reading and grows and glows as
// it climbs: cyan on the left side, hot pink on the right.
Item {
    id: s
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#1a202c"
    property color muted: "#647082"
    property color accent: "#0a96be"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Michroma"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: s.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    onDChanged: star.requestPaint()
    readonly property var pts: [
        { n: "CPU", s: P.pct(d.cpu) + "%", f: v(d.cpu) },
        { n: "MEM", s: P.pct(d.mem) + "%", f: v(d.mem) }
    ].concat(P.hasGpu(d) ? [
        { n: "GPU", s: P.pct(d.gpu) + "%", f: v(d.gpu) },
        { n: "VRAM", s: P.vram(d), f: v(P.vramPct(d)) }] : [{ n: "DISK", s: P.pct(d.disk) + "%", f: v(d.disk) }])

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 6
        RowLayout {
            Layout.fillWidth: true; spacing: 8
            Column {
                Layout.fillWidth: true
                Canvas {
                    width: 260; height: 70
                    property string t: Qt.formatTime(s.now, "h:mm")
                    onTChanged: requestPaint()
                    onPaint: {
                        var g = getContext("2d"); g.reset(); g.font = "54px '" + s.face + "'"
                        g.fillStyle = "#3a4656"; g.fillText(t, 3, 59)
                        var gr = g.createLinearGradient(0, 10, 0, 58); gr.addColorStop(0, "#ffffff"); gr.addColorStop(0.45, "#ced6de"); gr.addColorStop(0.55, "#9aa6b4"); gr.addColorStop(1, "#e6ecf2")
                        g.fillStyle = gr; g.fillText(t, 0, 56); g.strokeStyle = "#2a3444"; g.lineWidth = 1.6; g.strokeText(t, 0, 56)
                    }
                }
                Text { text: Qt.formatDate(s.now, "dddd d MMMM").toUpperCase(); color: s.muted; font.family: s.face; font.pixelSize: 12; font.letterSpacing: 2 }
            }
            Canvas {
                id: star; width: 150; height: 150
                SequentialAnimation {   // idle: the crystal turns a little and pulses now and then
                    id: shardA
                    ParallelAnimation {
                        NumberAnimation { target: star; property: "rotation"; to: 22.5; duration: 900; easing.type: Easing.InOutSine }
                        NumberAnimation { target: star; property: "scale"; to: 1.08; duration: 450; easing.type: Easing.OutQuad }
                    }
                    ParallelAnimation {
                        NumberAnimation { target: star; property: "rotation"; to: 0; duration: 1100; easing.type: Easing.InOutSine }
                        NumberAnimation { target: star; property: "scale"; to: 1; duration: 900; easing.type: Easing.InOutQuad }
                    }
                }
                Timer { interval: 7000; running: s.motion; repeat: true; onTriggered: shardA.restart() }
                onPaint: {
                    var g = getContext("2d"); g.reset(); var cx = 75, cy = 75
                    var h1 = g.createRadialGradient(cx - 14, cy, 4, cx - 14, cy, 70); h1.addColorStop(0, "rgba(40,230,250,0.45)"); h1.addColorStop(1, "rgba(40,230,250,0)")
                    g.fillStyle = h1; g.fillRect(0, 0, 150, 150)
                    var h2 = g.createRadialGradient(cx + 14, cy, 4, cx + 14, cy, 60); h2.addColorStop(0, "rgba(255,60,150,0.35)"); h2.addColorStop(1, "rgba(255,60,150,0)")
                    g.fillStyle = h2; g.fillRect(0, 0, 150, 150)
                    for (var i = 0; i < 8; i++) {
                        var a = -Math.PI / 2 + i * Math.PI / 4, major = i % 2 === 0, idx = i / 2
                        var L = major ? 26 + 44 * (s.pts[idx] ? s.pts[idx].f / 100 : 0.3) : 30, w = major ? 9 : 6
                        var tx = cx + L * Math.cos(a), ty = cy + L * Math.sin(a), px = -Math.sin(a) * w, py = Math.cos(a) * w
                        var cyan = Math.cos(a) < 0.3
                        g.fillStyle = cyan ? "#28e6fa" : "#ff3c96"; g.beginPath(); g.moveTo(cx + px, cy + py); g.lineTo(tx, ty); g.lineTo(cx, cy); g.closePath(); g.fill()
                        g.fillStyle = cyan ? "#b4f6ff" : "#ffb4d8"; g.beginPath(); g.moveTo(cx - px, cy - py); g.lineTo(tx, ty); g.lineTo(cx, cy); g.closePath(); g.fill()
                    }
                    g.fillStyle = "white"; g.beginPath(); g.arc(cx, cy, 6, 0, 2 * Math.PI); g.fill()
                }
            }
        }
        GridLayout {
            Layout.fillWidth: true; columns: 2; columnSpacing: 18; rowSpacing: 4
            Repeater { model: s.pts
                RowLayout { Layout.fillWidth: true
                    Rectangle { width: 8; height: 8; rotation: 45; color: index === 1 ? "#ff3c96" : "#28e6fa" }
                    Text { text: modelData.n; color: s.muted; font.family: s.face; font.pixelSize: 13; Layout.fillWidth: true }
                    Text { text: modelData.s; color: s.text; font.pixelSize: 15; font.bold: true } } }
        }
    }
}
