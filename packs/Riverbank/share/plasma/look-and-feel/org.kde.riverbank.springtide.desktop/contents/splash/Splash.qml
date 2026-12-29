import QtQuick

Rectangle {
    id: root
    color: "#e8ecda"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "Riverbank"; color: "#20281e"
            font.family: "Alice"; font.pixelSize: 66; font.weight: Font.Normal; font.letterSpacing: 2
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#3c6e8c" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "a whole afternoon in a little boat"; color: "#3c6e8c"; opacity: 0.85
            font.family: "Alice"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
