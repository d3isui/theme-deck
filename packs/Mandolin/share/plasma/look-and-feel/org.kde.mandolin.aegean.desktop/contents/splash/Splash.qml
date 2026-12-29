import QtQuick

Rectangle {
    id: root
    color: "#f2f2ec"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "Mandolin"; color: "#182432"
            font.family: "Caudex"; font.pixelSize: 66; font.weight: Font.Normal; font.letterSpacing: 3
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#1e6eaa" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "someone is playing down by the harbour"; color: "#1e6eaa"; opacity: 0.85
            font.family: "Caudex"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
