import QtQuick

Rectangle {
    id: root
    color: "#0f2a30"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "plateau"; color: "#d6f4fa"
            font.family: "Philosopher"; font.pixelSize: 70; font.weight: Font.Bold; font.letterSpacing: 4
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#56d4f2" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "a hundred years later"; color: "#56d4f2"; opacity: 0.85
            font.family: "Philosopher"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
