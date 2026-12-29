import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// Three glowing flight streaks shoot up through a burst of concentric hearts: pink with the processor, sky blue with
// memory and lime with the graphics card (or disk without one). Stars underneath hold the other readings.
Item {
    id: t
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#100c0e"
    property color muted: "#78505a"
    property color accent: "#e2141e"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Sniglet"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: t.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    onDChanged: sky.requestPaint()
    // idle: the hearts beat, a double pulse every few seconds
    property real beat: 0
    onBeatChanged: sky.requestPaint()
    SequentialAnimation {
        id: beatA
        NumberAnimation { target: t; property: "beat"; to: 1; duration: 110; easing.type: Easing.OutQuad }
        NumberAnimation { target: t; property: "beat"; to: 0.2; duration: 130 }
        NumberAnimation { target: t; property: "beat"; to: 0.8; duration: 110; easing.type: Easing.OutQuad }
        NumberAnimation { target: t; property: "beat"; to: 0; duration: 380; easing.type: Easing.InOutQuad }
    }
    Timer { interval: 4000; running: t.motion; repeat: true; onTriggered: beatA.restart() }
    readonly property var three: [
        { n: "CPU", s: P.pct(d.cpu) + "%", f: v(d.cpu), c: "#fa78aa" },
        { n: "MEMORY", s: P.pct(d.mem) + "%", f: v(d.mem), c: "#46bef0" },
        P.hasGpu(d) ? { n: "GRAPHICS", s: P.pct(d.gpu) + "%", f: v(d.gpu), c: "#6ed23c" } : { n: "DISK", s: P.pct(d.disk) + "%", f: v(d.disk), c: "#6ed23c" }]
    readonly property var extras: (P.hasGpu(d) ? [{ n: "VIDEO MEM", s: P.vram(d) }] : []).concat([{ n: "DISK", s: P.pct(d.disk) + "%" }, { n: "AWAKE", s: P.uptime(d.uptime).split(" ").slice(0, 2).join(" ") }])

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 8
        Canvas {
            id: sky
            Layout.fillWidth: true; height: 230
            onPaint: {
                var g = getContext("2d"); g.reset(); var W = width, H = height, cx = W / 2, cy = H * 0.55
                g.fillStyle = "#e2141e"; g.fillRect(0, 0, W, H)
                function heart(s) { g.beginPath(); g.moveTo(cx, cy + s * 0.9); g.bezierCurveTo(cx - s * 1.3, cy + s * 0.1, cx - s * 0.9, cy - s * 0.95, cx, cy - s * 0.35); g.bezierCurveTo(cx + s * 0.9, cy - s * 0.95, cx + s * 1.3, cy + s * 0.1, cx, cy + s * 0.9); g.fill() }
                var ks = [300, 230, 165, 100, 45].map(function (k, i) { return k * (1 + (0.025 + 0.012 * i) * t.beat) })
                for (var i = 0; i < ks.length; i++) { g.fillStyle = i % 2 ? "#e2141e" : "#f0a0b4"; heart(ks[i]) }
                for (var k = 0; k < 3; k++) {
                    var x = W * (1 / 6 + k / 3), top = H - 20 - (H - 40) * t.three[k].f / 100, c = t.three[k].c
                    var gr = g.createLinearGradient(0, H, 0, top); gr.addColorStop(0, Qt.rgba(1, 1, 1, 0)); gr.addColorStop(1, c)
                    g.fillStyle = gr; g.fillRect(x - 14, top, 28, H - top)
                    g.fillStyle = "#100c0e"; g.beginPath(); g.arc(x, top, 16, 0, 2 * Math.PI); g.fill()
                    g.fillStyle = c; g.beginPath(); g.arc(x, top, 12, 0, 2 * Math.PI); g.fill()
                    g.fillStyle = "white"; g.beginPath(); g.arc(x + 4, top - 4, 4, 0, 2 * Math.PI); g.fill()
                    g.fillStyle = "white"; g.font = "bold 15px '" + t.face + "'"; g.textAlign = "center"; g.fillText(t.three[k].s, x, top + 34)
                }
                function star(x, y, r) { g.fillStyle = "#ffec1e"; g.beginPath(); for (var i = 0; i < 10; i++) { var a = -Math.PI / 2 + i * Math.PI / 5, rr = i % 2 ? r * 0.45 : r; g.lineTo(x + rr * Math.cos(a), y + rr * Math.sin(a)) } g.closePath(); g.fill() }
                star(40, 34, 18); star(W - 44, H - 40, 16); star(W - 70, 30, 10)
                g.font = "bold 48px '" + t.face + "'"; g.textAlign = "left"; g.fillStyle = "#100c0e"; g.fillText(Qt.formatTime(t.now, "h:mm"), 66, 56); g.fillStyle = "white"; g.fillText(Qt.formatTime(t.now, "h:mm"), 63, 53)
            }
        }
        RowLayout {
            Layout.fillWidth: true; spacing: 6
            Repeater { model: t.three.map(function (x) { return x.n }); Text { Layout.fillWidth: true; horizontalAlignment: Text.AlignHCenter; text: modelData; color: t.three[index].c; font.family: t.face; font.pixelSize: 14; font.weight: Font.ExtraBold } }
        }
        RowLayout {
            Layout.fillWidth: true; spacing: 6
            Repeater { model: t.extras
                Rectangle { Layout.fillWidth: true; implicitHeight: 40; radius: 20; color: "#ffec1e"; border.color: "#100c0e"; border.width: 2
                    Column { anchors.centerIn: parent
                        Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.s; color: "#100c0e"; font.family: t.face; font.pixelSize: 14; font.weight: Font.ExtraBold }
                        Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.n; color: "#78505a"; font.family: t.face; font.pixelSize: 11 } } } }
        }
    }
}
