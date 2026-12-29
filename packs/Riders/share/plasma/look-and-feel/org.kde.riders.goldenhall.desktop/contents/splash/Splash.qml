import QtQuick

Rectangle {
    id: root
    color: "#c8b070"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "riders"; color: "#2c2214"
            font.family: "Eagle Lake"; font.pixelSize: 70; font.weight: Font.Normal; font.letterSpacing: 8
        }
        Item { anchors.horizontalCenter: parent.horizontalCenter; width: 220; height: 4
            Rectangle { anchors.fill: parent; radius: 2; color: Qt.rgba(0.5,0.5,0.5,0.25) }
            Rectangle { width: parent.width * Math.min(root.stage, 6) / 6; height: 4; radius: 2; color: "#286432"
                Behavior on width { NumberAnimation { duration: 400; easing.type: Easing.OutCubic } } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "hold the wall"; color: "#286432"; opacity: 0.85
            font.family: "Eagle Lake"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
