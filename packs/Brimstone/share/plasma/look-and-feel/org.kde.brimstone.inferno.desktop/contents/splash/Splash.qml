import QtQuick

Rectangle {
    id: root
    color: "#1c1210"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "brimstone"; color: "#ffe2be"
            font.family: "Metal Mania"; font.pixelSize: 72; font.weight: Font.Normal; font.letterSpacing: 4
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 4
            Repeater { model: 12; Rectangle { width: 14; height: 14; color: index < root.stage * 2 ? "#fa7814" : Qt.rgba(0.5,0.5,0.5,0.25) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "the gate is open"; color: "#fa7814"; opacity: 0.85
            font.family: "Metal Mania"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
