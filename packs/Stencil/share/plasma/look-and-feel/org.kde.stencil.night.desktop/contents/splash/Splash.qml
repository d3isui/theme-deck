import QtQuick

Rectangle {
    id: root
    color: "#16140f"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "[ STENCIL ]"; color: "#ccac70"
            font.family: "Saira Stencil One"; font.pixelSize: 58; font.weight: Font.Normal; font.letterSpacing: 6
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 4
            Repeater { model: 12; Rectangle { width: 14; height: 14; color: index < root.stage * 2 ? "#cc9c54" : Qt.rgba(0.5,0.5,0.5,0.25) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "spraying"; color: "#cc9c54"; opacity: 0.85
            font.family: "Saira Stencil One"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
