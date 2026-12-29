import QtQuick

Rectangle {
    id: root
    color: "#140f1e"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "CLOCKTOWER"; color: "#faf2fa"
            font.family: "Kumar One"; font.pixelSize: 52; font.weight: Font.Normal; font.letterSpacing: 4
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 4
            Repeater { model: 12; Rectangle { width: 14; height: 14; color: index < root.stage * 2 ? "#ffb428" : Qt.rgba(0.5,0.5,0.5,0.25) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "right on time, give or take thirty years"; color: "#ffb428"; opacity: 0.85
            font.family: "Kumar One"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
