import QtQuick

Rectangle {
    id: root
    color: "#242424"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "startx"; color: "#cecec2"
            font.family: "VT323"; font.pixelSize: 56; font.weight: Font.Normal; font.letterSpacing: 2
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 4
            Repeater { model: 12; Rectangle { width: 14; height: 14; color: index < root.stage * 2 ? "#a6c41c" : Qt.rgba(0.5,0.5,0.5,0.25) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "loading modules"; color: "#a6c41c"; opacity: 0.85
            font.family: "VT323"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
