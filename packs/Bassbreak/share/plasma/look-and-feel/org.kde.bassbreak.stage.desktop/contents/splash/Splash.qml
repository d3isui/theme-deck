import QtQuick

Rectangle {
    id: root
    color: "#141414"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "BASSBREAK"; color: "#f0f0ec"
            font.family: "Bowlby One SC"; font.pixelSize: 58; font.weight: Font.Normal; font.letterSpacing: 2
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 4
            Repeater { model: 12; Rectangle { width: 14; height: 14; color: index < root.stage * 2 ? "#f05096" : Qt.rgba(0.5,0.5,0.5,0.25) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "one more song and then the stage"; color: "#f05096"; opacity: 0.85
            font.family: "Bowlby One SC"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
