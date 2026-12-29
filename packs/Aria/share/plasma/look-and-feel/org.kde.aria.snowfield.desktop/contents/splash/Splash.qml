import QtQuick

Rectangle {
    id: root
    color: "#a8aebc"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "aria"; color: "#1e1a28"
            font.family: "Playfair Display SC"; font.pixelSize: 64; font.weight: Font.Bold; font.letterSpacing: 16
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#821428" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "overture"; color: "#821428"; opacity: 0.85
            font.family: "Playfair Display SC"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
