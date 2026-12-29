import QtQuick

Rectangle {
    id: root
    property int stage
    gradient: Gradient {
        GradientStop { position: 0; color: "#2f86d6" }
        GradientStop { position: 1; color: "#a8daf7" }
    }
    Column {
        anchors.centerIn: parent
        spacing: 26
        Image {
            id: orb
            anchors.horizontalCenter: parent.horizontalCenter
            source: "images/orb.svg"
            sourceSize.width: 110
            sourceSize.height: 110
            SequentialAnimation on scale {
                loops: Animation.Infinite
                NumberAnimation { from: 0.94; to: 1.04; duration: 900; easing.type: Easing.InOutSine }
                NumberAnimation { from: 1.04; to: 0.94; duration: 900; easing.type: Easing.InOutSine }
            }
        }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "Welcome"
            color: "white"
            font.pixelSize: 30
            font.weight: Font.Light
            style: Text.Raised
            styleColor: "#40000000"
        }
        Row {
            anchors.horizontalCenter: parent.horizontalCenter
            spacing: 6
            Repeater {
                model: 6
                Rectangle {
                    width: 10; height: 10; radius: 5
                    color: index < root.stage ? "#7fe0ff" : "#40ffffff"
                    border.color: "#80ffffff"
                }
            }
        }
    }
}
