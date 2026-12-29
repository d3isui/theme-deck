import QtQuick
import "../code/parse.js" as P

// A suit HUD in warm amber on dark glass. A box for the time and date; four boxes with big digits and a segmented bar
// for processor, memory, graphics load and video memory used / total (disk and swap without a graphics card); and an
// auxiliary power bar that drains a segment at a time and recharges while idle.
Item {
    id: h
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#e2e8ec"
    property color muted: "#8c96a0"
    property color accent: "#ffc838"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Tomorrow"
    property date now: new Date()
    property int aux: 20
    property int auxDir: -1
    readonly property color amber: "#ffc838"
    readonly property color glass: "#cc0c0f12"
    implicitWidth: 460
    implicitHeight: 352
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: h.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var boxes: [
        { n: "PROCESSOR", f: v(d.cpu), s: P.pct(d.cpu) },
        { n: "MEMORY", f: v(d.mem), s: P.pct(d.mem) },
        gpu ? { n: "GRAPHICS", f: v(d.gpu), s: P.pct(d.gpu) } : { n: "DISK", f: v(d.disk), s: P.pct(d.disk) },
        gpu ? { n: "VIDEO MEMORY", f: v(P.vramPct(d)), s: P.bytes(d.vramUsed) }
            : { n: "SWAP", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) }
    ]

    Rectangle {   // the time
        x: 0; y: 0; width: parent.width; height: 100; radius: 10; color: h.glass
        Text { x: 18; y: -4; text: Qt.formatTime(h.now, "HH:mm"); color: h.amber; font.family: h.face; font.pixelSize: 80; font.weight: Font.Bold }
        Column { anchors.right: parent.right; anchors.rightMargin: 18; y: 18; spacing: 4
            Text { anchors.right: parent.right; text: Qt.formatDate(h.now, "dddd").toUpperCase(); color: h.amber; font.family: h.face; font.pixelSize: 17; font.weight: Font.Bold; font.letterSpacing: 2 }
            Text { anchors.right: parent.right; text: Qt.formatDate(h.now, "dd MMM yyyy").toUpperCase(); color: h.amber; opacity: 0.7; font.family: h.face; font.pixelSize: 15; font.letterSpacing: 1 }
            Text { anchors.right: parent.right; text: "UP " + P.uptime(h.d.uptime).toUpperCase(); color: h.amber; opacity: 0.55; font.family: h.face; font.pixelSize: 13; font.letterSpacing: 1 } }
    }
    Grid {
        x: 0; y: 110; columns: 2; spacing: 10
        Repeater {
            model: h.boxes
            Rectangle {
                width: (h.width - 10) / 2; height: 96; radius: 10; color: h.glass
                Text { x: 14; y: 10; text: modelData.n; color: h.amber; opacity: 0.75; font.family: h.face; font.pixelSize: 12; font.weight: Font.Bold; font.letterSpacing: 2 }
                Row { x: 14; y: 22; spacing: 3
                    Text { text: modelData.s; color: modelData.f > 85 ? "#ff5a3c" : h.amber; font.family: h.face; font.weight: Font.Bold
                           font.pixelSize: modelData.s.length > 4 ? 30 : 46 }
                    Text { anchors.baseline: parent.children[0].baseline; visible: /^[0-9-]+$/.test(modelData.s); text: "%"; color: h.amber; opacity: 0.7; font.family: h.face; font.pixelSize: 18 } }
                Row {   // the segmented bar
                    x: 14; y: 76; spacing: 3
                    Repeater {
                        id: segbar; property real pf: modelData.f
                        model: 14
                        Rectangle { width: ((h.width - 10) / 2 - 28 - 13 * 3) / 14; height: 8
                                    color: h.amber; opacity: index < Math.round(14 * segbar.pf / 100) ? 0.95 : 0.15 }
                    }
                }
            }
        }
    }
    Rectangle {   // auxiliary power
        x: 0; y: 320; width: parent.width; height: 32; radius: 8; color: h.glass
        Text { x: 14; anchors.verticalCenter: parent.verticalCenter; text: "AUX POWER"; color: h.amber; opacity: 0.8; font.family: h.face; font.pixelSize: 12; font.weight: Font.Bold; font.letterSpacing: 2 }
        Row {
            x: 120; anchors.verticalCenter: parent.verticalCenter; spacing: 3
            Repeater { model: 20; Rectangle { width: (h.width - 134 - 19 * 3) / 20; height: 10; color: h.amber; opacity: index < h.aux ? 0.9 : 0.15 } }
        }
    }
    Timer {   // idle: aux power drains, then recharges
        interval: 450; running: h.motion; repeat: true
        onTriggered: { h.aux += h.auxDir; if (h.aux <= 6) h.auxDir = 1; if (h.aux >= 20) h.auxDir = -1 }
    }
}
