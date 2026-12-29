import QtQuick

Rectangle {
    id: root
    color: "#e9e9e7"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "GRAPHITE"; color: "#1a1a1a"
            font.family: "Silkscreen"; font.pixelSize: 54; font.weight: Font.Normal; font.letterSpacing: 6
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 4
            Repeater { model: 12; Rectangle { width: 14; height: 14; color: index < root.stage * 2 ? "#1a1a1a" : Qt.rgba(0.5,0.5,0.5,0.25) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: ""; color: "#1a1a1a"; opacity: 0.85
            font.family: "Silkscreen"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
