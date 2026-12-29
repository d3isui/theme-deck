import QtQuick

Rectangle {
    id: root
    color: "#151518"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "sixfold"; color: "#eeeef2"
            font.family: "Zen Dots"; font.pixelSize: 56; font.weight: Font.Normal; font.letterSpacing: 6
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#648cf0" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "insert disc"; color: "#648cf0"; opacity: 0.85
            font.family: "Zen Dots"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
