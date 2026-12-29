import QtQuick

Rectangle {
    id: root
    color: "#241c16"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "ledger"; color: "#f4e2be"
            font.family: "Linden Hill"; font.pixelSize: 72; font.weight: Font.Normal; font.letterSpacing: 4
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#ecb05a" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "another day on the trail"; color: "#ecb05a"; opacity: 0.85
            font.family: "Linden Hill"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
