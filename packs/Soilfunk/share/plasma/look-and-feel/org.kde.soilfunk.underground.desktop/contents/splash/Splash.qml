import QtQuick

Rectangle {
    id: root
    color: "#180f18"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "soilfunk"; color: "#f0e6f0"
            font.family: "Sigmar"; font.pixelSize: 60; font.weight: Font.Normal; font.letterSpacing: 2
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 4
            Repeater { model: 12; Rectangle { width: 14; height: 14; color: index < root.stage * 2 ? "#9646d2" : Qt.rgba(0.5,0.5,0.5,0.25) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "the solo goes on for ten minutes"; color: "#9646d2"; opacity: 0.85
            font.family: "Sigmar"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
