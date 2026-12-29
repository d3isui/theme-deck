import QtQuick

Rectangle {
    id: root
    color: "#a8202a"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "ledger"; color: "#221e1c"
            font.family: "Linden Hill"; font.pixelSize: 72; font.weight: Font.Normal; font.letterSpacing: 4
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#a81a16" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "another day on the trail"; color: "#a81a16"; opacity: 0.85
            font.family: "Linden Hill"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
