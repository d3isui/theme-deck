import QtQuick

Rectangle {
    id: root
    color: "#140f1e"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "scenecore"; color: "#ff56b2"
            font.family: "Chewy"; font.pixelSize: 64; font.weight: Font.Normal; font.letterSpacing: 3
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#28a8ff" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "dropping the needle"; color: "#28a8ff"; opacity: 0.85
            font.family: "Chewy"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
