import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A winged silhouette crossing a huge acid moon. Its wings beat faster with processor load, the moon glows brighter
// with the graphics card, and the time is set in blazing, extruded fire lettering above the readings.
Item {
    id: m
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#eee6fc"
    property color muted: "#a28ec0"
    property color accent: "#baec3c"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Passion One"
    property date now: new Date()
    implicitWidth: 420
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: m.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property real cpu: v(d.cpu)
    readonly property real gpu: P.hasGpu(d) ? v(d.gpu) : 40
    property real flap: 0
    Timer {   // stepped (about 12 a second) instead of a full-speed animation: a Canvas redraw is not free
        interval: 83; repeat: true; running: (m.visible) && m.motion
        onTriggered: { var lo = 0, span = (6.283) - lo; m.flap = lo + ((m.flap - lo) + span * 83 / (Math.max(350, 1800 - m.cpu * 14))) % span }
    }
    onFlapChanged: sky.requestPaint()

    component Reading: RowLayout {
        property string label: ""
        property string value: ""
        property real fill: 0
        property color tint: "#baec3c"
        Layout.fillWidth: true
        spacing: 10
        Text { text: parent.label; color: m.muted; font.family: m.face; font.pixelSize: 18; Layout.preferredWidth: 110 }
        Item {
            Layout.fillWidth: true; implicitHeight: 10
            Rectangle { anchors.fill: parent; radius: 5; color: m.text; opacity: 0.12 }
            Rectangle { height: parent.height; radius: 5; width: parent.width * Math.max(0.02, Math.min(1, parent.parent.fill / 100)); color: parent.parent.tint }
        }
        Text { text: parent.value; color: m.text; font.family: m.face; font.pixelSize: 20; Layout.minimumWidth: 70; horizontalAlignment: Text.AlignRight }
    }

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 6
        Canvas {
            id: sky
            Layout.fillWidth: true; height: 190
            onPaint: {
                var g = getContext("2d"); g.reset()
                var W = width, H = height, cx = W * 0.62, cy = H * 0.5, r = 72
                var k = 0.25 + 0.75 * m.gpu / 100
                var halo = g.createRadialGradient(cx, cy, r * 0.8, cx, cy, r * 1.9)
                halo.addColorStop(0, Qt.rgba(0.73, 0.93, 0.24, 0.55 * k)); halo.addColorStop(1, Qt.rgba(0.73, 0.93, 0.24, 0))
                g.fillStyle = halo; g.fillRect(0, 0, W, H)
                g.fillStyle = "#d6f678"; g.beginPath(); g.arc(cx, cy, r, 0, 2 * Math.PI); g.fill()
                g.fillStyle = "#96c43c"
                var cr = [[-0.3, -0.2, 0.2], [0.25, 0.3, 0.15], [0.35, -0.35, 0.1], [-0.1, 0.45, 0.08]]
                for (var i = 0; i < cr.length; i++) { g.beginPath(); g.arc(cx + cr[i][0] * r, cy + cr[i][1] * r, cr[i][2] * r, 0, 2 * Math.PI); g.fill() }
                // the beast: a body and two wings whose tips rise and fall with the beat
                var bx = W * 0.38, by = H * 0.52, up = Math.sin(m.flap) * 26
                g.fillStyle = "#1a0e2a"
                function wing(s) {
                    g.beginPath(); g.moveTo(bx, by)
                    g.quadraticCurveTo(bx + s * 40, by - 30 - up, bx + s * 92, by - 46 - up)
                    g.lineTo(bx + s * 78, by - 14 - up * 0.5); g.lineTo(bx + s * 64, by - 6 - up * 0.3)
                    g.lineTo(bx + s * 46, by + 2); g.lineTo(bx + s * 28, by + 4); g.closePath(); g.fill()
                }
                wing(1); wing(-1)
                g.beginPath(); g.ellipse(bx - 9, by - 6, 18, 34); g.fill()
                g.beginPath(); g.moveTo(bx - 4, by - 4); g.lineTo(bx + 2, by - 22); g.lineTo(bx + 8, by - 6); g.fill()
                g.beginPath(); g.moveTo(bx, by + 24); g.quadraticCurveTo(bx - 20, by + 60, bx + 16, by + 70); g.lineWidth = 4; g.strokeStyle = "#1a0e2a"; g.stroke()
            }
        }
        Canvas {   // fire lettering: a dark extrusion, then a flame gradient on top
            id: fire
            Layout.fillWidth: true; height: 78
            property string s: Qt.formatTime(m.now, "h:mm")
            onSChanged: requestPaint()
            onPaint: {
                var g = getContext("2d"); g.reset()
                g.font = "72px '" + m.face + "'"
                for (var k = 6; k > 0; k--) { g.fillStyle = k > 3 ? "#2a0c1e" : "#6a1a1a"; g.fillText(s, 4 + k, 66 + k) }
                var grad = g.createLinearGradient(0, 10, 0, 68)
                grad.addColorStop(0, "#fff2a0"); grad.addColorStop(0.35, "#ffd63c"); grad.addColorStop(0.7, "#f06e1e"); grad.addColorStop(1, "#c42814")
                g.fillStyle = grad; g.fillText(s, 4, 66)
            }
        }
        Reading { label: "WINGBEAT"; value: P.pct(m.d.cpu) + "%"; fill: m.cpu; tint: "#f06e1e" }
        Reading { label: "HOARD"; value: P.pct(m.d.mem) + "%"; fill: m.v(m.d.mem); tint: "#a07ad8" }
        Reading { visible: P.hasGpu(m.d); label: "MOONGLOW"; value: P.pct(m.d.gpu) + "%"; fill: m.v(m.d.gpu); tint: "#baec3c" }
        Reading { visible: P.hasGpu(m.d); label: "VIDEO MEM"; value: P.vram(m.d); fill: m.v(P.vramPct(m.d)); tint: "#baec3c" }
    }
}
