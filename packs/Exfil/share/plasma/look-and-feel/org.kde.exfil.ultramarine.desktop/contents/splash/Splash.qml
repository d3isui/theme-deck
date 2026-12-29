import QtQuick

Rectangle {
    id: root
    color: "#2a36e0"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "EXFIL"; color: "#deff50"
            font.family: "Teko"; font.pixelSize: 80; font.weight: Font.DemiBold; font.letterSpacing: 12
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 4
            Repeater { model: 12; Rectangle { width: 14; height: 14; color: index < root.stage * 2 ? "#deff50" : Qt.rgba(0.5,0.5,0.5,0.25) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "dropping in"; color: "#deff50"; opacity: 0.85
            font.family: "Teko"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
