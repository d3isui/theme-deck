import QtQuick

Rectangle {
    id: root
    color: "#f8eee8"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "Boardwalk"; color: "#321a28"
            font.family: "Lobster"; font.pixelSize: 76; font.weight: Font.Normal; font.letterSpacing: 1
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#dc3c82" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "one more ride before the sun goes down"; color: "#dc3c82"; opacity: 0.85
            font.family: "Lobster"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
