import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// Three candy rolls. Each roll holds ten tablets; the ones still there are the headroom you have left.
Item {
    id: c
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#4e3c5c"
    property color muted: "#988ca2"
    property color accent: "#f08cb4"
    property color link: "#705ccc"
    property color neutral: "#e8a046"
    property color negative: "#e25676"
    property color positive: "#60b07c"
    property string face: "Fredoka"
    readonly property var tabs: ["#fab0c8", "#faf8ee", "#fae28c", "#fac088", "#ccb0e8", "#acdeb0"]
    property date now: new Date()
    implicitWidth: 400
    implicitHeight: col.implicitHeight
    Timer { interval: 10000; running: true; repeat: true; triggeredOnStart: true; onTriggered: c.now = new Date() }

    property real wob: 0
    SequentialAnimation {
        id: wobA
        NumberAnimation { target: c; property: "wob"; to: -12; duration: 120 }
        NumberAnimation { target: c; property: "wob"; to: 10; duration: 160 }
        NumberAnimation { target: c; property: "wob"; to: -6; duration: 140 }
        NumberAnimation { target: c; property: "wob"; to: 0; duration: 180; easing.type: Easing.OutQuad }
    }
    Timer { interval: 7000; running: c.motion; repeat: true; onTriggered: wobA.restart() }
    function remain(v) { return isFinite(v) ? Math.max(0, Math.min(10, Math.round((100 - v) / 10))) : 10 }

    component Roll: ColumnLayout {
        id: r
        property string name: ""
        property real v: NaN
        property int n: c.remain(v)
        Layout.fillWidth: true; spacing: 4
        RowLayout {
            Text { text: r.name; color: c.text; font.family: c.face; font.pixelSize: 16; font.weight: Font.DemiBold }
            Item { Layout.fillWidth: true }
            Text { text: r.n + " of 10 left"; color: c.muted; font.family: c.face; font.pixelSize: 14 }
        }
        Item {
            Layout.fillWidth: true; implicitHeight: 40
            // crimped cellophane ends
            Repeater {
                model: 2
                Canvas {
                    width: 18; height: 40; x: index === 0 ? 0 : parent.width - 18
                    onPaint: {
                        var g = getContext("2d"); g.reset(); g.fillStyle = Qt.rgba(1, 1, 1, 0.65); g.strokeStyle = Qt.rgba(c.text.r, c.text.g, c.text.b, 0.3)
                        g.beginPath()
                        if (index === 0) { g.moveTo(18, 2); for (var y = 2; y <= 38; y += 4) { g.lineTo(0, y + 2); g.lineTo(7, y + 4) } g.lineTo(18, 38) }
                        else { g.moveTo(0, 2); for (var y2 = 2; y2 <= 38; y2 += 4) { g.lineTo(18, y2 + 2); g.lineTo(11, y2 + 4) } g.lineTo(0, 38) }
                        g.closePath(); g.fill(); g.stroke()
                    }
                }
            }
            Rectangle { x: 16; y: 2; width: parent.width - 32; height: 36; radius: 6; color: Qt.rgba(1, 1, 1, 0.35); border.color: Qt.rgba(c.text.r, c.text.g, c.text.b, 0.25) }
            Row {
                x: 20; y: 4; spacing: 2
                Repeater {
                    model: 10
                    Rectangle {
                        width: (r.width - 40 - 18) / 10; height: 32; radius: width / 2.4
                        readonly property bool here: index < r.n
                        color: here ? c.tabs[index % c.tabs.length] : "transparent"
                        border.color: here ? Qt.darker(color, 1.12) : Qt.rgba(c.text.r, c.text.g, c.text.b, 0.18)
                        border.width: here ? 1 : 1
                        opacity: here ? 1 : 0.7
                        rotation: here && index === r.n - 1 ? c.wob : 0   // idle: the last tablet left wobbles
                        Rectangle { visible: parent.here; width: 2; height: parent.height - 10; anchors.centerIn: parent; color: Qt.darker(parent.color, 1.08); radius: 1 }
                    }
                }
            }
        }
    }

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 12
        RowLayout {
            Text { text: Qt.formatTime(c.now, "h:mm"); color: c.text; font.family: c.face; font.pixelSize: 44; font.weight: Font.DemiBold }
            Text { text: Qt.formatTime(c.now, "AP").toLowerCase() + "\n" + Qt.formatDate(c.now, "ddd d MMM").toLowerCase(); color: c.muted; font.family: c.face; font.pixelSize: 14; lineHeight: 1.1 }
        }
        Roll { name: "processor"; v: Number(c.d.cpu) }
        Roll { name: "memory"; v: Number(c.d.mem) }
        Roll { name: "disk"; v: Number(c.d.disk) }
        Roll { name: "graphics"; v: Number(c.d.gpu); visible: P.hasGpu(c.d) }
        Roll { name: "video memory · " + P.vram(c.d); v: P.vramPct(c.d); visible: P.hasGpu(c.d) }
    }
}
