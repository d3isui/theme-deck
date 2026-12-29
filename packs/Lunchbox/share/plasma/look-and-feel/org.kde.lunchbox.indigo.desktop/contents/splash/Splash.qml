import QtQuick

Rectangle {
    id: root
    color: "#3f3478"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "lunchbox"; color: "#f4f2ff"
            font.family: "Baloo 2"; font.pixelSize: 80; font.weight: Font.Bold; font.letterSpacing: 1
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#f6a028" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: ""; color: "#f6a028"; opacity: 0.85
            font.family: "Baloo 2"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
