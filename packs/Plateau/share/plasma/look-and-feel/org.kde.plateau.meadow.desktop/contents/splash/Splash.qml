import QtQuick

Rectangle {
    id: root
    color: "#7fa88a"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "plateau"; color: "#28342c"
            font.family: "Philosopher"; font.pixelSize: 70; font.weight: Font.Bold; font.letterSpacing: 4
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#468464" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "a hundred years later"; color: "#468464"; opacity: 0.85
            font.family: "Philosopher"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
