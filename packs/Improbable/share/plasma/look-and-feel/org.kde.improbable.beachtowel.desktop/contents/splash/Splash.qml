import QtQuick

Rectangle {
    id: root
    color: "#f6ecd6"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "improbable"; color: "#281e32"
            font.family: "Changa"; font.pixelSize: 60; font.weight: Font.Bold; font.letterSpacing: 2
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 4
            Repeater { model: 12; Rectangle { width: 14; height: 14; color: index < root.stage * 2 ? "#d23c6e" : Qt.rgba(0.5,0.5,0.5,0.25) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "bring a towel, just in case"; color: "#d23c6e"; opacity: 0.85
            font.family: "Changa"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
