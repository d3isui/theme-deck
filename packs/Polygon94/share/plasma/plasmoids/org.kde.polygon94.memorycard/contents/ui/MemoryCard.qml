import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// The memory card manager screen: RAM and disk as 15-block cards.
Item {
    id: mc
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    readonly property var sym: [["△", "#40dcbe"], ["○", "#ff606e"], ["✕", "#78a0ff"], ["□", "#ff8cd2"]]
    implicitWidth: 420
    implicitHeight: col.implicitHeight + 28

    // idle: the newest saved block flashes like a cursor now and then
    property bool cursor: false
    property int flashes: 0
    Timer { id: flashT; interval: 220; repeat: true; onTriggered: { mc.cursor = !mc.cursor; if (++mc.flashes >= 6) { mc.cursor = false; stop() } } }
    Timer { interval: 7000; running: mc.motion; repeat: true; onTriggered: { mc.flashes = 0; flashT.restart() } }
    function blocks(pct) { return isFinite(pct) ? Math.max(0, Math.min(15, Math.round(pct / 100 * 15))) : 0 }
    function playTime(s) {
        if (!isFinite(s)) return "--:--:--"
        var h = Math.floor(s / 3600), m = Math.floor(s % 3600 / 60), sec = Math.floor(s % 60)
        return (h < 10 ? "0" : "") + h + ":" + (m < 10 ? "0" : "") + m + ":" + (sec < 10 ? "0" : "") + sec
    }

    Rectangle {
        anchors.fill: parent
        border.color: "#c8ceff"; border.width: 2
        gradient: Gradient {
            GradientStop { position: 0; color: "#2c3488" }
            GradientStop { position: 1; color: "#0a0b24" }
        }
        Rectangle { anchors.fill: parent; anchors.margins: 2; color: "transparent"; border.color: "#05061a"; border.width: 1 }
    }

    component Pixel: Text {
        color: "white"; font.family: "monospace"; font.bold: true
        style: Text.Raised; styleColor: "#000000"
    }

    component Card: ColumnLayout {
        id: card
        property string slot: ""
        property string label: ""
        property real pct: NaN
        property string detail: ""
        property int used: mc.blocks(pct)
        spacing: 6
        Layout.fillWidth: true
        RowLayout {
            Layout.fillWidth: true
            Pixel { text: card.slot; font.pixelSize: 12; color: "#8c92c8" }
            Pixel { text: card.label; font.pixelSize: 15; font.letterSpacing: 2 }
            Item { Layout.fillWidth: true }
            Pixel { text: card.detail; font.pixelSize: 12; color: "#c8ceff" }
        }
        Grid {
            columns: 5; spacing: 5
            Repeater {
                model: 15
                Rectangle {
                    width: (col.width - 4 * 5) / 5; height: 40
                    readonly property bool on: index < card.used
                    color: on ? "#141852" : "#0c0e30"
                    border.color: on && index === card.used - 1 && mc.cursor ? "#ffffff" : (on ? "#c8ceff" : "#262a66")
                    border.width: on && index === card.used - 1 && mc.cursor ? 2 : 1
                    Pixel {
                        anchors.centerIn: parent
                        visible: parent.on
                        text: mc.sym[index % 4][0]; color: mc.sym[index % 4][1]
                        font.pixelSize: 20
                    }
                    Pixel {
                        anchors.right: parent.right; anchors.bottom: parent.bottom; anchors.margins: 3
                        visible: parent.on
                        text: (index + 1 < 10 ? "0" : "") + (index + 1); font.pixelSize: 8; color: "#8c92c8"
                    }
                }
            }
        }
        Pixel {
            text: "FREE BLOCKS  " + ((15 - card.used) < 10 ? "0" : "") + (15 - card.used)
            color: (15 - card.used) <= 2 ? "#ff606e" : "#ffc450"; font.pixelSize: 12; font.letterSpacing: 1
        }
    }

    ColumnLayout {
        id: col
        x: 14; y: 14
        width: parent.width - 28
        spacing: 12
        RowLayout {
            Layout.fillWidth: true
            Pixel { text: "MEMORY CARD"; font.pixelSize: 20; font.letterSpacing: 4 }
            Item { Layout.fillWidth: true }
            Pixel { text: String(mc.info.host || "").toUpperCase(); color: "#ffc450"; font.pixelSize: 12 }
        }
        Rectangle { Layout.fillWidth: true; implicitHeight: 2; color: "#c8ceff" }
        Card { slot: "1 "; label: "RAM"; pct: Number(mc.d.mem); detail: P.bytes(mc.d.memUsed) + " / " + P.bytes(mc.d.memTotal) }
        Card { slot: "2 "; label: "DISK"; pct: Number(mc.d.disk); detail: P.bytes(mc.d.diskUsed) + " / " + P.bytes(mc.d.diskTotal) }
        Rectangle { Layout.fillWidth: true; implicitHeight: 2; color: "#c8ceff" }
        RowLayout {
            Layout.fillWidth: true
            Pixel { text: "PLAY TIME"; color: "#8c92c8"; font.pixelSize: 12 }
            Pixel { text: mc.playTime(mc.d.uptime); font.pixelSize: 16 }
            Item { Layout.fillWidth: true }
            Pixel { text: "CPU"; color: "#8c92c8"; font.pixelSize: 12 }
            Row {
                spacing: 2
                Repeater {
                    model: 10
                    Rectangle {
                        width: 8; height: 12
                        color: index < Math.round((isFinite(mc.d.cpu) ? mc.d.cpu : 0) / 10) ? (index > 7 ? "#ff606e" : "#40dcbe") : "#1a1d4a"
                        border.color: "#05061a"
                    }
                }
            }
            Pixel { text: P.pct(mc.d.cpu) + "%"; font.pixelSize: 12 }
        }
        RowLayout {
            Layout.fillWidth: true
            Pixel { text: "TEMP"; color: "#8c92c8"; font.pixelSize: 12 }
            Pixel { text: P.temp(mc.d.cpuTemp); color: mc.d.cpuTemp > 85 ? "#ff606e" : "white"; font.pixelSize: 12 }
            Item { Layout.fillWidth: true }
            Pixel { visible: P.hasGpu(mc.d); text: "GPU " + P.pct(mc.d.gpu) + "%  " + P.temp(mc.d.gpuTemp); font.pixelSize: 12 }
        }
        RowLayout {
            Layout.fillWidth: true
            visible: P.hasGpu(mc.d)
            Pixel { text: "VRAM"; color: "#8c92c8"; font.pixelSize: 12 }
            Pixel { text: P.vram(mc.d); color: P.vramPct(mc.d) > 90 ? "#ff606e" : "white"; font.pixelSize: 12 }
        }
    }
}
