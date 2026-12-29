import QtQuick

Rectangle {
    id: root
    color: "#40318d"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "READY."; color: "#7869c4"
            font.family: "Sixtyfour"; font.pixelSize: 40; font.weight: Font.Normal; font.letterSpacing: 2
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 4
            Repeater { model: 12; Rectangle { width: 14; height: 14; color: index < root.stage * 2 ? "#cec8fc" : Qt.rgba(0.5,0.5,0.5,0.25) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "LOADING"; color: "#cec8fc"; opacity: 0.85
            font.family: "Sixtyfour"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
