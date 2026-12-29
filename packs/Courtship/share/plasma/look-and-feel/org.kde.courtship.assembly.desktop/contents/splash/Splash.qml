import QtQuick

Rectangle {
    id: root
    color: "#f2e8da"
    property int stage
    Column {
        anchors.centerIn: parent
        spacing: 26
        opacity: 0
        NumberAnimation on opacity { from: 0; to: 1; duration: 700; running: true }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            text: "Courtship"; color: "#322828"
            font.family: "Sorts Mill Goudy"; font.pixelSize: 72; font.weight: Font.Normal; font.letterSpacing: 3
        }
        Row { anchors.horizontalCenter: parent.horizontalCenter; spacing: 10
            Repeater { model: 6; Rectangle { width: 10; height: 10; radius: 5; color: index < root.stage ? "#aa505a" : Qt.rgba(0.5,0.5,0.5,0.3) } } }
        Text {
            anchors.horizontalCenter: parent.horizontalCenter
            visible: text.length > 0
            text: "the next dance is promised"; color: "#aa505a"; opacity: 0.85
            font.family: "Sorts Mill Goudy"; font.pixelSize: 13; font.letterSpacing: 3
        }
    }
}
