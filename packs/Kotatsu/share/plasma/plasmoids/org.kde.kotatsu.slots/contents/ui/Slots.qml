import QtQuick
import "../code/parse.js" as P

// The family console under the warm table. The clock in Mochiy Pop One; below it a cream console with a maroon lip and a
// gold faceplate, and four cartridges standing in its slot, each pulled up as far as its reading: processor, memory,
// graphics load and video memory used / total (disk and swap when there's no graphics card). The power light breathes.
Item {
    id: k
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#3e161a"
    property color muted: "#84645c"
    property color accent: "#a01e2b"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Mochiy Pop One"
    property date now: new Date()
    readonly property color cream: "#f1ece0"
    readonly property color maroon: "#a01e2b"
    readonly property color deep: "#5c0e16"
    readonly property color gold: "#c9a25a"
    implicitWidth: 440
    implicitHeight: 392
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: k.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var carts: [
        { n: "processor", c: "#e0b23c", l: "#fff4cc", f: v(d.cpu), s: P.pct(d.cpu) + "%" },
        { n: "memory", c: "#c8343c", l: "#ffe0dc", f: v(d.mem), s: P.pct(d.mem) + "%" },
        gpu ? { n: "graphics", c: "#2f5fae", l: "#dce8ff", f: v(d.gpu), s: P.pct(d.gpu) + "%" }
            : { n: "disk", c: "#2f5fae", l: "#dce8ff", f: v(d.disk), s: P.pct(d.disk) + "%" },
        gpu ? { n: "video memory", c: "#2a2626", l: "#ece6dc", f: v(P.vramPct(d)), s: P.vram(d) }
            : { n: "swap", c: "#2a2626", l: "#ece6dc", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) }
    ]

    Text { x: 2; y: -8; text: Qt.formatTime(k.now, "h:mm"); color: k.text; font.family: k.face; font.pixelSize: 58 }
    Column {
        anchors.right: parent.right; anchors.rightMargin: 2; y: 6; spacing: 2
        Text { anchors.right: parent.right; text: Qt.formatDate(k.now, "dddd"); color: k.text; font.family: k.face; font.pixelSize: 17 }
        Text { anchors.right: parent.right; text: Qt.formatDate(k.now, "d MMMM"); color: k.muted; font.family: k.face; font.pixelSize: 14 }
    }

    // the cartridges, standing in the slot (drawn before the console so the console's lip hides their feet)
    Item {
        id: bay
        x: 34; y: 72; width: parent.width - 68; height: 200
        Repeater {
            model: k.carts
            Item {
                width: bay.width / 4; height: bay.height
                x: index * width
                property real lift: 44 + 140 * modelData.f / 100
                Behavior on lift { enabled: k.motion; NumberAnimation { duration: 700; easing.type: Easing.OutCubic } }
                Rectangle {   // the cartridge shell
                    id: shell
                    anchors.horizontalCenter: parent.horizontalCenter
                    width: parent.width - 18; height: parent.lift + 14; y: parent.height - parent.lift
                    radius: 6; color: modelData.c
                    border.color: Qt.darker(modelData.c, 1.6); border.width: 1.5
                    Rectangle { x: 5; y: 6; width: parent.width - 10; height: 3; radius: 1.5; color: Qt.lighter(modelData.c, 1.35); opacity: 0.8 }
                    Rectangle {   // the label sticker carries the reading
                        x: 6; y: 14; width: parent.width - 12; height: Math.min(36, parent.height - 22); radius: 3
                        color: modelData.l; visible: height > 14
                        Text { anchors.centerIn: parent; text: modelData.s.replace(" / ", "\n/ "); color: "#2a1012"; font.family: k.face
                               font.pixelSize: modelData.s.length > 6 ? 11 : 16; lineHeight: 0.92
                               horizontalAlignment: Text.AlignHCenter }
                    }
                    Repeater {   // grip ridges
                        id: ridges; property color pc: modelData.c
                        model: 3
                        Rectangle { x: 8; y: shell.height - 34 + index * 6; width: shell.width - 16; height: 2; radius: 1
                                    color: Qt.darker(ridges.pc, 1.25); visible: shell.height > 70 }
                    }
                }
            }
        }
    }

    // the console: a maroon top with the slot, a cream body and a gold faceplate
    Rectangle {
        id: top_
        x: 14; y: 262; width: parent.width - 28; height: 22; radius: 8; color: k.maroon
        Rectangle { x: 18; y: 4; width: parent.width - 36; height: 6; radius: 3; color: k.deep }
    }
    Rectangle {
        x: 14; y: 278; width: parent.width - 28; height: 62; radius: 10; color: k.cream
        border.color: Qt.rgba(0.36, 0.06, 0.09, 0.35); border.width: 1
        Rectangle {   // the gold faceplate
            x: 18; y: 12; width: parent.width - 36; height: 36; radius: 5; color: k.gold
            Rectangle { x: 0; y: parent.height - 5; width: parent.width; height: 5; radius: 2; color: Qt.darker(k.gold, 1.25) }
            Text { anchors.left: parent.left; anchors.leftMargin: 14; anchors.verticalCenter: parent.verticalCenter
                   text: "load " + String(k.d.load || "0").split(" ")[0] + "   ·   up " + P.uptime(k.d.uptime); color: k.deep; font.family: k.face; font.pixelSize: 13 }
            Row {   // power: a red light that breathes
                anchors.right: parent.right; anchors.rightMargin: 12; anchors.verticalCenter: parent.verticalCenter; spacing: 6
                Text { text: "power"; color: k.deep; font.family: k.face; font.pixelSize: 11; anchors.verticalCenter: parent.verticalCenter }
                Rectangle {
                    id: led; width: 10; height: 10; radius: 5; color: "#ff3b2e"; border.color: k.deep; border.width: 1
                    SequentialAnimation on opacity {
                        running: k.motion; loops: Animation.Infinite
                        NumberAnimation { to: 0.45; duration: 1800; easing.type: Easing.InOutSine }
                        NumberAnimation { to: 1.0; duration: 1800; easing.type: Easing.InOutSine }
                    }
                }
            }
        }
    }

    Row {   // what each cartridge measures
        x: 34; y: 350; width: parent.width - 68
        Repeater {
            model: k.carts
            Text { width: (k.width - 68) / 4; horizontalAlignment: Text.AlignHCenter; text: modelData.n; color: k.muted
                   font.family: k.face; font.pixelSize: 12 }
        }
    }
}
