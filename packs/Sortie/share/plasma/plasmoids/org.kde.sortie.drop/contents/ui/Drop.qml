import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A pop-art comic panel. The time is in fat italic lime with a dark outline over a bright sky; below it the city: one
// tower per reading, rising as the reading climbs, with lit windows, while a curl of white water and chunks of
// concrete fly past.
Item {
    id: s
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#323440"
    property color muted: "#60647e"
    property color accent: "#7848aa"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Kanit"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: 330
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: s.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    onDChanged: city.requestPaint()
    // idle: the concrete chunks drift in the air now and then
    property real drift: 0
    SequentialAnimation {
        id: driftA
        NumberAnimation { target: s; property: "drift"; to: 1; duration: 1600; easing.type: Easing.InOutSine }
        NumberAnimation { target: s; property: "drift"; to: 0; duration: 1800; easing.type: Easing.InOutSine }
    }
    Timer { interval: 7000; running: s.motion; repeat: true; onTriggered: driftA.restart() }
    onDriftChanged: city.requestPaint()
    readonly property var towers: [
        { n: "CPU", s: P.pct(d.cpu) + "%", f: v(d.cpu) },
        { n: "MEM", s: P.pct(d.mem) + "%", f: v(d.mem) }
    ].concat(P.hasGpu(d) ? [
        { n: "GPU", s: P.pct(d.gpu) + "%", f: v(d.gpu) },
        { n: "VRAM", s: P.vram(d).replace(" / ", "/").replace(/\.0G/g, "G"), f: v(P.vramPct(d)) }] : [])

    Canvas {
        id: city; anchors.fill: parent
        onPaint: {
            var g = getContext("2d"); g.reset(); var W = width, H = height
            var sky = g.createLinearGradient(0, 0, 0, H); sky.addColorStop(0, "#5892ec"); sky.addColorStop(1, "#b4dcfa")
            g.fillStyle = sky; g.fillRect(0, 0, W, H)
            g.strokeStyle = "white"; g.lineWidth = 10; g.lineCap = "round"; g.beginPath(); g.moveTo(-10, 110); g.bezierCurveTo(90, 40, 160, 150, 260, 90); g.bezierCurveTo(320, 60, 360, 70, 380, 100); g.stroke()
            g.strokeStyle = "#5892ec"; g.lineWidth = 2; g.stroke()
            g.fillStyle = "#ece2d8"; var ch = [[300, 40 - 7 * s.drift], [330, 70 - 4 * s.drift], [60, 160 - 6 * s.drift], [395, 130 - 8 * s.drift], [250, 150 - 5 * s.drift]]
            for (var c = 0; c < ch.length; c++) { var x = ch[c][0], y = ch[c][1]; g.beginPath(); g.moveTo(x, y); g.lineTo(x + 9, y - 3); g.lineTo(x + 12, y + 6); g.lineTo(x + 3, y + 9); g.closePath(); g.fill() }
            var n = s.towers.length, tw = (W - 40) / n - 12
            for (var i = 0; i < n; i++) {
                var x = 20 + i * ((W - 40) / n), h = 40 + 150 * s.towers[i].f / 100, y = H - h
                g.fillStyle = i % 2 ? "#ba80e2" : "#c8cede"; g.fillRect(x, y, tw, h)
                g.strokeStyle = "#323440"; g.lineWidth = 2.5; g.strokeRect(x, y, tw, h + 4)
                g.fillStyle = "#96e832"; g.fillRect(x, y, tw, 6); g.strokeRect(x, y, tw, 6)
                g.fillStyle = "#8ec8f4"
                for (var wy = y + 14; wy < H - 10; wy += 16) for (var wx = x + 8; wx < x + tw - 12; wx += 16) g.fillRect(wx, wy, 9, 10)
                g.fillStyle = "#323440"; g.font = "italic 900 17px '" + s.face + "'"; g.textAlign = "center"; g.fillText(s.towers[i].s, x + tw / 2, y - 8)
                g.fillStyle = "#fcd428"; g.font = "italic 900 13px '" + s.face + "'"; g.fillText(s.towers[i].n, x + tw / 2, y - 26)
            }
        }
    }
    Text { x: 14; y: 4; text: Qt.formatTime(s.now, "h:mm"); color: "#96e832"; style: Text.Outline; styleColor: "#323440"; font.family: s.face; font.pixelSize: 64; font.weight: Font.Black; font.italic: true }
    Text { anchors.right: parent.right; anchors.rightMargin: 14; y: 20; text: Qt.formatDate(s.now, "ddd d MMM").toUpperCase(); color: "white"; style: Text.Outline; styleColor: "#323440"; font.family: s.face; font.pixelSize: 20; font.weight: Font.Black; font.italic: true }
}
