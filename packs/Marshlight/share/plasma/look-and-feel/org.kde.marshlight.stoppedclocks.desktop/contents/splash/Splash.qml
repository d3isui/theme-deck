import QtQuick

Rectangle {
    id: root
    color: "#1e1b16"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "Marshlight"; color: "#f0e6ce"
            font.family: "Libre Caslon Display"; font.pixelSize: 70; font.weight: Font.Normal; font.letterSpacing: 3
        }
        Item { anchors.horizontalCenter: parent.horizontalCenter; width: 220; height: 4
            Rectangle { anchors.fill: parent; radius: 2; color: Qt.rgba(0.5,0.5,0.5,0.25) }
            Rectangle { width: parent.width * Math.min(root.stage, 6) / 6; height: 4; radius: 2; color: "#f0c878"
                Behavior on width { NumberAnimation { duration: 400; easing.type: Easing.OutCubic } } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "fog coming in off the river"; color: "#f0c878"; opacity: 0.85
            font.family: "Libre Caslon Display"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
