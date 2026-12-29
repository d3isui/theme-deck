import QtQuick

Rectangle {
    id: root
    color: "#d6d6de"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "MODE 7"; color: "#24203c"
            font.family: "monospace"; font.pixelSize: 48; font.weight: Font.Bold; font.letterSpacing: 8
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 4
            Repeater { model: 12; Rectangle { width: 14; height: 14; color: index < root.stage * 2 ? "#5848b0" : Qt.rgba(0.5,0.5,0.5,0.25) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "NOW LOADING"; color: "#5848b0"; opacity: 0.85
            font.family: "monospace"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
