import QtQuick

Rectangle {
    id: root
    color: "#f2dceb"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "casket"; color: "#280a1e"
            font.family: "Tilt Neon"; font.pixelSize: 56; font.weight: Font.Normal; font.letterSpacing: 10
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#d61478" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "rising"; color: "#d61478"; opacity: 0.85
            font.family: "Tilt Neon"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
