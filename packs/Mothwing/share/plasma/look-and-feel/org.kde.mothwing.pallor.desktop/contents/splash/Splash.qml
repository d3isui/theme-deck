import QtQuick

Rectangle {
    id: root
    color: "#d8e0e6"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "mothwing"; color: "#1e242c"
            font.family: "Bellefair"; font.pixelSize: 66; font.weight: Font.Normal; font.letterSpacing: 8
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#966432" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "quiet as the specimen drawers"; color: "#966432"; opacity: 0.85
            font.family: "Bellefair"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
