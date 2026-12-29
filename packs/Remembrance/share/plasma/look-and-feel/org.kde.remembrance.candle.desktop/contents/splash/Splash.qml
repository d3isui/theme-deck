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
            text: "remembrance"; color: "#e8e8e4"
            font.family: "Libre Caslon Text"; font.pixelSize: 52; font.weight: Font.Normal; font.letterSpacing: 8
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#c84646" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: ""; color: "#c84646"; opacity: 0.85
            font.family: "Libre Caslon Text"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
