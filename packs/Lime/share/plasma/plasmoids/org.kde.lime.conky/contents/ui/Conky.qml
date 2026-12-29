import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// The 2012 desktop clock: big grey digits, a small date, then conky lines with lime keys.
Item {
    id: k
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#cecec2"
    property color muted: "#7a7a72"
    property color accent: "#a6c41c"
    property color link: "#ded05c"
    property color neutral: "#e8c03e"
    property color negative: "#e8483e"
    property color positive: "#a6c41c"
    property string term: "VT323"
    property date now: new Date()
    implicitWidth: 400
    implicitHeight: col.implicitHeight
    Timer { interval: 1000; running: true; repeat: true; triggeredOnStart: true; onTriggered: k.now = new Date() }
    function kv(key, val) { return "<font color='" + k.accent + "'>" + key + "</font> " + val }

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 0
        Text { text: Qt.formatTime(k.now, "hh:mm"); color: k.text; font.family: k.term; font.pixelSize: 120; lineHeight: 0.78; Layout.alignment: Qt.AlignHCenter }
        Text { text: Qt.formatDate(k.now, "MM/dd/yyyy"); color: k.muted; font.family: k.term; font.pixelSize: 20; Layout.alignment: Qt.AlignHCenter; Layout.bottomMargin: 10 }
        Rectangle { Layout.fillWidth: true; height: 1; color: k.accent; opacity: 0.7; Layout.bottomMargin: 8 }
        Text { textFormat: Text.StyledText; color: k.text; font.family: k.term; font.pixelSize: 20
               text: k.kv("cpu", P.pct(k.d.cpu) + "%") + "   " + k.kv("mem", P.pct(k.d.mem) + "%") + "   " + k.kv("disk", P.pct(k.d.disk) + "%") }
        Text { textFormat: Text.StyledText; color: k.text; font.family: k.term; font.pixelSize: 20
               text: k.kv("net", "↓" + P.rate(k.d.rx) + " ↑" + P.rate(k.d.tx)) }
        Text { textFormat: Text.StyledText; color: k.text; font.family: k.term; font.pixelSize: 20
               text: k.kv("up", P.uptime(k.d.uptime)) + "   " + k.kv("load", String(k.d.load || "--").split(" ")[0]) }
        Text { textFormat: Text.StyledText; color: k.text; font.family: k.term; font.pixelSize: 20; visible: P.hasGpu(k.d)
               text: k.kv("gpu", P.pct(k.d.gpu) + "%") + "   " + k.kv("vram", P.vram(k.d)) }
        Text { textFormat: Text.StyledText; color: k.muted; font.family: k.term; font.pixelSize: 18; Layout.topMargin: 4
               text: (k.info.user || "you") + "@" + (k.info.host || "box") + " · " + String(k.info.kernel || "").split("-")[0] + "  " + (!k.motion || k.now.getSeconds() % 2 === 0 ? "▌" : " ") }   // idle: a cursor blinks
    }
}
