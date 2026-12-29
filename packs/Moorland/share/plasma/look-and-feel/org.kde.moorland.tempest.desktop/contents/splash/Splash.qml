import QtQuick

Rectangle {
    id: root
    color: "#1c1e22"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "Moorland"; color: "#e8e8ec"
            font.family: "Cormorant Unicase"; font.pixelSize: 68; font.weight: Font.Medium; font.letterSpacing: 4
        }
        Item { anchors.horizontalCenter: parent.horizontalCenter; width: 220; height: 4
            Rectangle { anchors.fill: parent; radius: 2; color: Qt.rgba(0.5,0.5,0.5,0.25) }
            Rectangle { width: parent.width * Math.min(root.stage, 6) / 6; height: 4; radius: 2; color: "#be96c8"
                Behavior on width { NumberAnimation { duration: 400; easing.type: Easing.OutCubic } } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "the wind never drops up here"; color: "#be96c8"; opacity: 0.85
            font.family: "Cormorant Unicase"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
