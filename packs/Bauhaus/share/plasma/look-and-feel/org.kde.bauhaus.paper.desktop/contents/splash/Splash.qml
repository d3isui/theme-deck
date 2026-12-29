import QtQuick

Rectangle {
    id: root
    color: "#f0ebde"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "bauhaus"; color: "#181614"
            font.family: "Jost"; font.pixelSize: 60; font.weight: Font.Bold; font.letterSpacing: 2
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 4
            Repeater { model: 12; Rectangle { width: 14; height: 14; color: index < root.stage * 2 ? "#d52b1e" : Qt.rgba(0.5,0.5,0.5,0.25) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: ""; color: "#d52b1e"; opacity: 0.85
            font.family: "Jost"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
