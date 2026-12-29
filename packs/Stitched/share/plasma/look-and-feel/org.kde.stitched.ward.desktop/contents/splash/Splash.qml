import QtQuick

Rectangle {
    id: root
    color: "#bcd8b6"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "stitched"; color: "#1c1630"
            font.family: "Creepster"; font.pixelSize: 64; font.weight: Font.Normal; font.letterSpacing: 3
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#f0468c" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "it's alive"; color: "#f0468c"; opacity: 0.85
            font.family: "Creepster"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
