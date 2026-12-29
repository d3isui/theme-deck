import QtQuick

Rectangle {
    id: root
    color: "#d4d2cc"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "formwork"; color: "#222222"
            font.family: "Space Grotesk"; font.pixelSize: 40; font.weight: Font.Medium; font.letterSpacing: 8
        }
        Item { anchors.horizontalCenter: parent.horizontalCenter; width: 220; height: 4
            Rectangle { anchors.fill: parent; radius: 2; color: Qt.rgba(0.5,0.5,0.5,0.25) }
            Rectangle { width: parent.width * Math.min(root.stage, 6) / 6; height: 4; radius: 2; color: "#ce8c34"
                Behavior on width { NumberAnimation { duration: 400; easing.type: Easing.OutCubic } } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "curing"; color: "#ce8c34"; opacity: 0.85
            font.family: "Space Grotesk"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
