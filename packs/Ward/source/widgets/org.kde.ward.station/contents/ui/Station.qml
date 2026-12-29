import QtQuick
import "../code/parse.js" as P

// The nurses' station window: a wall clock and a daily schedule board above a counter. On the counter a tray of paper cups
// — one per processor core, filled to that core's load — and a clipboard chart listing processor, memory, graphics load and
// video memory used / total (disk and swap without a graphics card) with tick boxes and bars, plus load, process count and
// uptime. The speaker grille pulses gently with the processor while idle.
Item {
    id: s
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#1c2822"
    property color muted: "#60746a"
    property color accent: "#327860"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Archivo Narrow"
    property date now: new Date()
    property real t: 0
    implicitWidth: 460
    implicitHeight: 440
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: s.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var cores: (d.cores && d.cores.length) ? d.cores.slice(0, 8) : [v(d.cpu)]
    readonly property var chart: [ { n: "Processor", f: v(d.cpu), s: Math.round(v(d.cpu)) + "%" },
                                   { n: "Memory", f: v(d.mem), s: P.bytes(d.memUsed, 1) + " / " + P.bytes(d.memTotal, 0) },
                                   gpu ? { n: "Graphics", f: v(d.gpu), s: Math.round(v(d.gpu)) + "%" } : { n: "Disk", f: v(d.disk), s: Math.round(v(d.disk)) + "%" },
                                   gpu ? { n: "Video memory", f: v(P.vramPct(d)), s: P.vram(d) } : { n: "Swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1) } ]

    Rectangle { anchors.fill: parent; color: "#cfe2d6"; radius: 3 }
    Rectangle { y: 150; width: parent.width; height: 2; color: "#9cbcaa" }
    Rectangle {   // wall clock
        x: 22; y: 16; width: 120; height: 120; radius: 60; color: "#fafaf4"; border.color: "#5a6664"; border.width: 4
        Repeater { model: 12; Rectangle { x: 58 + 46 * Math.sin(index * Math.PI / 6) - 1; y: 58 - 46 * Math.cos(index * Math.PI / 6) - 4; width: 3; height: 8; color: "#2a3430"; rotation: index * 30 } }
        Rectangle { x: 58; y: 28; width: 4; height: 32; radius: 2; color: "#1c2822"; transformOrigin: Item.Bottom; rotation: (s.now.getHours() % 12 + s.now.getMinutes() / 60) * 30 }
        Rectangle { x: 59; y: 16; width: 2; height: 44; color: "#1c2822"; transformOrigin: Item.Bottom; rotation: s.now.getMinutes() * 6 }
        Rectangle { x: 55; y: 55; width: 10; height: 10; radius: 5; color: "#aa3232" }
    }
    Rectangle {   // schedule board
        x: 160; y: 16; width: 200; height: 120; color: "#24302c"; border.color: "#5a6664"; border.width: 3
        Text { x: 12; y: 6; text: "TODAY"; color: "#b0d4be"; font.family: s.face; font.weight: Font.Bold; font.pixelSize: 12; font.letterSpacing: 3 }
        Text { x: 12; y: 22; text: Qt.formatTime(s.now, "HH:mm"); color: "#f4f4ec"; font.family: s.face; font.weight: Font.Bold; font.pixelSize: 50 }
        Text { x: 12; y: 88; text: Qt.formatDate(s.now, "dddd d MMMM").toUpperCase(); color: "#b0d4be"; font.family: s.face; font.weight: Font.DemiBold; font.pixelSize: 13 }
    }
    Rectangle {   // speaker
        x: 376; y: 22; width: 66; height: 66; radius: 6; color: "#8a9694"
        Grid { anchors.centerIn: parent; columns: 5; spacing: 5
            Repeater { model: 25; Rectangle { width: 6; height: 6; radius: 3; color: "#3a4442"; opacity: s.motion ? 0.6 + 0.4 * Math.abs(Math.sin(s.t * (1 + s.v(s.d.cpu) / 40) + index)) : 0.9 } } }
    }
    Text { x: 380; y: 98; text: "load " + String(s.d.load || "0").split(" ")[0]; color: "#3c4c46"; font.family: s.face; font.weight: Font.DemiBold; font.pixelSize: 13 }
    Text { x: 380; y: 116; text: (s.d.procs || 0) + " in care"; color: "#3c4c46"; font.family: s.face; font.pixelSize: 12 }
    Rectangle { y: 290; width: parent.width; height: 150; color: "#e6eee8"; border.color: "#9cbcaa" }
    Rectangle {   // the tray of cups
        x: 18; y: 172; width: 150; height: 110; radius: 4; color: "#b4bcba"; border.color: "#7a8684"
        Grid { x: 10; y: 10; columns: 4; spacing: 8
            Repeater { model: s.cores
                Item { width: 26; height: 40
                    Canvas { anchors.fill: parent; property real f: s.v(modelData); onFChanged: requestPaint()
                        onPaint: { var g = getContext("2d"); g.reset()
                            g.fillStyle = "#fafaf4"; g.strokeStyle = "#7a8684"; g.beginPath(); g.moveTo(1, 4); g.lineTo(25, 4); g.lineTo(21, 38); g.lineTo(5, 38); g.closePath(); g.fill(); g.stroke()
                            var hh = 32 * f / 100, top = 38 - hh, wl = 1 + (top - 4) / 34 * 4
                            g.fillStyle = f > 85 ? "#c84a3a" : "#4aa07c"; g.beginPath(); g.moveTo(wl + 1, top); g.lineTo(25 - wl - 1, top); g.lineTo(20.5, 37); g.lineTo(5.5, 37); g.closePath(); g.fill() } } } } }
    }
    Rectangle {   // clipboard chart
        x: 186; y: 160; width: 256; height: 266; radius: 4; color: "#a07a4a"
        Rectangle { x: 8; y: 12; width: parent.width - 16; height: parent.height - 20; color: "#fcfcf6" }
        Rectangle { anchors.horizontalCenter: parent.horizontalCenter; y: 2; width: 70; height: 16; radius: 3; color: "#8a9694" }
        Column { x: 20; y: 28; spacing: 9
            Repeater { model: s.chart
                Column { spacing: 3
                    Row { spacing: 8
                        Rectangle { width: 13; height: 13; color: "transparent"; border.color: "#3c5078"; border.width: 1.4
                            Canvas { anchors.fill: parent; visible: modelData.f < 85
                                onPaint: { var g = getContext("2d"); g.strokeStyle = "#3c5078"; g.lineWidth = 1.8; g.beginPath(); g.moveTo(2.5, 6.5); g.lineTo(5.5, 10); g.lineTo(11, 2.5); g.stroke() } } }
                        Text { text: modelData.n; color: "#1c2822"; font.family: s.face; font.weight: Font.DemiBold; font.pixelSize: 14; width: 100 }
                        Text { text: modelData.s; color: "#3c5078"; font.family: s.face; font.pixelSize: 12 } }
                    Rectangle { width: 210; height: 6; color: "#e0e6e2"
                        Rectangle { width: parent.width * modelData.f / 100; height: 6; color: modelData.f > 85 ? "#aa3232" : "#327860"
                            Behavior on width { enabled: s.motion; NumberAnimation { duration: 600 } } } } } }
            Text { text: "on the ward " + P.uptime(s.d.uptime); color: "#60746a"; font.family: s.face; font.pixelSize: 12 }
        }
    }
    Timer { interval: 120; running: s.motion; repeat: true; onTriggered: s.t += 0.12 }
}
