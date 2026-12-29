import QtQuick

Rectangle {
    id: root
    color: "#e8eef2"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "Wintergate"; color: "#1e282c"
            font.family: "Prata"; font.pixelSize: 66; font.weight: Font.Normal; font.letterSpacing: 3
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#326454" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "mind the coats on the way through"; color: "#326454"; opacity: 0.85
            font.family: "Prata"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
