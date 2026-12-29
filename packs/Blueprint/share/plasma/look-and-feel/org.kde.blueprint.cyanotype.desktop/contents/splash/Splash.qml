import QtQuick

Rectangle {
    id: root
    color: "#103260"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "BLUEPRINT"; color: "#e8f0f8"
            font.family: "Architects Daughter"; font.pixelSize: 46; font.weight: Font.Normal; font.letterSpacing: 8
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 4
            Repeater { model: 12; Rectangle { width: 14; height: 14; color: index < root.stage * 2 ? "#e8f0f8" : Qt.rgba(0.5,0.5,0.5,0.25) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "SHEET 1 OF 1"; color: "#e8f0f8"; opacity: 0.85
            font.family: "Architects Daughter"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
