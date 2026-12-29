import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// This week's cover. The time is the masthead (fat yellow slab capitals in a black outline on a red band), an issue
// strip gives the volume, the number (day of the year) and the price, and each reading is a lurid headline whose
// adjective gets worse as the number climbs.
Item {
    id: c
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#f6ecd6"
    property color muted: "#b09c88"
    property color accent: "#ffd60a"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Alfa Slab One"
    property date now: new Date()
    readonly property color red: "#ce2c28"
    readonly property color yel: "#ffd60a"
    implicitWidth: 440
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: c.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    function hype(f) { return f > 85 ? "RUNS WILD" : (f > 65 ? "SWEATS IT OUT" : (f > 40 ? "GETS BUSY" : (f > 15 ? "KEEPS COOL" : "LIES LOW"))) }
    readonly property int doy: Math.floor((now - new Date(now.getFullYear(), 0, 0)) / 86400000)
    readonly property var heads: [
        { who: "THE PROCESSOR", f: v(d.cpu), s: P.pct(d.cpu) + "%" },
        { who: "MEMORY", f: v(d.mem), s: P.pct(d.mem) + "%" }
    ].concat(P.hasGpu(d) ? [
        { who: "THE GRAPHICS CARD", f: v(d.gpu), s: P.pct(d.gpu) + "%" },
        { who: "VIDEO MEMORY", f: v(P.vramPct(d)), s: P.vram(d) }] : [])

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 6
        Rectangle {
            Layout.fillWidth: true; implicitHeight: 92; color: c.red
            Repeater { model: [[30, 10, 40], [210, 70, 26], [330, 18, 50]]; Rectangle { x: modelData[0]; y: modelData[1]; width: modelData[2]; height: 2; color: "white"; opacity: 0.35 } }
            Text { id: mast; x: 16; y: 6; text: Qt.formatTime(c.now, "h:mm"); color: c.yel; font.family: c.face; font.pixelSize: 70; style: Text.Outline; styleColor: "#100c0a" }
            Rectangle {   // the price roundel
                id: roundel
                anchors.right: parent.right; anchors.rightMargin: 14; anchors.verticalCenter: parent.verticalCenter
                SequentialAnimation on rotation {   // idle: the price sticker wobbles now and then
                    id: wobA; running: false
                    NumberAnimation { to: -12; duration: 110 } NumberAnimation { to: 9; duration: 150 }
                    NumberAnimation { to: -5; duration: 130 } NumberAnimation { to: 0; duration: 220; easing.type: Easing.OutQuad }
                }
                Timer { interval: 7500; running: c.motion; repeat: true; onTriggered: wobA.restart() }
                width: 64; height: 64; radius: 32; color: c.yel; border.color: "#100c0a"; border.width: 2
                Text { anchors.centerIn: parent; text: "10¢"; color: "#100c0a"; font.family: c.face; font.pixelSize: 24 }
            }
        }
        Rectangle {
            Layout.fillWidth: true; implicitHeight: 24; color: "#100c0a"
            Text { x: 10; anchors.verticalCenter: parent.verticalCenter; text: "VOL. " + (c.now.getFullYear() - 1999) + "  ·  NO. " + c.doy; color: c.yel; font.family: c.face; font.pixelSize: 13 }
            Text { anchors.right: parent.right; anchors.rightMargin: 10; anchors.verticalCenter: parent.verticalCenter; text: Qt.formatDate(c.now, "dddd d MMMM").toUpperCase(); color: "#f6ecd6"; font.family: c.face; font.pixelSize: 13 }
        }
        Repeater {
            model: c.heads
            ColumnLayout {
                Layout.fillWidth: true; spacing: 0
                RowLayout {
                    Layout.fillWidth: true
                    Text { text: modelData.who + " " + c.hype(modelData.f) + "!"; color: modelData.f > 85 ? c.red : c.text; font.family: c.face; font.pixelSize: 17; Layout.fillWidth: true; elide: Text.ElideRight }
                    Rectangle { color: c.yel; border.color: "#100c0a"; border.width: 1.5; implicitWidth: num.implicitWidth + 12; implicitHeight: 24; rotation: -3
                        Text { id: num; anchors.centerIn: parent; text: modelData.s; color: "#100c0a"; font.family: c.face; font.pixelSize: 15 } }
                }
                Item { Layout.fillWidth: true; implicitHeight: 5
                    Rectangle { width: parent.width * Math.max(0.02, modelData.f / 100); height: 5; color: c.red } }
            }
        }
    }
}
