import QtQuick

Rectangle {
    id: root
    color: "#233320"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "joyride"; color: "#ecf2de"
            font.family: "Permanent Marker"; font.pixelSize: 60; font.weight: Font.Normal; font.letterSpacing: 2
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#dc3026" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "warming up the engine"; color: "#dc3026"; opacity: 0.85
            font.family: "Permanent Marker"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
