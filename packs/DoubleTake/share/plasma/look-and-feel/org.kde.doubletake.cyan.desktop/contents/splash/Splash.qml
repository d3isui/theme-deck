import QtQuick

Rectangle {
    id: root
    color: "#40e0dc"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "DOUBLE TAKE"; color: "#0e0e10"
            font.family: "Bungee"; font.pixelSize: 60; font.weight: Font.Normal; font.letterSpacing: 3
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 4
            Repeater { model: 12; Rectangle { width: 14; height: 14; color: index < root.stage * 2 ? "#f45ca8" : Qt.rgba(0.5,0.5,0.5,0.25) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "registering"; color: "#f45ca8"; opacity: 0.85
            font.family: "Bungee"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
