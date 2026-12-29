import QtQuick

Rectangle {
    id: root
    color: "#1e1212"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "dimenovel"; color: "#f8ecd8"
            font.family: "Bevan"; font.pixelSize: 60; font.weight: Font.Normal; font.letterSpacing: 2
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 4
            Repeater { model: 12; Rectangle { width: 14; height: 14; color: index < root.stage * 2 ? "#fad25a" : Qt.rgba(0.5,0.5,0.5,0.25) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "out of order"; color: "#fad25a"; opacity: 0.85
            font.family: "Bevan"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
