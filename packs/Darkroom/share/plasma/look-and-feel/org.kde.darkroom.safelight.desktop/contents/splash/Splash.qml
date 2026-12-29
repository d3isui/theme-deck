import QtQuick

Rectangle {
    id: root
    color: "#1c0806"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "darkroom"; color: "#ffd6c8"
            font.family: "Chivo"; font.pixelSize: 62; font.weight: Font.Bold; font.letterSpacing: 4
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 4
            Repeater { model: 12; Rectangle { width: 14; height: 14; color: index < root.stage * 2 ? "#f04632" : Qt.rgba(0.5,0.5,0.5,0.25) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "one more roll before dark"; color: "#f04632"; opacity: 0.85
            font.family: "Chivo"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
