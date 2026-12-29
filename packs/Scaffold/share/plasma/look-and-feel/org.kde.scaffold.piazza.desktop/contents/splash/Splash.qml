import QtQuick

Rectangle {
    id: root
    color: "#d8d8d4"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "scaffold"; color: "#101010"
            font.family: "DM Serif Display"; font.pixelSize: 64; font.weight: Font.Normal; font.letterSpacing: 8
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#1e1e1e" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "everyone, join hands"; color: "#1e1e1e"; opacity: 0.85
            font.family: "DM Serif Display"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
