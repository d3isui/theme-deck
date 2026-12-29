import QtQuick

Rectangle {
    id: root
    color: "#241a14"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "windowsill"; color: "#f8ecda"
            font.family: "Delius"; font.pixelSize: 62; font.weight: Font.Normal; font.letterSpacing: 2
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#d2a03c" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "the afternoon light comes through"; color: "#d2a03c"; opacity: 0.85
            font.family: "Delius"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
