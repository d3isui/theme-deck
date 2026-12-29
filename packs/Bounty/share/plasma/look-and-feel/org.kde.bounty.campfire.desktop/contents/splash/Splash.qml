import QtQuick

Rectangle {
    id: root
    color: "#2a1e18"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "bounty"; color: "#fae2ba"
            font.family: "Sancreek"; font.pixelSize: 70; font.weight: Font.Normal; font.letterSpacing: 6
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#e26e28" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "ride out at sundown"; color: "#e26e28"; opacity: 0.85
            font.family: "Sancreek"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
