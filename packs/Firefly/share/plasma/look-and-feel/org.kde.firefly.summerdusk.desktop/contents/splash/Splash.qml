import QtQuick

Rectangle {
    id: root
    color: "#0c1a1e"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "firefly"; color: "#e8f2de"
            font.family: "Coming Soon"; font.pixelSize: 62; font.weight: Font.Normal; font.letterSpacing: 2
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#d2f06e" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "a summer night by the pond"; color: "#d2f06e"; opacity: 0.85
            font.family: "Coming Soon"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
