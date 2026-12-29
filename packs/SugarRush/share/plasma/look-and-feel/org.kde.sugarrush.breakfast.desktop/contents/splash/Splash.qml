import QtQuick

Rectangle {
    id: root
    color: "#e2262a"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "SUGAR RUSH"; color: "#ffffff"
            font.family: "Luckiest Guy"; font.pixelSize: 64; font.weight: Font.Normal; font.letterSpacing: 3
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#fad228" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "pouring the milk"; color: "#fad228"; opacity: 0.85
            font.family: "Luckiest Guy"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
