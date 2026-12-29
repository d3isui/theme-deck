import QtQuick

Rectangle {
    id: root
    color: "#12301e"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "glade"; color: "#f4e2aa"
            font.family: "Uncial Antiqua"; font.pixelSize: 80; font.weight: Font.Normal; font.letterSpacing: 3
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#d6aa3c" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "out of the forest"; color: "#d6aa3c"; opacity: 0.85
            font.family: "Uncial Antiqua"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
