import QtQuick

Rectangle {
    id: root
    color: "#1e1d1c"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "bauhaus"; color: "#f0ebde"
            font.family: "Jost"; font.pixelSize: 60; font.weight: Font.Bold; font.letterSpacing: 2
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 4
            Repeater { model: 12; Rectangle { width: 14; height: 14; color: index < root.stage * 2 ? "#e84030" : Qt.rgba(0.5,0.5,0.5,0.25) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: ""; color: "#e84030"; opacity: 0.85
            font.family: "Jost"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
