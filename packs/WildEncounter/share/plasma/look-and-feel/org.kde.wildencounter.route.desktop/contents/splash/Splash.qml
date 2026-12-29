import QtQuick

Rectangle {
    id: root
    color: "#f8f8f0"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "A WILD DESKTOP APPEARED!"; color: "#283038"
            font.family: "Press Start 2P"; font.pixelSize: 26; font.weight: Font.Normal; font.letterSpacing: 1
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 4
            Repeater { model: 12; Rectangle { width: 14; height: 14; color: index < root.stage * 2 ? "#48c050" : Qt.rgba(0.5,0.5,0.5,0.25) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: ""; color: "#48c050"; opacity: 0.85
            font.family: "Press Start 2P"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
