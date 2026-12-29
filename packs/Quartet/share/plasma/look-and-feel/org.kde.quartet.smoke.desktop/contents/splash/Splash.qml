import QtQuick

Rectangle {
    id: root
    color: "#2c2c33"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "quartet"; color: "#ececf2"
            font.family: "Rubik"; font.pixelSize: 78; font.weight: Font.Bold; font.letterSpacing: 2
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#6090e8" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "red  yellow  green  blue"; color: "#6090e8"; opacity: 0.85
            font.family: "Rubik"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
