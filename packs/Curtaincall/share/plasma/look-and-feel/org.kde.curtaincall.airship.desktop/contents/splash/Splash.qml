import QtQuick

Rectangle {
    id: root
    color: "#22182a"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "curtaincall"; color: "#f6e8d2"
            font.family: "Bigshot One"; font.pixelSize: 64; font.weight: Font.Normal; font.letterSpacing: 2
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 4
            Repeater { model: 12; Rectangle { width: 14; height: 14; color: index < root.stage * 2 ? "#f0c446" : Qt.rgba(0.5,0.5,0.5,0.25) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "the show is about to begin"; color: "#f0c446"; opacity: 0.85
            font.family: "Bigshot One"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
