import QtQuick

Rectangle {
    id: root
    color: "#111216"

    property int stage

    Item {
        id: content
        anchors.centerIn: parent
        width: 180
        height: 28 + 36 + 2
        opacity: 0

        Rectangle {
            id: sun
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.top: parent.top
            width: 28
            height: 28
            radius: 14
            color: "#d9543a"
        }

        Rectangle {
            id: track
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.bottom: parent.bottom
            width: parent.width
            height: 2
            radius: 1
            color: "#2c2d33"

            Rectangle {
                height: parent.height
                radius: 1
                color: "#e9e5dd"
                opacity: 0.55
                width: parent.width * Math.min(root.stage, 6) / 6
                Behavior on width { NumberAnimation { duration: 400; easing.type: Easing.OutCubic } }
            }
        }

        NumberAnimation on opacity { from: 0; to: 1; duration: 600; easing.type: Easing.OutCubic; running: true }
    }
}
