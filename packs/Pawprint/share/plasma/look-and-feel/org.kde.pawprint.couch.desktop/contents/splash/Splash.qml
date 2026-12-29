import QtQuick

Rectangle {
    id: root
    color: "#9a9a9e"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "Pawprint"; color: "#1e1a18"
            font.family: "Mali"; font.pixelSize: 72; font.weight: Font.Bold; font.letterSpacing: 2
        }
        Item { anchors.horizontalCenter: parent.horizontalCenter; width: 220; height: 4
            Rectangle { anchors.fill: parent; radius: 2; color: Qt.rgba(0.5,0.5,0.5,0.25) }
            Rectangle { width: parent.width * Math.min(root.stage, 6) / 6; height: 4; radius: 2; color: "#be7c42"
                Behavior on width { NumberAnimation { duration: 400; easing.type: Easing.OutCubic } } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "getting off the couch…"; color: "#be7c42"; opacity: 0.85
            font.family: "Mali"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
