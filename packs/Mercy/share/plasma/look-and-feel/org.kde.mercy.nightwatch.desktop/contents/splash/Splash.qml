import QtQuick

Rectangle {
    id: root
    color: "#162018"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "Mercy"; color: "#f0ecd2"
            font.family: "Rosarivo"; font.pixelSize: 68; font.weight: Font.Normal; font.letterSpacing: 4
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#ffe68c" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "small lights in a long hallway"; color: "#ffe68c"; opacity: 0.85
            font.family: "Rosarivo"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
