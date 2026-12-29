import QtQuick

Rectangle {
    id: root
    color: "#09131e"
    property int stage
    Item {
        anchors.centerIn: parent
        width: 260; height: 260
        Repeater {
            model: 4
            Rectangle {
                id: ring
                anchors.centerIn: parent
                width: 20; height: width; radius: width / 2
                color: "transparent"; border.color: "#3fd0d9"; border.width: 1.5
                opacity: 0
                SequentialAnimation {
                    running: true; loops: Animation.Infinite
                    PauseAnimation { duration: index * 700 }
                    ParallelAnimation {
                        NumberAnimation { target: ring; property: "width"; from: 20; to: 260; duration: 2800; easing.type: Easing.OutSine }
                        NumberAnimation { target: ring; property: "opacity"; from: 0.9; to: 0; duration: 2800; easing.type: Easing.InQuad }
                    }
                }
            }
        }
        Rectangle { anchors.centerIn: parent; width: 14; height: 14; radius: 7; color: "#3fd0d9" }
    }
    Text {
        anchors.horizontalCenter: parent.horizontalCenter
        y: parent.height / 2 + 160
        text: "liquid"
        color: "#d6ecf4"; opacity: 0.8
        font.pixelSize: 26; font.weight: Font.Light; font.letterSpacing: 8
    }
    Rectangle {
        anchors.horizontalCenter: parent.horizontalCenter
        y: parent.height / 2 + 206
        width: 160 * Math.min(root.stage, 6) / 6; height: 3; radius: 1.5; color: "#3fd0d9"
        Behavior on width { NumberAnimation { duration: 500; easing.type: Easing.OutCubic } }
    }
}
