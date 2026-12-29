import QtQuick

Rectangle {
    id: root
    color: "#0a0a0c"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "SCREENTONE"; color: "#f6f8fa"
            font.family: "Dela Gothic One"; font.pixelSize: 58; font.weight: Font.Normal; font.letterSpacing: 6
        }
        Item { anchors.horizontalCenter: parent.horizontalCenter; width: 220; height: 4
            Rectangle { anchors.fill: parent; radius: 2; color: Qt.rgba(0.5,0.5,0.5,0.25) }
            Rectangle { width: parent.width * Math.min(root.stage, 6) / 6; height: 4; radius: 2; color: "#b8cce2"
                Behavior on width { NumberAnimation { duration: 400; easing.type: Easing.OutCubic } } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "inking the page"; color: "#b8cce2"; opacity: 0.85
            font.family: "Dela Gothic One"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
