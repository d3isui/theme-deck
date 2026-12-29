import QtQuick

Rectangle {
    id: root
    color: "#141218"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "encore"; color: "#f4f0fa"
            font.family: "Staatliches"; font.pixelSize: 78; font.weight: Font.Normal; font.letterSpacing: 8
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 4
            Repeater { model: 12; Rectangle { width: 14; height: 14; color: index < root.stage * 2 ? "#5ac8ff" : Qt.rgba(0.5,0.5,0.5,0.25) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "one more song"; color: "#5ac8ff"; opacity: 0.85
            font.family: "Staatliches"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
