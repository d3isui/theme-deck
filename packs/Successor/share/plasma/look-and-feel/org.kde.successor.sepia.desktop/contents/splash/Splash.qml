import QtQuick

Rectangle {
    id: root
    color: "#c4a478"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "successor"; color: "#362414"
            font.family: "EB Garamond"; font.pixelSize: 64; font.weight: Font.Medium; font.letterSpacing: 6
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#963c1e" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "a new world"; color: "#963c1e"; opacity: 0.85
            font.family: "EB Garamond"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
