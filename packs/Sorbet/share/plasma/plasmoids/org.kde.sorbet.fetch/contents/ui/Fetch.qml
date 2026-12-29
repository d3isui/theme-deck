import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A fetch as a card: two chips, one row per fact with a chevron, then the palette as pills.
Item {
    id: f
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#26201c"
    property color muted: "#7e7268"
    property color accent: "#96beec"
    property color link: "#4068b2"
    property color neutral: "#ce8c5a"
    property color negative: "#de6464"
    property color positive: "#609664"
    property string mono: "JetBrains Mono"
    readonly property var pastel: ["#e8b096", "#96beec", "#d69c76", "#5c86d6", "#f6a6aa", "#cec4bc"]
    implicitWidth: 480
    implicitHeight: col.implicitHeight

    // idle: the palette swatches hop in turn now and then
    property int hop: -1
    Timer { id: hopStep; interval: 120; repeat: true; onTriggered: { f.hop++; if (f.hop >= f.pastel.length) { f.hop = -1; stop() } } }
    Timer { interval: 9000; running: f.motion; repeat: true; onTriggered: { f.hop = 0; hopStep.restart() } }
    readonly property var rows: [
        ["user", (info.user || "you") + "@" + (info.host || "localhost"), pastel[0]],
        ["os", String(info.os || "Linux"), pastel[3]],
        ["kernel", String(info.kernel || "—"), pastel[2]],
        ["shell", String(info.shell || "—"), pastel[4]],
        ["pkgs", info.pkgs ? info.pkgs + " (pacman)" : "—", pastel[1]],
        ["uptime", P.uptime(d.uptime), pastel[3]],
        ["memory", P.bytes(d.memUsed, 2) + " / " + P.bytes(d.memTotal, 2) + " (" + (isFinite(Number(d.mem)) ? Math.round(d.mem) : "--") + "%)", pastel[0]]].concat(P.hasGpu(d) ? [
        ["gpu", P.pct(d.gpu) + "% · " + P.vram(d) + (isFinite(P.vramPct(d)) ? " (" + Math.round(P.vramPct(d)) + "%)" : ""), pastel[1]]] : [])

    component Chip: Rectangle {
        property alias label: t.text
        implicitWidth: t.implicitWidth + 28; implicitHeight: t.implicitHeight + 10; radius: height / 2
        Text { id: t; anchors.centerIn: parent; color: "#26201c"; font.family: f.mono; font.pixelSize: 14; font.weight: Font.Bold }
    }

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 6
        RowLayout {
            spacing: 14
            Chip { color: f.pastel[0]; label: String(f.info.os || "LINUX").split(" ")[0].toUpperCase() + (String(f.info.os || "").split(" ").length > 1 ? " " + String(f.info.os).split(" ")[1].toUpperCase() : "") }
            Chip { color: f.pastel[1]; label: f.info.session ? ("PLASMA · " + String(f.info.session).toUpperCase()) : "PLASMA" }
        }
        Item { implicitHeight: 6 }
        Repeater {
            model: f.rows
            RowLayout {
                Layout.fillWidth: true; spacing: 0
                Rectangle { width: 10; height: 10; radius: 3; color: modelData[2]; Layout.rightMargin: 12 }
                Text { text: modelData[0]; color: f.text; font.family: f.mono; font.pixelSize: 14; font.weight: Font.Bold; Layout.preferredWidth: 90 }
                Text { text: "›"; color: f.muted; font.family: f.mono; font.pixelSize: 14; Layout.preferredWidth: 26 }
                Text { text: modelData[1]; color: index === 0 ? f.link : f.text; font.family: f.mono; font.pixelSize: 14; elide: Text.ElideRight; Layout.fillWidth: true }
            }
        }
        Item { implicitHeight: 10 }
        RowLayout {
            spacing: 12
            Repeater { model: f.pastel; Rectangle { width: 40; height: 18; radius: 9; color: modelData
                transform: Translate { y: index === f.hop ? -6 : 0; Behavior on y { NumberAnimation { duration: 160; easing.type: Easing.OutQuad } } } } }
        }
    }
}
