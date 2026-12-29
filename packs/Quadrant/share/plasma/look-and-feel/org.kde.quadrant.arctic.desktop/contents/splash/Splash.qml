import QtQuick

Rectangle {
    id: root
    color: "#4f9a1a"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "quadrant"; color: "#202220"
            font.family: "Signika"; font.pixelSize: 72; font.weight: Font.Bold; font.letterSpacing: 2
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#5cb21e" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "ring of light"; color: "#5cb21e"; opacity: 0.85
            font.family: "Signika"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
