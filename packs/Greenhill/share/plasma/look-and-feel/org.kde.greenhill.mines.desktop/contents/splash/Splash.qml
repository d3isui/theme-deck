import QtQuick

Rectangle {
    id: root
    color: "#16181c"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "greenhill"; color: "#e6ecf4"
            font.family: "Amarante"; font.pixelSize: 64; font.weight: Font.Normal; font.letterSpacing: 4
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#8cbef0" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "a long walk east"; color: "#8cbef0"; opacity: 0.85
            font.family: "Amarante"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
