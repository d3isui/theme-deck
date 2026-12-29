import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A poster: the time set large in a geometric face, and three primary shapes that grow with load.
Item {
    id: c
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#181614"
    property color muted: "#6c665e"
    property color accent: "#164da0"
    property color link: "#164da0"
    property color neutral: "#ce9200"
    property color negative: "#cd281c"
    property color positive: "#1e7846"
    property color red: negative
    property color yellow: neutral
    property color blue: link
    property string face: "Jost"
    property date now: new Date()
    implicitWidth: 380
    implicitHeight: col.implicitHeight
    Timer { interval: 1000; running: true; repeat: true; triggeredOnStart: true; onTriggered: { c.now = new Date(); if (c.motion) c.beat = !c.beat } }
    property bool beat: true   // idle: the red dot between hours and minutes beats with the seconds

    function sz(v) { return 30 + 66 * Math.max(0, Math.min(1, (isFinite(v) ? v : 0) / 100)) }
    readonly property real cpu: Number(d.cpu)
    readonly property real mem: Number(d.mem)
    readonly property real disk: Number(d.disk)
    readonly property real gpu: Number(d.gpu)
    readonly property bool hasGpu: P.hasGpu(d)

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 6
        RowLayout {
            spacing: 0
            Text { text: Qt.formatTime(c.now, "hh"); color: c.text; font.family: c.face; font.pixelSize: 84; font.weight: Font.Bold; lineHeight: 0.8 }
            Rectangle { Layout.alignment: Qt.AlignVCenter; width: 14; height: 14; radius: 7; color: c.red; Layout.leftMargin: 6; Layout.rightMargin: 6; opacity: c.beat ? 1 : 0.35 }
            Text { text: Qt.formatTime(c.now, "mm"); color: c.text; font.family: c.face; font.pixelSize: 84; font.weight: Font.Light; lineHeight: 0.8 }
        }
        Rectangle { Layout.fillWidth: true; height: 4; color: c.text }
        Text { text: Qt.formatDate(c.now, "dddd d.MM").toLowerCase(); color: c.text; font.family: c.face; font.pixelSize: 18; font.weight: Font.Medium; font.letterSpacing: 2 }
        Item { implicitHeight: 6 }
        // shapes stand on a baseline, sized by load
        Item {
            Layout.fillWidth: true; implicitHeight: 104
            Rectangle { anchors.bottom: parent.bottom; width: parent.width; height: 3; color: c.text }
            Row {
                anchors.bottom: parent.bottom; anchors.bottomMargin: 3
                spacing: 18
                Rectangle {
                    width: c.sz(c.cpu); height: width; radius: width / 2; color: c.red
                    Behavior on width { NumberAnimation { duration: 600; easing.type: Easing.OutBack } }
                }
                Rectangle {
                    width: c.sz(c.mem); height: width; color: c.yellow
                    Behavior on width { NumberAnimation { duration: 600; easing.type: Easing.OutBack } }
                }
                Canvas {
                    id: tri
                    width: c.sz(c.disk); height: width
                    onWidthChanged: requestPaint()
                    onPaint: {
                        var g = getContext("2d"); g.reset(); g.fillStyle = c.blue
                        g.beginPath(); g.moveTo(0, height); g.lineTo(width / 2, 0); g.lineTo(width, height); g.closePath(); g.fill()
                    }
                    Behavior on width { NumberAnimation { duration: 600; easing.type: Easing.OutBack } }
                }
                Canvas {   // graphics: a half disc standing on its flat side
                    visible: c.hasGpu
                    width: c.sz(c.gpu); height: width / 2
                    onWidthChanged: requestPaint()
                    onPaint: {
                        var g = getContext("2d"); g.reset(); g.fillStyle = c.text
                        g.beginPath(); g.moveTo(0, height); g.arc(width / 2, height, width / 2, Math.PI, 0); g.closePath(); g.fill()
                    }
                    Behavior on width { NumberAnimation { duration: 600; easing.type: Easing.OutBack } }
                }
            }
        }
        RowLayout {
            spacing: 22
            Repeater {
                model: [["cpu", c.cpu, c.red], ["memory", c.mem, c.yellow], ["disk", c.disk, c.blue]].concat(c.hasGpu ? [["gpu", c.gpu, c.text]] : [])
                RowLayout {
                    spacing: 6
                    Rectangle { width: 10; height: 10; color: modelData[2] }
                    Text { text: modelData[0]; color: c.muted; font.family: c.face; font.pixelSize: 14 }
                    Text { text: isFinite(modelData[1]) ? Math.round(modelData[1]) : "–"; color: c.text; font.family: c.face; font.pixelSize: 15; font.weight: Font.Bold }
                }
            }
        }
        Text { visible: c.hasGpu; text: "video memory " + P.vram(c.d); color: c.muted; font.family: c.face; font.pixelSize: 14; font.letterSpacing: 1 }
    }
}
