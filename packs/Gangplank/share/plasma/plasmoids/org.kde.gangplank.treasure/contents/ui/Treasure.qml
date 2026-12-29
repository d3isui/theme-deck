import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// The ship's manifest. Each part of the machine is cargo: a stack of gold coins grows with the processor, barrels
// fill the hold as memory is used, the cannon glows from black to red-hot with the graphics card and powder kegs
// line up for video memory. Ten pieces of each make a full load.
Item {
    id: t
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#34200e"
    property color muted: "#7c5c3c"
    property color accent: "#be5a14"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Rye"
    property date now: new Date()
    implicitWidth: 460
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: t.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    // idle: the newest coin in the plunder glints now and then
    property real glint: 0
    SequentialAnimation {
        id: glintA
        NumberAnimation { target: t; property: "glint"; to: 1; duration: 260; easing.type: Easing.OutQuad }
        NumberAnimation { target: t; property: "glint"; to: 0; duration: 520; easing.type: Easing.InQuad }
    }
    Timer { interval: 6000; running: t.motion; repeat: true; onTriggered: glintA.restart() }
    function n10(x) { return Math.round(v(x) / 10) }

    component Cargo: RowLayout {
        property string label: ""
        property string value: ""
        property int count: 0
        property string kind: "coin"
        Layout.fillWidth: true
        spacing: 8
        Text { text: parent.label; color: t.muted; font.family: t.face; font.pixelSize: 15; Layout.preferredWidth: 96 }
        Row {
            Layout.fillWidth: true
            spacing: kind === "coin" ? -6 : 3
            Repeater {
                model: 10
                Item {
                    width: kind === "barrel" ? 20 : (kind === "keg" ? 18 : 22); height: 26
                    opacity: index < count ? 1 : 0.18
                    Text { visible: kind === "coin" && index === count - 1; z: 2; anchors.centerIn: parent; anchors.horizontalCenterOffset: 5; anchors.verticalCenterOffset: -5
                           text: "✦"; color: "white"; font.pixelSize: 14; opacity: t.glint; scale: 0.6 + 0.6 * t.glint }
                    // coin: gold disc with a dark rim; barrel: staves and hoops; keg: small dark cask with a fuse
                    Rectangle { visible: kind === "coin"; anchors.centerIn: parent; width: 20; height: 20; radius: 10; color: "#ffcc28"; border.color: "#c4840a"; border.width: 2
                        Rectangle { anchors.centerIn: parent; width: 9; height: 9; radius: 5; color: "transparent"; border.color: "#c4840a"; border.width: 1.5 } }
                    Rectangle { visible: kind === "barrel"; anchors.centerIn: parent; width: 18; height: 24; radius: 6; color: "#965a30"; border.color: "#46280e"; border.width: 1.5
                        Rectangle { y: 5; width: parent.width; height: 2.5; color: "#3c3c3c" }
                        Rectangle { y: parent.height - 7.5; width: parent.width; height: 2.5; color: "#3c3c3c" } }
                    Item { visible: kind === "keg"; anchors.fill: parent
                        Rectangle { anchors.bottom: parent.bottom; anchors.horizontalCenter: parent.horizontalCenter; width: 16; height: 18; radius: 4; color: "#3a2a20"; border.color: "#120a06"; border.width: 1.5
                            Text { anchors.centerIn: parent; text: "×"; color: "#e8d0a0"; font.pixelSize: 11 } }
                        Rectangle { x: parent.width / 2 - 1; y: 1; width: 2; height: 8; color: "#d6b270" }
                        Rectangle { x: parent.width / 2 - 2; y: 0; width: 4; height: 4; radius: 2; color: index < count ? "#ff9628" : "transparent" } }
                }
            }
        }
        Text { text: parent.value; color: t.text; font.family: t.face; font.pixelSize: 16; Layout.minimumWidth: 76; horizontalAlignment: Text.AlignRight }
    }

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 8
        RowLayout {
            Layout.fillWidth: true
            Text { text: Qt.formatTime(t.now, "h:mm"); color: t.text; font.family: t.face; font.pixelSize: 54 }
            Item { Layout.fillWidth: true }
            Column {
                Text { anchors.right: parent.right; text: "SHIP'S LOG"; color: t.accent; font.family: t.face; font.pixelSize: 14; font.letterSpacing: 2 }
                Text { anchors.right: parent.right; text: Qt.formatDate(t.now, "ddd d MMM"); color: t.text; font.family: t.face; font.pixelSize: 20 }
            }
        }
        Canvas {   // a length of rope
            Layout.fillWidth: true; height: 7
            onWidthChanged: requestPaint()
            onPaint: {
                var g = getContext("2d"); g.reset()
                g.fillStyle = "#d6b270"; g.fillRect(0, 0, width, 7)
                g.fillStyle = "#96743e"
                for (var k = 0; k < width; k += 8) { g.beginPath(); g.moveTo(k, 7); g.lineTo(k + 4, 0); g.lineTo(k + 6.5, 0); g.lineTo(k + 2.5, 7); g.fill() }
            }
        }
        Cargo { label: "Plunder"; value: P.pct(t.d.cpu) + "%"; count: t.n10(t.d.cpu); kind: "coin" }
        Cargo { label: "The hold"; value: P.pct(t.d.mem) + "%"; count: t.n10(t.d.mem); kind: "barrel" }
        RowLayout {   // the cannon: barrel shading from cold iron to red hot
            visible: P.hasGpu(t.d)
            Layout.fillWidth: true; spacing: 8
            Text { text: "Cannon"; color: t.muted; font.family: t.face; font.pixelSize: 15; Layout.preferredWidth: 96 }
            Item {
                Layout.fillWidth: true; height: 26
                readonly property real heat: t.v(t.d.gpu) / 100
                Rectangle { x: 0; y: 4; width: parent.width - 20; height: 18; radius: 9; color: "#2a2a2e" }
                Rectangle {   // heat creeping up the barrel from the breech, cold iron to red hot
                    x: 0; y: 4; height: 18; radius: 9; width: Math.max(18, (parent.width - 20) * parent.heat)
                    color: Qt.rgba(0.55 + 0.45 * parent.heat, 0.22 + 0.28 * (1 - parent.heat), 0.08, 1)
                    Rectangle { x: 4; y: 3; width: parent.width - 8; height: 4; radius: 2; color: "white"; opacity: 0.25 }
                }
                Rectangle { x: parent.width - 24; y: 1; width: 8; height: 24; radius: 3; color: "#1a1a1e" }
                Rectangle { x: -4; y: 8; width: 10; height: 10; radius: 5; color: "#1a1a1e" }
            }
            Text { text: P.pct(t.d.gpu) + "%"; color: t.text; font.family: t.face; font.pixelSize: 16; Layout.minimumWidth: 76; horizontalAlignment: Text.AlignRight }
        }
        Cargo { visible: P.hasGpu(t.d); label: "Powder"; value: P.vram(t.d).replace(/\.0G/g, "G"); count: t.n10(P.vramPct(t.d)); kind: "keg" }
    }
}
