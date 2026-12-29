import QtQuick

Rectangle {
    id: root
    color: "#d4b88a"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "crateyard"; color: "#281e14"
            font.family: "Stardos Stencil"; font.pixelSize: 70; font.weight: Font.Bold; font.letterSpacing: 6
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 4
            Repeater { model: 12; Rectangle { width: 14; height: 14; color: index < root.stage * 2 ? "#aa5014" : Qt.rgba(0.5,0.5,0.5,0.25) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "round start"; color: "#aa5014"; opacity: 0.85
            font.family: "Stardos Stencil"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
