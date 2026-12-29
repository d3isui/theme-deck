import QtQuick

Rectangle {
    id: root
    color: "#e95f24"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "daydream"; color: "#28282c"
            font.family: "Varela Round"; font.pixelSize: 78; font.weight: Font.Normal; font.letterSpacing: 1
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#f26522" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "drifting off"; color: "#f26522"; opacity: 0.85
            font.family: "Varela Round"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
