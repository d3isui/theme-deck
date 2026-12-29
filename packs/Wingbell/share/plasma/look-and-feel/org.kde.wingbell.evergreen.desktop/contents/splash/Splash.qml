import QtQuick

Rectangle {
    id: root
    color: "#f4ecdc"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "Wingbell"; color: "#242820"
            font.family: "Mountains of Christmas"; font.pixelSize: 68; font.weight: Font.Bold; font.letterSpacing: 2
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#b4242c" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "every window lit tonight"; color: "#b4242c"; opacity: 0.85
            font.family: "Mountains of Christmas"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
