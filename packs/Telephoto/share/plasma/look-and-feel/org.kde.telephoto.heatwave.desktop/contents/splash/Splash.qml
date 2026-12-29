import QtQuick

Rectangle {
    id: root
    color: "#f0e2c8"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "Telephoto"; color: "#322018"
            font.family: "Rufina"; font.pixelSize: 66; font.weight: Font.Bold; font.letterSpacing: 3
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#a65a40" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "every window tells a story"; color: "#a65a40"; opacity: 0.85
            font.family: "Rufina"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
