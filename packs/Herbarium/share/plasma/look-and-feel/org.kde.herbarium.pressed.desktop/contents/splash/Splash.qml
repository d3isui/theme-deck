import QtQuick

Rectangle {
    id: root
    color: "#ece2c8"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "Herbarium"; color: "#342c20"
            font.family: "IM FELL English"; font.pixelSize: 54; font.weight: Font.Normal; font.letterSpacing: 2
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#567046" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "specimens of the season"; color: "#567046"; opacity: 0.85
            font.family: "IM FELL English"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
