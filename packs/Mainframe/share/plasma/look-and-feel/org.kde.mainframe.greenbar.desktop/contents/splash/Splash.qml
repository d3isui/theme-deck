import QtQuick

Rectangle {
    id: root
    color: "#f8f9f2"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "IPL IN PROGRESS"; color: "#1e221e"
            font.family: "IBM Plex Mono"; font.pixelSize: 40; font.weight: Font.Medium; font.letterSpacing: 4
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 4
            Repeater { model: 12; Rectangle { width: 14; height: 14; color: index < root.stage * 2 ? "#2e7c46" : Qt.rgba(0.5,0.5,0.5,0.25) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "SYSTEM READY"; color: "#2e7c46"; opacity: 0.85
            font.family: "IBM Plex Mono"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
