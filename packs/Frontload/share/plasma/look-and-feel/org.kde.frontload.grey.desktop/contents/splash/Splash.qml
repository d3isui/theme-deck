import QtQuick

Rectangle {
    id: root
    color: "#5a5a5a"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "frontload"; color: "#181818"
            font.family: "Jersey 10"; font.pixelSize: 84; font.weight: Font.Normal; font.letterSpacing: 3
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 4
            Repeater { model: 12; Rectangle { width: 14; height: 14; color: index < root.stage * 2 ? "#cc1e1e" : Qt.rgba(0.5,0.5,0.5,0.25) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "push down to play"; color: "#cc1e1e"; opacity: 0.85
            font.family: "Jersey 10"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
