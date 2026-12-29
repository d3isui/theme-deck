import QtQuick

Rectangle {
    id: root
    color: "#1c1c1c"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "snowglobe"; color: "#f0f0ec"
            font.family: "Old Standard TT"; font.pixelSize: 60; font.weight: Font.Bold; font.letterSpacing: 6
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#dcdcd6" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "late edition"; color: "#dcdcd6"; opacity: 0.85
            font.family: "Old Standard TT"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
