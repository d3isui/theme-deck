import QtQuick

Rectangle {
    id: root
    color: "#141620"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "Scrollrun"; color: "#f8f0e4"
            font.family: "Mogra"; font.pixelSize: 68; font.weight: Font.Normal; font.letterSpacing: 2
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 4
            Repeater { model: 12; Rectangle { width: 14; height: 14; color: index < root.stage * 2 ? "#f0781e" : Qt.rgba(0.5,0.5,0.5,0.25) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "never back down from the next exam"; color: "#f0781e"; opacity: 0.85
            font.family: "Mogra"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
