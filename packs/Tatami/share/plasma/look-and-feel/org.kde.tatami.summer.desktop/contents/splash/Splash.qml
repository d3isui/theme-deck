import QtQuick

Rectangle {
    id: root
    color: "#d6caa0"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "tatami"; color: "#28241e"
            font.family: "Questrial"; font.pixelSize: 56; font.weight: Font.Normal; font.letterSpacing: 14
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#c42822" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "a quiet afternoon"; color: "#c42822"; opacity: 0.85
            font.family: "Questrial"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
