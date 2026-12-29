import QtQuick

Rectangle {
    id: root
    color: "#05070c"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "PYRAMID"; color: "#e8f6ff"
            font.family: "Audiowide"; font.pixelSize: 52; font.weight: Font.Normal; font.letterSpacing: 10
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 4
            Repeater { model: 12; Rectangle { width: 14; height: 14; color: index < root.stage * 2 ? "#24b6f0" : Qt.rgba(0.5,0.5,0.5,0.25) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "lights up"; color: "#24b6f0"; opacity: 0.85
            font.family: "Audiowide"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
