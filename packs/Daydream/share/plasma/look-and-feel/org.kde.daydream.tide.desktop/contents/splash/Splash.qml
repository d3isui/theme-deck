import QtQuick

Rectangle {
    id: root
    color: "#163c7e"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "daydream"; color: "#ecf0f8"
            font.family: "Varela Round"; font.pixelSize: 78; font.weight: Font.Normal; font.letterSpacing: 1
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#4682f0" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "drifting off"; color: "#4682f0"; opacity: 0.85
            font.family: "Varela Round"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
