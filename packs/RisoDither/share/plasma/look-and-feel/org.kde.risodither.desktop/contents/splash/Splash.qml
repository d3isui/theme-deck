import QtQuick

Rectangle {
    id: root
    color: "#0b0e1e"

    property int stage

    Item {
        anchors.centerIn: parent
        width: 192
        height: 192 + 40 + 12

        Image {
            id: sun
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.top: parent.top
            source: "images/sun.png"
            smooth: false
            width: 192
            height: 192
        }

        Row {
            id: blocks
            anchors.horizontalCenter: parent.horizontalCenter
            anchors.top: sun.bottom
            anchors.topMargin: 40
            spacing: 6

            Repeater {
                model: 6
                Rectangle {
                    width: 18
                    height: 12
                    color: index < root.stage ? "#ff48b0" : "#2f3760"
                    Rectangle {
                        visible: index < root.stage
                        x: 3; y: 3
                        width: parent.width; height: parent.height
                        z: -1
                        color: "#19b5ad"
                    }
                }
            }
        }
    }
}
