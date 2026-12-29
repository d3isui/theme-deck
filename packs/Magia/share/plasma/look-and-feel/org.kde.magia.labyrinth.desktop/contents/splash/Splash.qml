import QtQuick

Rectangle {
    id: root
    color: "#180e14"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "magia"; color: "#d93f6a"
            font.family: "serif"; font.pixelSize: 52; font.weight: Font.Light; font.letterSpacing: 12
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#966ec8" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "✦"; color: "#966ec8"; opacity: 0.85
            font.family: "serif"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
