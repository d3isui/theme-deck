import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// Readings that coil like wild hair. Over a fishnet backdrop, each reading gets a red-edged tendril that winds more
// turns as its value climbs, and a lime glint lights next to anything running above 80%.
Item {
    id: t
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#f8f0f0"
    property color muted: "#ba969c"
    property color accent: "#e6283c"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Fascinate"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: t.now = new Date() }
    property int curl: -1
    Timer { id: curlStep; interval: 240; repeat: true; onTriggered: { t.curl++; if (t.curl >= t.rows.length) { t.curl = -1; stop() } } }
    Timer { interval: 9000; running: t.motion; repeat: true; onTriggered: { t.curl = 0; curlStep.restart() } }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property var rows: [
        { n: "Processor", s: P.pct(d.cpu) + "%", f: v(d.cpu) },
        { n: "Memory", s: P.pct(d.mem) + "%", f: v(d.mem) }
    ].concat(P.hasGpu(d) ? [
        { n: "Graphics", s: P.pct(d.gpu) + "%", f: v(d.gpu) },
        { n: "Video memory", s: P.vram(d), f: v(P.vramPct(d)) }] : [])

    Canvas {   // fishnet
        anchors.fill: parent; z: -1
        onWidthChanged: requestPaint(); onHeightChanged: requestPaint()
        onPaint: { var g = getContext("2d"); g.reset(); g.strokeStyle = "rgba(176,14,34,0.13)"; g.lineWidth = 1.2
            for (var k = -height; k < width; k += 24) { g.beginPath(); g.moveTo(k, 0); g.lineTo(k + height, height); g.stroke(); g.beginPath(); g.moveTo(k + height, 0); g.lineTo(k, height); g.stroke() } }
    }
    ColumnLayout {
        id: col
        width: parent.width
        spacing: 6
        Item {
            Layout.fillWidth: true; implicitHeight: 84
            Text { x: 4; y: 4; text: Qt.formatTime(t.now, "h:mm"); color: "#b00e22"; font.family: t.face; font.pixelSize: 66 }
            Text { x: 0; y: 0; text: Qt.formatTime(t.now, "h:mm"); color: t.text; font.family: t.face; font.pixelSize: 66 }
            Text { anchors.right: parent.right; y: 30; text: Qt.formatDate(t.now, "ddd d MMM"); color: t.muted; font.family: t.face; font.pixelSize: 20 }
        }
        Repeater {
            model: t.rows
            RowLayout {
                Layout.fillWidth: true; spacing: 10
                Canvas {
                    width: 64; height: 44
                    rotation: index === t.curl ? 14 : 0   // idle: a curl of the vine turns, one after another
                    Behavior on rotation { NumberAnimation { duration: 260; easing.type: Easing.InOutSine } }
                    property real f: modelData.f
                    onFChanged: requestPaint()
                    onPaint: {
                        var g = getContext("2d"); g.reset(); var cx = 32, cy = 22, turns = 0.6 + 2.6 * f / 100, steps = Math.round(turns * 4)
                        function seg() { g.beginPath(); var x = 2, y = cy, r = 18; g.moveTo(x, y); for (var i = 0; i < steps; i++) { var ang = i * Math.PI / 2, rr = r * (1 - i / (steps + 2)); x = cx + Math.cos(ang + Math.PI) * rr; y = cy + Math.sin(ang + Math.PI) * rr * 0.9; g.lineTo(x, y) } }
                        g.lineJoin = "miter"; g.lineCap = "square"
                        seg(); g.strokeStyle = "#b00e22"; g.lineWidth = 6; g.stroke()
                        seg(); g.strokeStyle = "#161214"; g.lineWidth = 3.2; g.stroke()
                    }
                }
                Text { text: modelData.n; color: t.text; font.family: t.face; font.pixelSize: 18; Layout.fillWidth: true }
                Rectangle { visible: modelData.f > 80; width: 14; height: 8; radius: 4; color: "#c4e828" }
                Text { text: modelData.s; color: modelData.f > 80 ? "#c4e828" : t.accent; font.pixelSize: 17; font.bold: true }
            }
        }
    }
}
