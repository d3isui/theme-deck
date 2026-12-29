import QtQuick

Rectangle {
    id: root
    color: "#22161a"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "Hearthside"; color: "#f4e8e0"
            font.family: "Lora"; font.pixelSize: 64; font.weight: Font.Medium; font.letterSpacing: 2
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#f0963c" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "everyone home for the evening"; color: "#f0963c"; opacity: 0.85
            font.family: "Lora"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
