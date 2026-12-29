import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A platform board: each line is a part of your system, with its route bullet, and the service status at the foot.
Item {
    id: a
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text; property color muted; property color accent; property color link
    property color neutral; property color negative; property color positive
    property string face: "Public Sans"
    property date now: new Date()
    implicitWidth: 460
    implicitHeight: board.implicitHeight
    Timer { interval: 1000; running: true; repeat: true; triggeredOnStart: true; onTriggered: a.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.round(x) : NaN }
    function rate(b) { b = Number(b); if (!isFinite(b)) return "—"; if (b > 1048576) return (b / 1048576).toFixed(1) + " MB/s"; return Math.round(b / 1024) + " KB/s" }
    readonly property var lines: [
        { r: "C", c: "#ee352e", dark: false, name: "Processor", val: isFinite(v(d.cpu)) ? v(d.cpu) + "%" : "—", busy: v(d.cpu) >= 80 },
        { r: "M", c: "#ff6319", dark: false, name: "Memory", val: isFinite(v(d.mem)) ? v(d.mem) + "%" : "—", busy: v(d.mem) >= 85 },
        { r: "D", c: "#0039a6", dark: false, name: "Disk", val: isFinite(v(d.disk)) ? v(d.disk) + "%" : "—", busy: v(d.disk) >= 90 },
    ].concat(P.hasGpu(d) ? [
        { r: "G", c: "#b933ad", dark: false, name: "Graphics", val: (isFinite(v(d.gpu)) ? v(d.gpu) + "%" : "—") + "   " + P.vram(d), busy: v(d.gpu) >= 90 || P.vramPct(d) >= 90 }] : []).concat([
        { r: "N", c: "#00933c", dark: false, name: "Network", val: "↓ " + rate(d.rx) + "   ↑ " + rate(d.tx), busy: false },
        { r: "T", c: "#fccc0a", dark: true, name: "Temperature", val: isFinite(v(d.cpuTemp)) ? v(d.cpuTemp) + "°C" : "—", busy: v(d.cpuTemp) >= 85 },
        { r: "U", c: "#808183", dark: false, name: "Uptime", val: P.uptime(d.uptime), busy: false }
    ])
    // idle: an arrival light runs down the board now and then
    property int arriving: -1
    Timer { id: arriveStep; interval: 140; repeat: true; onTriggered: { a.arriving++; if (a.arriving >= a.lines.length) { a.arriving = -1; stop() } } }
    Timer { interval: 11000; running: a.motion; repeat: true; onTriggered: { a.arriving = 0; arriveStep.restart() } }
    readonly property var delayed: { var l = []; for (var i = 0; i < lines.length; i++) if (lines[i].busy) l.push(lines[i]); return l }

    Rectangle {
        anchors.fill: parent
        color: "#141414"
        border.color: "#2a2a2a"
    }
    ColumnLayout {
        id: board
        width: parent.width
        spacing: 0
        Rectangle { Layout.fillWidth: true; Layout.topMargin: 10; Layout.leftMargin: 14; Layout.rightMargin: 14; height: 2; color: "white" }
        RowLayout {
            Layout.margins: 14; Layout.topMargin: 10
            Text { text: "Arrivals"; color: "white"; font.family: a.face; font.weight: Font.Bold; font.pixelSize: 24 }
            Text { text: (a.info.host || "") ; color: "#9a9a96"; font.family: a.face; font.pixelSize: 15; Layout.leftMargin: 8 }
            Item { Layout.fillWidth: true }
            Text { text: Qt.formatTime(a.now, "h:mm AP"); color: "white"; font.family: a.face; font.weight: Font.Bold; font.pixelSize: 22 }
        }
        Repeater {
            model: a.lines
            Rectangle {
                Layout.fillWidth: true
                implicitHeight: 40
                color: index === a.arriving ? "#2c2c2a" : (index % 2 ? "#1c1c1c" : "#141414")
                Behavior on color { ColorAnimation { duration: 160 } }
                RowLayout {
                    anchors.fill: parent; anchors.leftMargin: 14; anchors.rightMargin: 14
                    spacing: 12
                    Rectangle {
                        width: 28; height: 28; radius: 14; color: modelData.c
                        Text { anchors.centerIn: parent; text: modelData.r; color: modelData.dark ? "#141414" : "white"; font.family: a.face; font.weight: Font.Bold; font.pixelSize: 17 }
                    }
                    Text { text: modelData.name; color: "white"; font.family: a.face; font.weight: Font.DemiBold; font.pixelSize: 17; Layout.fillWidth: true }
                    Text { text: modelData.val; color: modelData.busy ? "#fccc0a" : "white"; font.family: a.face; font.weight: Font.Bold; font.pixelSize: 17 }
                }
            }
        }
        Text {
            Layout.margins: 14; Layout.fillWidth: true
            wrapMode: Text.WordWrap
            text: a.delayed.length === 0 ? "Good service on all lines."
                  : "Delays on the " + a.delayed.map(function (l) { return l.r }).join(", ") + " line" + (a.delayed.length > 1 ? "s" : "") + ". Expect slower trains."
            color: a.delayed.length === 0 ? "#3cc86e" : "#fccc0a"; font.family: a.face; font.weight: Font.DemiBold; font.pixelSize: 15
        }
    }
}
