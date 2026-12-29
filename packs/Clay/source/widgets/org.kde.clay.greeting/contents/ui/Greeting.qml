import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A greeting in serif and one plain sentence about the machine, then three quiet bars.
Item {
    id: g
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#141413"
    property color muted: "#73716a"
    property color accent: "#c66240"
    property color link: "#b05432"
    property color neutral: "#b8802e"
    property color negative: "#b6382c"
    property color positive: "#608252"
    property string serif: "Source Serif 4"
    property date now: new Date()
    implicitWidth: 400
    implicitHeight: col.implicitHeight
    Timer { interval: 20000; running: true; repeat: true; triggeredOnStart: true; onTriggered: g.now = new Date() }

    readonly property int hour: now.getHours()
    readonly property string greet: hour < 5 ? "Still up" : hour < 12 ? "Good morning" : hour < 18 ? "Good afternoon" : "Good evening"
    readonly property string who: info.user ? String(info.user) : ""

    function mood(c) {
        if (!isFinite(c)) return "waking up"
        if (c < 20) return "calm"
        if (c < 50) return "working steadily"
        if (c < 80) return "busy"
        return "working hard"
    }
    function days(s) {
        if (!isFinite(s)) return ""
        var dd = Math.floor(s / 86400), hh = Math.floor((s % 86400) / 3600)
        if (dd > 0) return dd + (dd === 1 ? " day" : " days") + (hh > 0 ? ", " + hh + (hh === 1 ? " hour" : " hours") : "")
        return hh > 0 ? hh + (hh === 1 ? " hour" : " hours") : Math.max(1, Math.floor(s / 60)) + " minutes"
    }
    readonly property string note: {
        var t = "Your computer is " + mood(Number(d.cpu))
        if (isFinite(Number(d.cpu))) t += ", with the processor at " + Math.round(d.cpu) + "%"
        if (isFinite(Number(d.cpuTemp))) t += " and " + Math.round(d.cpuTemp) + "°C"
        t += "."
        if (isFinite(Number(d.mem))) t += " " + Math.round(d.mem) + "% of memory is in use"
        if (isFinite(Number(d.uptime))) t += ", and it has been up for " + days(Number(d.uptime))
        t += "."
        if (P.hasGpu(d)) t += " The graphics card is at " + P.pct(d.gpu) + "%, with " + P.bytes(d.vramUsed, 1) + " of its " + P.bytes(d.vramTotal, 0) + " memory in use."
        return t
    }
    readonly property var bars: [
        { n: "Processor", v: Number(d.cpu) },
        { n: "Memory", v: Number(d.mem) },
        { n: "Disk", v: Number(d.disk) }].concat(P.hasGpu(d) ? [
        { n: "Graphics", v: Number(d.gpu) },
        { n: "Video mem.", v: P.vramPct(d) }] : [])

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 10
        RowLayout {
            spacing: 8
            Rectangle {   // idle: the status dot breathes
                id: dot; width: 8; height: 8; radius: 4; color: g.accent
                SequentialAnimation {
                    id: breathe
                    NumberAnimation { target: dot; property: "opacity"; to: 0.25; duration: 900; easing.type: Easing.InOutSine }
                    NumberAnimation { target: dot; property: "opacity"; to: 1; duration: 900; easing.type: Easing.InOutSine }
                }
                Timer { interval: 5000; running: g.motion; repeat: true; onTriggered: breathe.restart() }
            }
            Text { text: Qt.formatDate(g.now, "dddd, d MMMM") + (g.info.host ? "  ·  " + g.info.host : ""); color: g.muted; font.pixelSize: 13 }
        }
        Text {
            Layout.fillWidth: true
            text: g.greet + (g.who ? ", " + g.who : "") + "."
            color: g.text; font.family: g.serif; font.pixelSize: 34; font.weight: Font.Normal
            wrapMode: Text.WordWrap
        }
        Text {
            Layout.fillWidth: true
            text: g.note
            color: g.text; opacity: 0.86; font.pixelSize: 14; lineHeight: 1.3; wrapMode: Text.WordWrap
        }
        Item { implicitHeight: 2 }
        Repeater {
            model: g.bars
            RowLayout {
                Layout.fillWidth: true
                spacing: 10
                Text { text: modelData.n; color: g.muted; font.pixelSize: 13; Layout.preferredWidth: 80 }
                Item {
                    Layout.fillWidth: true; implicitHeight: 6
                    Rectangle { anchors.fill: parent; radius: 3; color: g.text; opacity: 0.08 }
                    Rectangle {
                        width: parent.width * Math.max(0.01, Math.min(1, (isFinite(modelData.v) ? modelData.v : 0) / 100))
                        height: parent.height; radius: 3
                        color: modelData.v > 85 ? g.negative : g.accent
                        Behavior on width { NumberAnimation { duration: 600; easing.type: Easing.OutCubic } }
                    }
                }
                Text { text: (isFinite(modelData.v) ? Math.round(modelData.v) : "–") + "%"; color: g.text; font.pixelSize: 12; font.family: g.serif; Layout.preferredWidth: 34; horizontalAlignment: Text.AlignRight }
            }
        }
    }
}
