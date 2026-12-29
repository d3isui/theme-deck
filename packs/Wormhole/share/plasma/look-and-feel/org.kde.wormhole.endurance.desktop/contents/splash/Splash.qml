import QtQuick

Rectangle {
    id: root
    color: "#0c0c0d"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "wormhole"; color: "#f0eee8"
            font.family: "Sora"; font.pixelSize: 58; font.weight: Font.Medium; font.letterSpacing: 12
        }
        Item { anchors.horizontalCenter: parent.horizontalCenter; width: 220; height: 4
            Rectangle { anchors.fill: parent; radius: 2; color: Qt.rgba(0.5,0.5,0.5,0.25) }
            Rectangle { width: parent.width * Math.min(root.stage, 6) / 6; height: 4; radius: 2; color: "#f0aa5a"
                Behavior on width { NumberAnimation { duration: 400; easing.type: Easing.OutCubic } } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "the long way home"; color: "#f0aa5a"; opacity: 0.85
            font.family: "Sora"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
