import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A carved stone tablet from the realm of twilight. Each reading is a line of ten squared-spiral runes that glow teal
// one by one as it climbs; black squares break away and drift upward, more of them the harder the processor works.
Item {
    id: u
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#e2eaec"
    property color muted: "#8c9ca6"
    property color accent: "#3ce6d2"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Metamorphous"
    property date now: new Date()
    implicitWidth: 440
    implicitHeight: col.implicitHeight + 24
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: u.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property var lines: [
        { n: "PROCESSOR", s: P.pct(d.cpu) + "%", f: v(d.cpu) },
        { n: "MEMORY", s: P.pct(d.mem) + "%", f: v(d.mem) }
    ].concat(P.hasGpu(d) ? [
        { n: "GRAPHICS", s: P.pct(d.gpu) + "%", f: v(d.gpu) },
        { n: "VIDEO MEMORY", s: P.vram(d), f: v(P.vramPct(d)) }] : [])
    property real drift: 0
    Timer {   // stepped (about 12 a second) instead of a full-speed animation: a Canvas redraw is not free
        interval: 83; repeat: true; running: (u.visible) && u.motion
        onTriggered: { var lo = 0, span = (1) - lo; u.drift = lo + ((u.drift - lo) + span * 83 / (Math.max(2500, 9000 - u.v(u.d.cpu) * 60))) % span }
    }

    Rectangle { anchors.fill: parent; radius: 4; color: "#1a1e24"; border.color: "#3c4650"; border.width: 2 }
    Repeater {   // squares drifting up
        model: 8 + Math.round(u.v(u.d.cpu) / 10)
        Rectangle {
            readonly property real ph: (u.drift + index * 0.137) % 1
            x: 20 + (index * 53) % (u.width - 40); y: u.height - 10 - ph * (u.height - 20)
            width: 3 + (index % 4) * 2; height: width; color: "#05060a"; opacity: 0.85 * (1 - ph)
        }
    }
    ColumnLayout {
        id: col
        x: 18; y: 12; width: parent.width - 36; spacing: 8
        RowLayout {
            Layout.fillWidth: true
            Text { text: Qt.formatTime(u.now, "h:mm"); color: "#3ce6d2"; font.family: u.face; font.pixelSize: 60; style: Text.Raised; styleColor: "#0e5a54" }
            Item { Layout.fillWidth: true }
            Column {
                Rectangle { anchors.right: parent.right; width: 46; height: 24; radius: 12; color: "#faE68c"
                    Rectangle { anchors.centerIn: parent; width: 16; height: 16; radius: 8; color: "#f0541e"
                        Rectangle { anchors.centerIn: parent; width: 7; height: 7; radius: 4; color: "#0e1016" } } }
                Text { anchors.right: parent.right; text: Qt.formatDate(u.now, "ddd d MMM").toUpperCase(); color: u.muted; font.family: u.face; font.pixelSize: 14 }
            }
        }
        Repeater {
            model: u.lines
            ColumnLayout {
                Layout.fillWidth: true; spacing: 3
                RowLayout { Layout.fillWidth: true
                    Text { text: modelData.n; color: u.muted; font.family: u.face; font.pixelSize: 13; Layout.fillWidth: true }
                    Text { text: modelData.s; color: u.text; font.family: u.face; font.pixelSize: 16 } }
                Canvas {
                    Layout.fillWidth: true; height: 20
                    property real f: modelData.f
                    onFChanged: requestPaint(); onWidthChanged: requestPaint()
                    onPaint: {
                        var g = getContext("2d"); g.reset(); var n = 10, sp = width / n, lit = Math.round(f / 10)
                        for (var i = 0; i < n; i++) {
                            var x = i * sp + (sp - 16) / 2, on = i < lit
                            function rune() { g.beginPath(); g.moveTo(x + 1, 17); g.lineTo(x + 1, 2); g.lineTo(x + 15, 2); g.lineTo(x + 15, 17); g.lineTo(x + 5, 17); g.lineTo(x + 5, 6); g.lineTo(x + 11, 6); g.lineTo(x + 11, 13); g.lineTo(x + 8, 13); g.stroke() }
                            if (on) { g.strokeStyle = "rgba(60,230,210,0.35)"; g.lineWidth = 4; rune() }
                            g.strokeStyle = on ? "#3ce6d2" : "#3c4650"; g.lineWidth = 1.6; rune()
                        }
                    }
                }
            }
        }
    }
}
