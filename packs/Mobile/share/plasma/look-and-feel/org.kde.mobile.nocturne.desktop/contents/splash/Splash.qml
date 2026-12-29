import QtQuick

Rectangle {
    id: root
    color: "#151517"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "mobile"; color: "#eceae4"
            font.family: "Syne"; font.pixelSize: 44; font.weight: Font.DemiBold; font.letterSpacing: 6
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#e84834" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "balancing"; color: "#e84834"; opacity: 0.85
            font.family: "Syne"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
