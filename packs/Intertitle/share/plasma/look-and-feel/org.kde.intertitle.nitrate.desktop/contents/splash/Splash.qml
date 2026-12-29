import QtQuick

Rectangle {
    id: root
    color: "#141312"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "Intertitle"; color: "#eceae2"
            font.family: "Della Respira"; font.pixelSize: 66; font.weight: Font.Normal; font.letterSpacing: 4
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#c4c4be" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "and then, the morning"; color: "#c4c4be"; opacity: 0.85
            font.family: "Della Respira"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
