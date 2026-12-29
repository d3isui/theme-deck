import QtQuick

Rectangle {
    id: root
    color: "#dfe9d4"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "firefly"; color: "#202c1e"
            font.family: "Coming Soon"; font.pixelSize: 62; font.weight: Font.Normal; font.letterSpacing: 2
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#5a8c3c" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "a summer night by the pond"; color: "#5a8c3c"; opacity: 0.85
            font.family: "Coming Soon"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
