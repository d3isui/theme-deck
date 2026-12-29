import QtQuick

Rectangle {
    id: root
    color: "#e2b47c"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "pilgrim"; color: "#3c2218"
            font.family: "Gilda Display"; font.pixelSize: 64; font.weight: Font.Normal; font.letterSpacing: 12
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#b02428" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "toward the light"; color: "#b02428"; opacity: 0.85
            font.family: "Gilda Display"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
