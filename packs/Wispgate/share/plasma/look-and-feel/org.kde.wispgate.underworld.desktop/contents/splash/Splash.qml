import QtQuick

Rectangle {
    id: root
    color: "#0e1e22"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "Wispgate"; color: "#e8f8f4"
            font.family: "New Rocker"; font.pixelSize: 70; font.weight: Font.Normal; font.letterSpacing: 2
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#78f0e6" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "back from the other side before the bell"; color: "#78f0e6"; opacity: 0.85
            font.family: "New Rocker"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
