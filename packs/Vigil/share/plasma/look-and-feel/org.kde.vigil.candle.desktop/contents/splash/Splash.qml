import QtQuick

Rectangle {
    id: root
    color: "#f1e6d0"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "VIGIL"; color: "#c4961e"
            font.family: "Rubik Dirt"; font.pixelSize: 58; font.weight: Font.Normal; font.letterSpacing: 8
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#f44678" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "lighting the candles"; color: "#f44678"; opacity: 0.85
            font.family: "Rubik Dirt"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
