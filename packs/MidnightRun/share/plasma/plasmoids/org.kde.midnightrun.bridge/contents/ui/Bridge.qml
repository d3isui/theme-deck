import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// Ship's bridge readout: radar (one blip per CPU core), reactor / shields / hull gauges.
Item {
    id: br
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color g: "#40f08c"
    property color c: "#3cc8ff"
    property color o: "#ff8c1e"
    property color text: "#d6f0e8"
    property color muted: "#6e8c96"
    property bool animate: true
    implicitWidth: 460
    implicitHeight: col.implicitHeight

    readonly property real shields: isFinite(d.mem) ? 100 - d.mem : NaN
    readonly property real hull: isFinite(d.cpuTemp) ? Math.max(0, Math.min(100, (d.cpuTemp - 30) / 65 * 100)) : NaN
    readonly property string alert: d.cpu > 90 ? "REACTOR CRITICAL" : (d.cpuTemp > 88 ? "HULL OVERHEATING" : (shields < 8 ? "SHIELDS FAILING" : ""))

    component Mono: Text { color: br.text; font.family: "monospace"; font.pixelSize: 12 }
    component Gauge: ColumnLayout {
        id: ga
        property string label: ""
        property real value: NaN
        property string readout: "--"
        property bool invert: false     // high is bad unless inverted
        readonly property bool bad: isFinite(value) && (invert ? value < 15 : value > 85)
        spacing: 3
        Layout.fillWidth: true
        RowLayout {
            Layout.fillWidth: true
            Mono { text: ga.label; color: br.muted; font.pixelSize: 11; font.letterSpacing: 2 }
            Item { Layout.fillWidth: true }
            Mono { text: ga.readout; color: ga.bad ? br.o : br.text; font.bold: true }
        }
        Row {
            Layout.fillWidth: true
            spacing: 2
            Repeater {
                model: 20
                Rectangle {
                    width: (ga.width - 19 * 2) / 20; height: 8; radius: 2
                    color: (index + 0.5) < (isFinite(ga.value) ? ga.value : 0) / 5 ? (ga.bad ? br.o : (index > 15 && !ga.invert ? br.o : br.g))
                                                                               : Qt.rgba(br.muted.r, br.muted.g, br.muted.b, 0.18)
                }
            }
        }
    }

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 10
        RowLayout {
            Layout.fillWidth: true
            Rectangle { width: 26; height: 6; radius: 3; color: br.o }
            Mono { text: "MIDNIGHT RUN"; color: br.g; font.bold: true; font.pixelSize: 16; font.letterSpacing: 4 }
            Item { Layout.fillWidth: true }
            Mono { text: "// " + String(br.info.host || "ship").toUpperCase(); color: br.o; font.bold: true }
        }
        RowLayout {
            Layout.fillWidth: true
            spacing: 16
            Item {
                id: radar
                width: 190; height: 190
                Canvas {
                    anchors.fill: parent
                    onPaint: {
                        var x = getContext("2d"); x.reset()
                        var r = width / 2
                        x.strokeStyle = Qt.rgba(br.g.r, br.g.g, br.g.b, 0.35); x.lineWidth = 1
                        for (var k = 1; k <= 4; k++) { x.beginPath(); x.arc(r, r, r * k / 4 - 1, 0, 2 * Math.PI); x.stroke() }
                        x.beginPath(); x.moveTo(r, 0); x.lineTo(r, 2 * r); x.moveTo(0, r); x.lineTo(2 * r, r); x.stroke()
                        x.strokeStyle = Qt.rgba(br.c.r, br.c.g, br.c.b, 0.6)
                        for (var t = 0; t < 36; t++) {
                            var a = t * Math.PI / 18
                            x.beginPath(); x.moveTo(r + Math.cos(a) * (r - 1), r + Math.sin(a) * (r - 1)); x.lineTo(r + Math.cos(a) * (r - 6), r + Math.sin(a) * (r - 6)); x.stroke()
                        }
                    }
                }
                Item {
                    id: sweep
                    anchors.fill: parent
                    Canvas {
                        anchors.fill: parent
                        onPaint: {
                            var x = getContext("2d"); x.reset()
                            var r = width / 2
                            for (var i = 0; i < 30; i++) {
                                x.fillStyle = Qt.rgba(br.g.r, br.g.g, br.g.b, 0.012 * (30 - i))
                                x.beginPath(); x.moveTo(r, r); x.arc(r, r, r - 2, -Math.PI / 2 - (i + 1) * 0.02, -Math.PI / 2 - i * 0.02); x.closePath(); x.fill()
                            }
                            x.strokeStyle = br.g; x.lineWidth = 2
                            x.beginPath(); x.moveTo(r, r); x.lineTo(r, 2); x.stroke()
                        }
                    }
                    RotationAnimation on rotation { from: 0; to: 360; duration: 3200; loops: Animation.Infinite; running: br.animate && br.visible && br.motion }
                }
                Repeater {
                    model: (br.d.cores || []).length
                    Rectangle {
                        readonly property real load: isFinite(br.d.cores[index]) ? br.d.cores[index] : 0
                        readonly property real ang: index / Math.max(1, (br.d.cores || []).length) * 2 * Math.PI - Math.PI / 2
                        readonly property real rad: (0.18 + 0.74 * load / 100) * (radar.width / 2 - 6)
                        width: 6 + load / 25; height: width; radius: width / 2
                        x: radar.width / 2 + Math.cos(ang) * rad - width / 2
                        y: radar.height / 2 + Math.sin(ang) * rad - height / 2
                        color: load > 85 ? br.o : br.c
                        Behavior on x { NumberAnimation { duration: 600 } }
                        Behavior on y { NumberAnimation { duration: 600 } }
                    }
                }
                Mono { anchors.bottom: parent.bottom; anchors.right: parent.right; text: ((br.d.cores || []).length) + " CORES"; color: br.muted; font.pixelSize: 11 }
            }
            ColumnLayout {
                Layout.fillWidth: true
                Layout.alignment: Qt.AlignTop
                spacing: 10
                Gauge { label: "REACTOR"; value: Number(br.d.cpu); readout: P.pct(br.d.cpu) + "%" }
                Gauge { label: "SHIELDS"; value: br.shields; invert: true; readout: P.pct(br.shields) + "%" }
                Gauge { label: "HULL TEMP"; value: br.hull; readout: P.temp(br.d.cpuTemp) }
                Gauge { visible: P.hasGpu(br.d); label: "WEAPONS (GPU)"; value: Number(br.d.gpu); readout: P.pct(br.d.gpu) + "%" }
                Gauge { visible: P.hasGpu(br.d); label: "MAGAZINE (VRAM)"; value: P.vramPct(br.d); readout: P.vram(br.d) }
                RowLayout {
                    Mono { text: "COMMS"; color: br.muted; font.pixelSize: 11; font.letterSpacing: 2 }
                    Item { Layout.fillWidth: true }
                    Mono { text: "▼ " + P.rate(br.d.rx) + "  ▲ " + P.rate(br.d.tx); color: br.c; font.pixelSize: 11 }
                }
            }
        }
        Rectangle {
            Layout.fillWidth: true; implicitHeight: 24; radius: 12
            color: Qt.rgba((br.alert ? br.o : br.g).r, (br.alert ? br.o : br.g).g, (br.alert ? br.o : br.g).b, 0.12)
            border.color: br.alert ? br.o : Qt.rgba(br.g.r, br.g.g, br.g.b, 0.5)
            Mono {
                id: st
                anchors.verticalCenter: parent.verticalCenter; x: 12
                text: br.alert ? "WARNING // " + br.alert : "ALL SYSTEMS GO"
                color: br.alert ? br.o : br.g; font.bold: true; font.letterSpacing: 2
                SequentialAnimation on opacity { running: !!br.alert && br.motion; loops: Animation.Infinite
                    NumberAnimation { to: 0.3; duration: 350 } NumberAnimation { to: 1; duration: 350 } }
            }
            Mono {
                anchors.verticalCenter: parent.verticalCenter; anchors.right: parent.right; anchors.rightMargin: 12
                text: "MISSION TIME " + P.uptime(br.d.uptime); color: br.muted; font.pixelSize: 11
            }
        }
    }
}
