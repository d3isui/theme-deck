import QtQuick

Rectangle {
    id: root
    color: "#121212"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "INKFLAG"; color: "#f4f4f0"
            font.family: "Familjen Grotesk"; font.pixelSize: 60; font.weight: Font.Bold; font.letterSpacing: 4
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 4
            Repeater { model: 12; Rectangle { width: 14; height: 14; color: index < root.stage * 2 ? "#e62832" : Qt.rgba(0.5,0.5,0.5,0.25) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "bass in the trunk, ink in the stripes"; color: "#e62832"; opacity: 0.85
            font.family: "Familjen Grotesk"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
