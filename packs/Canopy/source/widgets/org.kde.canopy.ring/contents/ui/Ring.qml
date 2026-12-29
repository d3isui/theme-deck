import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A ring of readings that turns by itself, one step every few seconds (click to turn it yourself). The reading at
// the top of the ring is the chosen one: its name and value are carved large in the middle.
Item {
    id: r
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#eaf0d6"
    property color muted: "#98ac8c"
    property color accent: "#deb852"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Cinzel"
    property date now: new Date()
    readonly property color gold: "#deb852"
    implicitWidth: 420
    implicitHeight: col.implicitHeight
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: r.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property var items: [
        { n: "Processor", s: P.pct(d.cpu) + "%", f: v(d.cpu), c: "#dc4028", g: "C" },
        { n: "Memory", s: P.pct(d.mem) + "%", f: v(d.mem), c: "#5aa046", g: "M" }
    ].concat(P.hasGpu(d) ? [
        { n: "Graphics", s: P.pct(d.gpu) + "%", f: v(d.gpu), c: "#4a96c8", g: "G" },
        { n: "Video memory", s: P.vram(d), f: v(P.vramPct(d)), c: "#7a6ad0", g: "V" }] : []).concat([
        { n: "Disk", s: P.pct(d.disk) + "%", f: v(d.disk), c: "#b08a3c", g: "D" },
        { n: "Heat", s: P.temp(d.cpuTemp), f: v(d.cpuTemp), c: "#e8823c", g: "H" },
        { n: "Awake", s: P.uptime(d.uptime), f: 0, c: "#c8b47a", g: "U" },
        { n: "Time", s: Qt.formatTime(now, "h:mm"), f: 0, c: "#deb852", g: "T" }])
    property int sel: 0
    property real turn: 0
    Behavior on turn { NumberAnimation { duration: 700; easing.type: Easing.InOutCubic } }
    Timer { interval: 4000; running: r.visible && r.motion; repeat: true; onTriggered: r.step() }
    function step() { sel = (sel + 1) % items.length; turn = -sel * 360 / items.length }

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 6
        Item {
            Layout.alignment: Qt.AlignHCenter
            width: 300; height: 300
            MouseArea { anchors.fill: parent; onClicked: r.step() }
            Rectangle { anchors.centerIn: parent; width: 236; height: 236; radius: 118; color: "transparent"; border.color: r.gold; border.width: 2; opacity: 0.6 }
            Rectangle { anchors.centerIn: parent; width: 226; height: 226; radius: 113; color: "transparent"; border.color: r.gold; border.width: 1; opacity: 0.35 }
            Repeater {
                model: r.items.length
                Item {
                    readonly property real a: (index * 360 / r.items.length + r.turn - 90) * Math.PI / 180
                    readonly property bool chosen: index === r.sel
                    x: 150 + 118 * Math.cos(a) - width / 2; y: 150 + 118 * Math.sin(a) - height / 2
                    width: chosen ? 56 : 44; height: width
                    Behavior on width { NumberAnimation { duration: 300 } }
                    Rectangle { anchors.fill: parent; radius: width / 2; color: r.items[index].c; border.color: r.gold; border.width: parent.chosen ? 3 : 2 }
                    Text { anchors.centerIn: parent; text: r.items[index].g; color: "white"; font.family: r.face; font.pixelSize: parent.width * 0.42; font.weight: Font.Bold }
                }
            }
            Column {
                anchors.centerIn: parent
                spacing: 2
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: r.items[r.sel].n.toUpperCase(); color: r.gold; font.family: r.face; font.pixelSize: 16; font.weight: Font.DemiBold; font.letterSpacing: 2 }
                Text { anchors.horizontalCenter: parent.horizontalCenter; text: r.items[r.sel].s; color: r.text; font.family: r.face; font.pixelSize: r.items[r.sel].s.length > 8 ? 24 : 40; font.weight: Font.Bold }
                Rectangle { anchors.horizontalCenter: parent.horizontalCenter; visible: r.items[r.sel].f > 0; width: 120; height: 4; radius: 2; color: Qt.rgba(r.text.r, r.text.g, r.text.b, 0.15)
                    Rectangle { width: parent.width * r.items[r.sel].f / 100; height: parent.height; radius: 2; color: r.items[r.sel].c } }
            }
        }
        Text { Layout.alignment: Qt.AlignHCenter; text: Qt.formatDate(r.now, "dddd · d MMMM"); color: r.muted; font.family: r.face; font.pixelSize: 15; font.weight: Font.DemiBold; font.letterSpacing: 1 }
    }
}
