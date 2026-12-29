import QtQuick

Rectangle {
    id: root
    color: "#8a8e8c"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "covert"; color: "#1c1e1e"
            font.family: "Bai Jamjuree"; font.pixelSize: 64; font.weight: Font.DemiBold; font.letterSpacing: 12
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#961e1e" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "mission briefing"; color: "#961e1e"; opacity: 0.85
            font.family: "Bai Jamjuree"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
