import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// The side of the cereal box. Calories are processor load (ten per percent), sugar is memory, food colouring is
// the graphics card and its memory, sodium is the disk, and "best before" counts down from how long it's been up.
Item {
    id: n
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#161010"
    property color muted: "#6e605a"
    property color accent: "#e22426"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Luckiest Guy"
    property date now: new Date()
    readonly property color ink: "#161012"
    readonly property color paper: "#ffffff"
    implicitWidth: 360
    implicitHeight: box.implicitHeight + 8
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: n.now = new Date() }
    function pc(x) { x = Number(x); return isFinite(x) ? Math.round(Math.max(0, Math.min(100, x))) + "%" : "--" }
    readonly property var rows: [
        { k: "Sugar", sub: "(memory)", v: P.bytes(d.memUsed, 1), dv: pc(d.mem), bold: true },
        { k: "Sodium", sub: "(disk)", v: P.bytes(d.diskUsed, 0), dv: pc(d.disk), bold: true },
        { k: "Swap", sub: "", v: P.bytes(d.swapUsed, 1), dv: Number(d.swapTotal) > 0 ? pc(100 * d.swapUsed / d.swapTotal) : "0%", bold: false, indent: true }
    ].concat(P.hasGpu(d) ? [
        { k: "Food Colouring", sub: "(gpu)", v: pc(d.gpu), dv: pc(d.gpu), bold: true },
        { k: "Artificial Colours", sub: "(vram)", v: P.vram(d), dv: pc(P.vramPct(d)), bold: false, indent: true }] : []).concat([
        { k: "Heat", sub: "", v: P.temp(d.cpuTemp), dv: "", bold: true }])

    Rectangle {   // the label: white, a heavy ink border
        id: box
        x: 4; y: 4; width: parent.width - 8
        implicitHeight: lab.implicitHeight + 20
        color: n.paper; border.color: n.ink; border.width: 3; radius: 2
        ColumnLayout {
            id: lab
            x: 10; y: 10; width: parent.width - 20
            spacing: 2
            Text { text: "Nutrition Facts"; color: n.ink; font.family: n.face; font.pixelSize: 34 }
            Text { text: "Serving size 1 machine (" + String(n.info.host || "yours") + ")"; color: n.ink; font.pixelSize: 13 }
            Rectangle { Layout.fillWidth: true; height: 9; color: n.ink }
            Text { text: "Amount per serving"; color: n.ink; font.pixelSize: 12; font.bold: true }
            RowLayout {
                Layout.fillWidth: true
                Text { text: "Calories"; color: n.ink; font.family: n.face; font.pixelSize: 26 }
                Item { Layout.fillWidth: true }
                Text {   // idle: the calorie count fizzes now and then
                    id: cal; transformOrigin: Item.Right
                    SequentialAnimation { id: fizzA
                        NumberAnimation { target: cal; property: "scale"; to: 1.18; duration: 120; easing.type: Easing.OutQuad }
                        NumberAnimation { target: cal; property: "scale"; to: 1; duration: 420; easing.type: Easing.OutElastic } }
                    Timer { interval: 8000; running: n.motion; repeat: true; onTriggered: fizzA.restart() }
                    text: isFinite(Number(n.d.cpu)) ? Math.round(n.d.cpu * 10) : "--"; color: "#e22426"; font.family: n.face; font.pixelSize: 30 }
            }
            Rectangle { Layout.fillWidth: true; height: 4; color: n.ink }
            RowLayout { Layout.fillWidth: true
                Item { Layout.fillWidth: true }
                Text { text: "% Daily Value*"; color: n.ink; font.pixelSize: 12; font.bold: true } }
            Repeater {
                model: n.rows
                ColumnLayout {
                    Layout.fillWidth: true; spacing: 2
                    Rectangle { Layout.fillWidth: true; height: 1; color: n.ink }
                    RowLayout {
                        Layout.fillWidth: true
                        Text { Layout.leftMargin: modelData.indent ? 16 : 0; text: modelData.k; color: n.ink; font.pixelSize: 14; font.bold: modelData.bold }
                        Text { text: modelData.sub + "  " + modelData.v; color: n.ink; font.pixelSize: 14 }
                        Item { Layout.fillWidth: true }
                        Text { text: modelData.dv; color: n.ink; font.pixelSize: 14; font.bold: true }
                    }
                }
            }
            Rectangle { Layout.fillWidth: true; height: 9; color: n.ink; Layout.topMargin: 2 }
            Text { text: "Best enjoyed at " + Qt.formatTime(n.now, "h:mm AP") + " · up " + P.uptime(n.d.uptime); color: n.ink; font.pixelSize: 12 }
            Text { Layout.fillWidth: true; wrapMode: Text.WordWrap; text: "* Part of a complete breakfast. Contains bits."; color: n.muted; font.pixelSize: 11; font.italic: true }
        }
    }
}
