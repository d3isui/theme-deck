import QtQuick

Rectangle {
    id: root
    color: "#e8e0c8"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "Bluefire"; color: "#22281e"
            font.family: "Kalnia"; font.pixelSize: 64; font.weight: Font.DemiBold; font.letterSpacing: 3
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#2864c8" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "three names drawn from the flame"; color: "#2864c8"; opacity: 0.85
            font.family: "Kalnia"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
