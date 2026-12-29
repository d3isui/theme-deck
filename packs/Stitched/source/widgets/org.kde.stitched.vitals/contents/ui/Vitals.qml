import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// The patient chart clipped to the foot of the bed. The heart monitor beats with processor load, "brains"
// is memory, the neck bolts carry the graphics card's charge, and reanimated is how long it's been up.
Item {
    id: v
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#1c1630"
    property color muted: "#5e6078"
    property color accent: "#8446c2"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Creepster"
    property date now: new Date()
    readonly property color pink: "#f0468c"
    readonly property color mint: "#9ed68e"
    implicitWidth: 420
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: v.now = new Date() }
    function n(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property real cpu: n(d.cpu)
    readonly property string status: cpu < 10 ? "FLATLINING (IDLE)" : cpu < 50 ? "STABLE-ISH" : cpu < 85 ? "TWITCHING" : "RAMPAGING"
    property real phase: 0
    Timer {   // stepped (about 12 a second) instead of a full-speed animation: a Canvas redraw is not free
        interval: 83; repeat: true; running: (v.visible) && v.motion
        onTriggered: { var lo = 0, span = (1) - lo; v.phase = lo + ((v.phase - lo) + span * 83 / (Math.max(500, 2600 - v.cpu * 20))) % span }
    }
    onPhaseChanged: ecg.requestPaint()

    component Row2: RowLayout {
        property string k: ""
        property string val: ""
        property real bar: NaN
        property color tint: v.accent
        Layout.fillWidth: true
        spacing: 10
        Text { text: parent.k; color: v.muted; font.family: v.face; font.pixelSize: 17; Layout.preferredWidth: 118 }
        Item {
            Layout.fillWidth: true; implicitHeight: 12; visible: isFinite(parent.bar)
            Rectangle { anchors.fill: parent; radius: 6; color: v.text; opacity: 0.1 }
            Rectangle { height: parent.height; radius: 6; width: parent.width * Math.max(0.02, Math.min(1, parent.parent.bar / 100)); color: parent.parent.tint }
            Repeater {   // stitches across the bar
                model: 8
                Rectangle { x: (index + 0.5) * parent.width / 8 - 1; y: -3; width: 2; height: 18; color: v.text; opacity: 0.35 }
            }
        }
        Item { Layout.fillWidth: true; visible: !isFinite(parent.bar) }
        Text { text: parent.val; color: v.text; font.family: v.face; font.pixelSize: 18; horizontalAlignment: Text.AlignRight; Layout.minimumWidth: 60 }
    }

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 6
        RowLayout {
            Layout.fillWidth: true
            Text { text: "PATIENT: " + String(v.info.host || "unknown").toUpperCase(); color: v.text; font.family: v.face; font.pixelSize: 22 }
            Item { Layout.fillWidth: true }
            Text { text: Qt.formatTime(v.now, "h:mm"); color: v.text; font.family: v.face; font.pixelSize: 30 }
        }
        Text { text: "STATUS: " + v.status; color: v.cpu >= 85 ? v.pink : v.accent; font.family: v.face; font.pixelSize: 16 }
        Canvas {   // the heart monitor
            id: ecg
            Layout.fillWidth: true; height: 70
            onPaint: {
                var g = getContext("2d"); g.reset()
                g.strokeStyle = v.text; g.globalAlpha = 0.12; g.lineWidth = 1
                for (var gx = 0; gx < width; gx += 14) { g.beginPath(); g.moveTo(gx, 0); g.lineTo(gx, height); g.stroke() }
                g.globalAlpha = 1; g.strokeStyle = v.mint; g.lineWidth = 3; g.lineJoin = "round"
                g.beginPath()
                var amp = 6 + v.cpu * 0.26, mid = height / 2, beat = 120
                for (var x = 0; x <= width; x += 2) {
                    var t = ((x / beat) + v.phase) % 1, y = mid
                    if (t > 0.40 && t < 0.45) y = mid + amp * 0.3
                    else if (t >= 0.45 && t < 0.5) y = mid - amp
                    else if (t >= 0.5 && t < 0.55) y = mid + amp * 0.6
                    if (x === 0) g.moveTo(x, y); else g.lineTo(x, y)
                }
                g.stroke()
            }
        }
        Row2 { k: "PULSE"; val: P.pct(v.d.cpu) + "%"; bar: v.cpu; tint: v.mint }
        Row2 { k: "BRAINS"; val: P.pct(v.d.mem) + "%"; bar: v.n(v.d.mem); tint: v.accent }
        Row2 { k: "BOLT CHARGE"; val: P.pct(v.d.gpu) + "%"; bar: v.n(v.d.gpu); tint: v.pink; visible: P.hasGpu(v.d) }
        Row2 { k: "BOLT MEMORY"; val: P.vram(v.d); bar: P.vramPct(v.d); tint: v.pink; visible: P.hasGpu(v.d) }
        Row2 { k: "BODY TEMP"; val: P.temp(v.d.cpuTemp) }
        Row2 { k: "REANIMATED"; val: P.uptime(v.d.uptime) }
    }
}
