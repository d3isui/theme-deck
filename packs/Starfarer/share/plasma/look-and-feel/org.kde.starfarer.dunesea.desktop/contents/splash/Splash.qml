import QtQuick

Rectangle {
    id: root
    color: "#d8bc8c"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "starfarer"; color: "#2e2218"
            font.family: "Turret Road"; font.pixelSize: 64; font.weight: Font.Medium; font.letterSpacing: 10
        }
        Item { anchors.horizontalCenter: parent.horizontalCenter; width: 220; height: 4
            Rectangle { anchors.fill: parent; radius: 2; color: Qt.rgba(0.5,0.5,0.5,0.25) }
            Rectangle { width: parent.width * Math.min(root.stage, 6) / 6; height: 4; radius: 2; color: "#aa5a32"
                Behavior on width { NumberAnimation { duration: 400; easing.type: Easing.OutCubic } } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "jumping to lightspeed"; color: "#aa5a32"; opacity: 0.85
            font.family: "Turret Road"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
