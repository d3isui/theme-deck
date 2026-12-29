import QtQuick

Rectangle {
    id: root
    color: "#7c9a90"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "precinct"; color: "#24201e"
            font.family: "Libre Baskerville"; font.pixelSize: 60; font.weight: Font.Normal; font.letterSpacing: 4
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#aa3c3c" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "you wake up"; color: "#aa3c3c"; opacity: 0.85
            font.family: "Libre Baskerville"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
