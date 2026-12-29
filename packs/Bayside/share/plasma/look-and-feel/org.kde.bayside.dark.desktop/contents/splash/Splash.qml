import QtQuick

Rectangle {
    id: root
    color: "#000000"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "Bayside"; color: "#f5f5f7"
            font.family: "sans-serif"; font.pixelSize: 44; font.weight: Font.Light; font.letterSpacing: 1
        }
        Item { anchors.horizontalCenter: parent.horizontalCenter; width: 220; height: 4
            Rectangle { anchors.fill: parent; radius: 2; color: Qt.rgba(0.5,0.5,0.5,0.25) }
            Rectangle { width: parent.width * Math.min(root.stage, 6) / 6; height: 4; radius: 2; color: "#0a84ff"
                Behavior on width { NumberAnimation { duration: 400; easing.type: Easing.OutCubic } } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: ""; color: "#0a84ff"; opacity: 0.85
            font.family: "sans-serif"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
