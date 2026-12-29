import QtQuick

Rectangle {
    id: root
    color: "#141414"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "frontload"; color: "#eeeeee"
            font.family: "Jersey 10"; font.pixelSize: 84; font.weight: Font.Normal; font.letterSpacing: 3
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 4
            Repeater { model: 12; Rectangle { width: 14; height: 14; color: index < root.stage * 2 ? "#e8342c" : Qt.rgba(0.5,0.5,0.5,0.25) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "push down to play"; color: "#e8342c"; opacity: 0.85
            font.family: "Jersey 10"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
