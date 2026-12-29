import QtQuick

Rectangle {
    id: root
    color: "#2a0a0e"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "Governess"; color: "#f6e8de"
            font.family: "Lustria"; font.pixelSize: 68; font.weight: Font.Normal; font.letterSpacing: 3
        }
        Item { anchors.horizontalCenter: parent.horizontalCenter; width: 220; height: 4
            Rectangle { anchors.fill: parent; radius: 2; color: Qt.rgba(0.5,0.5,0.5,0.25) }
            Rectangle { width: parent.width * Math.min(root.stage, 6) / 6; height: 4; radius: 2; color: "#e6be78"
                Behavior on width { NumberAnimation { duration: 400; easing.type: Easing.OutCubic } } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "a long walk across the heath"; color: "#e6be78"; opacity: 0.85
            font.family: "Lustria"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
