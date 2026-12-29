import QtQuick

Rectangle {
    id: root
    color: "#f7f6f2"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "mobile"; color: "#141414"
            font.family: "Syne"; font.pixelSize: 44; font.weight: Font.DemiBold; font.letterSpacing: 6
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#ce2c20" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "balancing"; color: "#ce2c20"; opacity: 0.85
            font.family: "Syne"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
