import QtQuick

Rectangle {
    id: root
    color: "#faece2"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "newborn"; color: "#584c54"
            font.family: "Nunito"; font.pixelSize: 52; font.weight: Font.Bold; font.letterSpacing: 2
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#e896a4" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "shh, waking up gently"; color: "#e896a4"; opacity: 0.85
            font.family: "Nunito"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
