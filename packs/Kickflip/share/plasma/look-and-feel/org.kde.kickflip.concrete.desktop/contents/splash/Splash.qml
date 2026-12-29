import QtQuick

Rectangle {
    id: root
    color: "#a8a8a2"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "kickflip"; color: "#161618"
            font.family: "Sedgwick Ave Display"; font.pixelSize: 76; font.weight: Font.Normal; font.letterSpacing: 2
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 4
            Repeater { model: 12; Rectangle { width: 14; height: 14; color: index < root.stage * 2 ? "#f03c8c" : Qt.rgba(0.5,0.5,0.5,0.25) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "drop in"; color: "#f03c8c"; opacity: 0.85
            font.family: "Sedgwick Ave Display"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
