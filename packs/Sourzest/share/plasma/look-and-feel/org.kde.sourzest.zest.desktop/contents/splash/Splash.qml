import QtQuick

Rectangle {
    id: root
    color: "#faf2d4"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "Sourzest"; color: "#282214"
            font.family: "Young Serif"; font.pixelSize: 66; font.weight: Font.Normal; font.letterSpacing: 2
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#c89600" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "a pitcher made from what was handed over"; color: "#c89600"; opacity: 0.85
            font.family: "Young Serif"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
