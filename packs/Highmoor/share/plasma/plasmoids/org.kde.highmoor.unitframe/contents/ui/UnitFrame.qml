import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A character frame: portrait with level, health (free CPU), mana (free memory), experience (disk), buffs.
Item {
    id: uf
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    implicitWidth: 450
    implicitHeight: 200
    readonly property color gold: "#d4aa50"
    readonly property color goldHi: "#fce296"
    readonly property color goldLo: "#7a561e"
    readonly property color rim: "#22180c"

    component Bar: Item {
        id: bar
        property real value: NaN        // 0..100 fill
        property color c1: "#3cc83c"
        property color c2: "#1a6e1a"
        property string label: ""
        property string rtext: ""
        height: 22
        Rectangle { anchors.fill: parent; color: uf.rim; radius: 2 }
        Rectangle { anchors.fill: parent; anchors.margins: 1; color: "#0c0a08"; radius: 2; border.color: uf.goldLo }
        Rectangle {
            x: 2; y: 2; height: parent.height - 4; radius: 1
            width: Math.max(0, (parent.width - 4) * Math.max(0, Math.min(100, isFinite(bar.value) ? bar.value : 0)) / 100)
            gradient: Gradient {
                GradientStop { position: 0.0; color: Qt.lighter(bar.c1, 1.35) }
                GradientStop { position: 0.45; color: bar.c1 }
                GradientStop { position: 1.0; color: bar.c2 }
            }
            Behavior on width { NumberAnimation { duration: 500; easing.type: Easing.OutCubic } }
            clip: true
            Rectangle {   // idle: a shine runs along the bar
                visible: uf.shine > 0 && uf.shine < 1
                x: -30 + (bar.width + 60) * uf.shine; width: 26; height: parent.height
                gradient: Gradient { orientation: Gradient.Horizontal
                    GradientStop { position: 0; color: "#00ffffff" } GradientStop { position: 0.5; color: "#90ffffff" } GradientStop { position: 1; color: "#00ffffff" } }
            }
        }
        Text { anchors.verticalCenter: parent.verticalCenter; x: 8; text: bar.label; color: "white"; font.pixelSize: 12; font.bold: true; style: Text.Outline; styleColor: "#000000" }
        Text { anchors.verticalCenter: parent.verticalCenter; anchors.right: parent.right; anchors.rightMargin: 8; text: bar.rtext; color: "white"; font.pixelSize: 12; font.bold: true; style: Text.Outline; styleColor: "#000000" }
    }
    property real shine: 0
    NumberAnimation { id: shineA; target: uf; property: "shine"; from: 0; to: 1; duration: 1400; easing.type: Easing.InOutSine }
    Timer { interval: 9000; running: uf.motion; repeat: true; onTriggered: shineA.restart() }
    component Buff: Rectangle {
        id: bf
        property string t1: ""
        property string t2: ""
        property color tint: "#6a4a20"
        width: 46; height: 46; radius: 3
        color: uf.rim; border.color: uf.gold; border.width: 2
        Rectangle { anchors.fill: parent; anchors.margins: 3; radius: 2
            gradient: Gradient { GradientStop { position: 0; color: Qt.lighter(bf.tint, 1.4) } GradientStop { position: 1; color: bf.tint } } }
        Text { anchors.horizontalCenter: parent.horizontalCenter; y: 6; text: parent.t1; color: uf.goldHi; font.pixelSize: 10; font.bold: true; style: Text.Outline; styleColor: "#000" }
        Text { anchors.horizontalCenter: parent.horizontalCenter; anchors.bottom: parent.bottom; anchors.bottomMargin: 5; text: parent.t2; color: "white"; font.pixelSize: 11; font.bold: true; style: Text.Outline; styleColor: "#000" }
    }

    // portrait
    Item {
        id: portrait
        x: 4; y: 4; width: 110; height: 110
        Rectangle { anchors.fill: parent; radius: width / 2; color: uf.rim }
        Rectangle { anchors.fill: parent; anchors.margins: 2; radius: width / 2
            gradient: Gradient { GradientStop { position: 0; color: uf.goldHi } GradientStop { position: 0.5; color: uf.gold } GradientStop { position: 1; color: uf.goldLo } } }
        Rectangle { anchors.fill: parent; anchors.margins: 8; radius: width / 2
            gradient: Gradient { GradientStop { position: 0; color: "#3a2c4e" } GradientStop { position: 1; color: "#120c1a" } } }
        Canvas {   // a simple crest: shield with the host's initial
            anchors.fill: parent; anchors.margins: 24
            onPaint: {
                var c = getContext("2d"); c.reset()
                var w = width, h = height
                c.beginPath(); c.moveTo(w * 0.1, h * 0.1); c.lineTo(w * 0.9, h * 0.1); c.lineTo(w * 0.9, h * 0.5)
                c.quadraticCurveTo(w * 0.9, h * 0.85, w * 0.5, h); c.quadraticCurveTo(w * 0.1, h * 0.85, w * 0.1, h * 0.5); c.closePath()
                var g = c.createLinearGradient(0, 0, 0, h); g.addColorStop(0, "#a8282a"); g.addColorStop(1, "#4a0e10")
                c.fillStyle = g; c.fill(); c.strokeStyle = "#fce296"; c.lineWidth = 2; c.stroke()
            }
        }
        Text { anchors.centerIn: parent; anchors.verticalCenterOffset: -2; text: String(uf.info.host || "?").charAt(0).toUpperCase(); color: uf.goldHi; font.pixelSize: 30; font.bold: true; font.family: "serif"; style: Text.Outline; styleColor: "#000" }
        // level badge
        Rectangle {
            x: -2; y: parent.height - 36; width: 38; height: 38; radius: 19
            color: uf.rim; border.color: uf.gold; border.width: 2
            Text { anchors.centerIn: parent; text: isFinite(uf.d.uptime) ? Math.max(1, Math.floor(uf.d.uptime / 86400) + 1) : "?"; color: uf.goldHi; font.pixelSize: 15; font.bold: true }
        }
    }
    ColumnLayout {
        x: 124; y: 10; width: parent.width - 130
        spacing: 5
        // nameplate
        Rectangle {
            Layout.fillWidth: true; implicitHeight: 26; radius: 3
            color: uf.rim; border.color: uf.goldLo
            Text { anchors.verticalCenter: parent.verticalCenter; x: 10; text: String(uf.info.host || "adventurer"); color: uf.goldHi; font.pixelSize: 15; font.bold: true; font.family: "serif" }
            Text { anchors.verticalCenter: parent.verticalCenter; anchors.right: parent.right; anchors.rightMargin: 10; text: (uf.info.os || "") ; color: "#c8b48a"; font.pixelSize: 11 }
        }
        Bar { Layout.fillWidth: true; value: isFinite(uf.d.cpu) ? 100 - uf.d.cpu : NaN; c1: uf.d.cpu > 85 ? "#d23c28" : "#38b830"; c2: uf.d.cpu > 85 ? "#6e1408" : "#145c10"
              label: "Health"; rtext: "CPU " + P.pct(uf.d.cpu) + "%" }
        Bar { Layout.fillWidth: true; value: isFinite(uf.d.mem) ? 100 - uf.d.mem : NaN; c1: "#3c78e6"; c2: "#102c7a"
              label: "Mana"; rtext: P.bytes(uf.d.memTotal - uf.d.memUsed) + " free" }
        Bar { Layout.fillWidth: true; height: 14; value: Number(uf.d.disk); c1: "#a050d8"; c2: "#4a1a6e"
              label: ""; rtext: "" }
        Text { text: "Experience  " + P.bytes(uf.d.diskUsed) + " / " + P.bytes(uf.d.diskTotal); color: "#c8b48a"; font.pixelSize: 11 }
    }
    Row {
        x: 124; y: 142; spacing: 6
        Buff { t1: "HEAT"; t2: P.temp(uf.d.cpuTemp).replace("°C", "°"); tint: uf.d.cpuTemp > 85 ? "#a02010" : "#8a4a14" }
        Buff { visible: P.hasGpu(uf.d); t1: "GPU"; t2: P.pct(uf.d.gpu) + "%"; tint: "#2a5a8a" }
        Buff { visible: P.hasGpu(uf.d); t1: "VRAM"; t2: P.bytes(uf.d.vramUsed, 1); tint: "#3a3a8a" }
        Buff { t1: "LOAD"; t2: String(uf.d.load || "--").split(" ")[0]; tint: "#4a6a1a" }
        Buff { t1: "▼ NET"; t2: P.bytes(uf.d.rx, 0); tint: "#1a5a5a" }
        Buff { t1: "TIME"; t2: isFinite(uf.d.uptime) ? Math.floor(uf.d.uptime / 3600) + "h" : "--"; tint: "#5a3a6a" }
    }
}
