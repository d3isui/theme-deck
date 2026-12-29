import QtQuick

Rectangle {
    id: root
    color: "#ffd6c4"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "ocean drive"; color: "#2e1e3a"
            font.family: "Righteous"; font.pixelSize: 56; font.weight: Font.Normal; font.letterSpacing: 3
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#00a8aa" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "cruising"; color: "#00a8aa"; opacity: 0.85
            font.family: "Righteous"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
