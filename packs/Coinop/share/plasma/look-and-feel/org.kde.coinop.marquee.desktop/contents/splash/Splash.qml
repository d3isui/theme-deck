import QtQuick

Rectangle {
    id: root
    color: "#d8402c"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "coinop"; color: "#18141c"
            font.family: "Black Han Sans"; font.pixelSize: 76; font.weight: Font.Normal; font.letterSpacing: 4
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 4
            Repeater { model: 12; Rectangle { width: 14; height: 14; color: index < root.stage * 2 ? "#d62428" : Qt.rgba(0.5,0.5,0.5,0.25) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "insert coin"; color: "#d62428"; opacity: 0.85
            font.family: "Black Han Sans"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
