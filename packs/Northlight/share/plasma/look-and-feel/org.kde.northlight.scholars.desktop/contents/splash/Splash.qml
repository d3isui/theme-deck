import QtQuick

Rectangle {
    id: root
    color: "#eadcbe"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "Northlight"; color: "#322218"
            font.family: "Spectral"; font.pixelSize: 66; font.weight: Font.Medium; font.letterSpacing: 4
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#6e2824" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "a city behind the lights"; color: "#6e2824"; opacity: 0.85
            font.family: "Spectral"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
