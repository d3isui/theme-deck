import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A runner's HUD: tall readouts for processor, memory, graphics and video memory, each in a bracketed cell with
// a bar; a barcode and the host as a call sign; and a countdown to the next extraction window (the top of the hour).
Item {
    id: t
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#ecffaa"
    property color muted: "#96aacc"
    property color accent: "#deff50"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Teko"
    property date now: new Date()
    implicitWidth: 420
    implicitHeight: col.implicitHeight
    Timer { interval: 1000; running: true; repeat: true; triggeredOnStart: true; onTriggered: t.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property int remain: 3600 - (now.getMinutes() * 60 + now.getSeconds())
    readonly property color onAccent: accent.r * 0.3 + accent.g * 0.59 + accent.b * 0.11 < 0.5 ? "#ffffff" : "#101446"
    function two(n) { return (n < 10 ? "0" : "") + n }

    component Cell: Item {
        property string label: ""
        property string value: ""
        property string unit: ""
        property real fill: 0
        Layout.fillWidth: true; implicitHeight: 92
        Canvas {   // corner brackets
            anchors.fill: parent
            onPaint: { var g = getContext("2d"); g.reset(); g.strokeStyle = t.accent; g.lineWidth = 2; var a = 10, W = width - 1, H = height - 1
                g.beginPath(); g.moveTo(1, a); g.lineTo(1, 1); g.lineTo(a, 1); g.moveTo(W - a, 1); g.lineTo(W, 1); g.lineTo(W, a)
                g.moveTo(W, H - a); g.lineTo(W, H); g.lineTo(W - a, H); g.moveTo(a, H); g.lineTo(1, H); g.lineTo(1, H - a); g.stroke() }
        }
        Text { x: 10; y: 6; text: parent.label; color: t.muted; font.family: t.face; font.pixelSize: 17; font.letterSpacing: 2 }
        Text { x: 10; y: 18; text: parent.value; color: t.text; font.family: t.face; font.pixelSize: 52; font.weight: Font.DemiBold }
        Text { anchors.right: parent.right; anchors.rightMargin: 10; y: 50; text: parent.unit; color: t.muted; font.family: t.face; font.pixelSize: 17 }
        Rectangle { x: 10; y: parent.height - 12; width: parent.width - 20; height: 4; color: t.text; opacity: 0.15 }
        Rectangle { x: 10; y: parent.height - 12; width: (parent.width - 20) * Math.max(0.01, parent.fill / 100); height: 4; color: t.accent }
    }

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 8
        RowLayout {
            Layout.fillWidth: true
            Row {   // barcode
                spacing: 1
                Repeater { model: [3, 1, 2, 1, 1, 3, 2, 1, 1, 2, 3, 1, 2, 1]; Rectangle { width: modelData; height: 26; color: index % 2 ? "transparent" : t.text } }
            }
            Column {
                Layout.leftMargin: 8
                Text { text: "RUNNER // " + String(t.info.host || "unknown").toUpperCase(); color: t.text; font.family: t.face; font.pixelSize: 20; font.letterSpacing: 1 }
                Text { text: Qt.formatDate(t.now, "yyyy-MM-dd").toUpperCase() + "  " + Qt.formatTime(t.now, "HH:mm:ss"); color: t.muted; font.family: t.face; font.pixelSize: 16 }
            }
            Item { Layout.fillWidth: true }
            Text {   // idle: the crosshair snaps a quarter turn every few seconds
                id: cross; text: "+"; color: t.accent; font.family: t.face; font.pixelSize: 40
                RotationAnimation on rotation { id: crossA; running: false; duration: 380; easing.type: Easing.OutBack; direction: RotationAnimation.Clockwise }
                Timer { interval: 6000; running: t.motion; repeat: true; onTriggered: { crossA.from = cross.rotation; crossA.to = cross.rotation + 90; crossA.restart() } }
            }
        }
        GridLayout {
            Layout.fillWidth: true
            columns: 2; columnSpacing: 8; rowSpacing: 8
            Cell { label: "CPU"; value: P.pct(t.d.cpu); unit: "%"; fill: t.v(t.d.cpu) }
            Cell { label: "MEMORY"; value: P.pct(t.d.mem); unit: "%"; fill: t.v(t.d.mem) }
            Cell { visible: P.hasGpu(t.d); label: "GPU"; value: P.pct(t.d.gpu); unit: "%"; fill: t.v(t.d.gpu) }
            Cell { visible: P.hasGpu(t.d); label: "VRAM"; value: P.bytes(t.d.vramUsed, 1); unit: "/ " + P.bytes(t.d.vramTotal, 0); fill: t.v(P.vramPct(t.d)) }
        }
        Rectangle {
            Layout.fillWidth: true; implicitHeight: 36
            color: t.accent
            Text { anchors.left: parent.left; anchors.leftMargin: 10; anchors.verticalCenter: parent.verticalCenter; text: "NEXT EXFIL WINDOW"; color: t.onAccent; font.family: t.face; font.pixelSize: 21; font.weight: Font.DemiBold; font.letterSpacing: 2 }
            Text { anchors.right: parent.right; anchors.rightMargin: 10; anchors.verticalCenter: parent.verticalCenter; text: t.two(Math.floor(t.remain / 60)) + ":" + t.two(t.remain % 60); color: t.onAccent; font.family: t.face; font.pixelSize: 26; font.weight: Font.DemiBold }
        }
        Text { text: "TIME IN ZONE " + P.uptime(t.d.uptime).toUpperCase(); color: t.muted; font.family: t.face; font.pixelSize: 16; font.letterSpacing: 2 }
    }
}
