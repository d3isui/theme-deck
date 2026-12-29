import QtQuick

Rectangle {
    id: root
    color: "#f4f2ec"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "REDTRAIL"; color: "#0e0c10"
            font.family: "Fugaz One"; font.pixelSize: 64; font.weight: Font.Normal; font.letterSpacing: 4
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 4
            Repeater { model: 12; Rectangle { width: 14; height: 14; color: index < root.stage * 2 ? "#ec1e24" : Qt.rgba(0.5,0.5,0.5,0.25) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "the whole city in your rear-view mirror"; color: "#ec1e24"; opacity: 0.85
            font.family: "Fugaz One"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
