import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A 16-bit JRPG status screen: each component is a party member.
Item {
    id: ps
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    implicitWidth: 430
    implicitHeight: col.implicitHeight + 32
    property bool blink: true
    Timer { interval: 450; running: ps.motion; repeat: true; onTriggered: ps.blink = !ps.blink }
    onMotionChanged: if (!motion) blink = true

    function status(v, t) {
        if (t > 85) return ["HOT", "#ff6a6a"]
        if (v > 90) return ["BUSY", "#ffd23c"]
        if (t > 70) return ["WARM", "#ffd23c"]
        return ["OK", "#9cf0b0"]
    }
    function gil(n) { return isFinite(n) ? Math.round(n / 1073741824).toString().replace(/\B(?=(\d{3})+(?!\d))/g, ",") : "--" }

    // text box
    Rectangle {
        anchors.fill: parent
        radius: 8
        border.color: "#000000"; border.width: 1
        gradient: Gradient {
            GradientStop { position: 0.0; color: "#3448c4" }
            GradientStop { position: 1.0; color: "#0a0c46" }
        }
        Rectangle { anchors.fill: parent; anchors.margins: 1; radius: 7; color: "transparent"; border.color: "#f4f4ff"; border.width: 3 }
    }

    component Px: Text {
        color: "#f4f4ff"; font.family: "monospace"; font.bold: true; font.pixelSize: 14
        style: Text.Raised; styleColor: "#000000"
    }
    component Member: RowLayout {
        id: mem
        property string name: ""
        property real level: NaN
        property real temp: NaN
        property string bar2: ""
        property real bar2v: NaN
        property bool first: false
        Layout.fillWidth: true
        spacing: 8
        Px { text: (mem.first && ps.blink) ? "▶" : " "; Layout.preferredWidth: 14 }
        ColumnLayout {
            spacing: 3
            Layout.fillWidth: true
            RowLayout {
                Layout.fillWidth: true
                Px { text: mem.name; Layout.preferredWidth: 90 }
                Px { text: "LV"; color: "#a8b4ff"; font.pixelSize: 11 }
                Px { text: isFinite(mem.level) ? String(Math.round(mem.level)).padStart(3, " ") : " --"; Layout.preferredWidth: 34 }
                Item { Layout.fillWidth: true }
                Px { text: ps.status(mem.level, mem.temp)[0]; color: ps.status(mem.level, mem.temp)[1]; font.pixelSize: 12 }
            }
            RowLayout {
                Layout.fillWidth: true
                Px { text: mem.bar2; color: "#a8b4ff"; font.pixelSize: 11; Layout.preferredWidth: 34 }
                Item {
                    Layout.fillWidth: true; implicitHeight: 8
                    Rectangle { anchors.fill: parent; color: "#06072a"; border.color: "#000000" }
                    Rectangle {
                        x: 1; y: 1; height: parent.height - 2
                        width: (parent.width - 2) * Math.max(0, Math.min(100, isFinite(mem.bar2v) ? mem.bar2v : 0)) / 100
                        color: mem.bar2v > 85 ? "#ff6a6a" : (mem.bar2v > 60 ? "#ffd23c" : "#6cf0a0")
                        Behavior on width { NumberAnimation { duration: 400 } }
                    }
                }
                Px { text: isFinite(mem.temp) ? Math.round(mem.temp) + "°" : ""; font.pixelSize: 11; Layout.preferredWidth: 34; horizontalAlignment: Text.AlignRight }
            }
        }
    }

    ColumnLayout {
        id: col
        x: 16; y: 16; width: parent.width - 32
        spacing: 10
        RowLayout {
            Layout.fillWidth: true
            Px { text: "PARTY"; font.pixelSize: 18; font.letterSpacing: 3 }
            Item { Layout.fillWidth: true }
            Px { text: String(ps.info.host || "").toUpperCase(); color: "#ffd23c"; font.pixelSize: 12 }
        }
        Member { first: true; name: "CPU"; level: Number(ps.d.cpu); temp: Number(ps.d.cpuTemp); bar2: "LOAD"; bar2v: Number(ps.d.cpu) }
        Member { name: "MEMORY"; level: Number(ps.d.mem); bar2: "USE"; bar2v: Number(ps.d.mem) }
        Member { visible: P.hasGpu(ps.d); name: "GPU"; level: Number(ps.d.gpu); temp: Number(ps.d.gpuTemp); bar2: "VRAM"; bar2v: P.vramPct(ps.d) }
        Px { visible: P.hasGpu(ps.d); text: "VRAM " + P.vram(ps.d); color: "#a8b4ff"; font.pixelSize: 11; Layout.leftMargin: 22; Layout.topMargin: -6 }
        Member { name: "DISK"; level: Number(ps.d.disk); bar2: "FULL"; bar2v: Number(ps.d.disk) }
        Rectangle { Layout.fillWidth: true; implicitHeight: 2; color: "#f4f4ff"; opacity: 0.6 }
        RowLayout {
            Layout.fillWidth: true
            Px { text: "TIME"; color: "#a8b4ff"; font.pixelSize: 12 }
            Px {
                text: isFinite(ps.d.uptime) ? Math.floor(ps.d.uptime / 3600) + ":" + String(Math.floor(ps.d.uptime % 3600 / 60)).padStart(2, "0") : "--:--"
            }
            Item { Layout.fillWidth: true }
            Px { text: "GIL"; color: "#a8b4ff"; font.pixelSize: 12 }
            Px { text: ps.gil(ps.d.diskTotal - ps.d.diskUsed) }
        }
        Px { text: "↓ " + P.rate(ps.d.rx) + "   ↑ " + P.rate(ps.d.tx); font.pixelSize: 11; color: "#c8ceff" }
    }
}
