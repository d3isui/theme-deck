import QtQuick
import QtQuick.Layouts
import "../code/parse.js" as P

// A little one who mirrors your machine: asleep when the processor is quiet, content when it's ticking along,
// fussy when it's busy. Awake time is uptime; the bottle is free memory; the nappy is your disk.
Item {
    id: n
    property var d: ({})
    property bool motion: true   // false when Plasma animations are off
    property var info: ({})
    property color text: "#584c54"
    property color muted: "#a09496"
    property color accent: "#e896a4"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Nunito"
    readonly property bool night: text.r > 0.5
    readonly property color skin: night ? "#e8c6b0" : "#f8dccb"
    readonly property color blush: "#f6b0ba"
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property real cpu: v(d.cpu)
    readonly property int mood: cpu < 15 ? 0 : cpu < 60 ? 1 : cpu < 85 ? 2 : 3
    readonly property var moods: ["Sleeping soundly", "Content", "A bit fussy", "Needs a cuddle"]
    readonly property real freeGB: { var f = Number(d.memTotal) - Number(d.memUsed); return isFinite(f) ? f / 1073741824 : 0 }
    readonly property real milk: { var t = Number(d.memTotal); return t > 0 ? 1 - v(d.mem) / 100 : 0 }
    implicitWidth: 380
    implicitHeight: col.implicitHeight

    property real breath: 1
    SequentialAnimation on breath {   // slow when asleep, quicker when fussy
        loops: Animation.Infinite; running: n.motion
        NumberAnimation { to: 1.04; duration: n.mood === 0 ? 2400 : 1200; easing.type: Easing.InOutSine }
        NumberAnimation { to: 1.0; duration: n.mood === 0 ? 2400 : 1200; easing.type: Easing.InOutSine }
    }

    ColumnLayout {
        id: col
        width: parent.width
        spacing: 6
        RowLayout {
            spacing: 18
            Canvas {
                id: faceCv
                width: 110; height: 110
                scale: n.breath
                property int m: n.mood
                onMChanged: requestPaint()
                onPaint: {
                    var g = getContext("2d"); g.reset()
                    var cx = 55, cy = 58
                    // bonnet
                    g.fillStyle = n.night ? "#5c4f68" : "#cfe4f6"; g.beginPath(); g.arc(cx, cy, 50, Math.PI, 0); g.fill()
                    // face
                    g.fillStyle = n.skin; g.beginPath(); g.arc(cx, cy + 4, 40, 0, 2 * Math.PI); g.fill()
                    g.fillStyle = n.blush; g.globalAlpha = 0.6
                    g.beginPath(); g.arc(cx - 22, cy + 14, 7, 0, 2 * Math.PI); g.fill(); g.beginPath(); g.arc(cx + 22, cy + 14, 7, 0, 2 * Math.PI); g.fill()
                    g.globalAlpha = 1; g.strokeStyle = "#6a5560"; g.lineWidth = 2.4; g.lineCap = "round"
                    if (m === 0) {   // closed, sleepy eyes
                        g.beginPath(); g.arc(cx - 14, cy, 6, 0.15 * Math.PI, 0.85 * Math.PI); g.stroke()
                        g.beginPath(); g.arc(cx + 14, cy, 6, 0.15 * Math.PI, 0.85 * Math.PI); g.stroke()
                    } else {
                        g.fillStyle = "#4a3a42"
                        g.beginPath(); g.arc(cx - 14, cy + 1, 3.6, 0, 2 * Math.PI); g.fill(); g.beginPath(); g.arc(cx + 14, cy + 1, 3.6, 0, 2 * Math.PI); g.fill()
                        if (m >= 2) {   // worried brows
                            g.beginPath(); g.moveTo(cx - 20, cy - 10); g.lineTo(cx - 9, cy - 7); g.stroke()
                            g.beginPath(); g.moveTo(cx + 20, cy - 10); g.lineTo(cx + 9, cy - 7); g.stroke()
                        }
                    }
                    g.beginPath()
                    if (m === 0) { g.arc(cx, cy + 16, 3, 0, 2 * Math.PI); g.stroke() }          // a little "o"
                    else if (m === 1) { g.arc(cx, cy + 12, 8, 0.2 * Math.PI, 0.8 * Math.PI); g.stroke() }
                    else if (m === 2) { g.moveTo(cx - 7, cy + 19); g.lineTo(cx + 7, cy + 19); g.stroke() }
                    else { g.arc(cx, cy + 24, 8, 1.2 * Math.PI, 1.8 * Math.PI); g.stroke() }
                }
            }
            ColumnLayout {
                spacing: 2
                Text { text: n.moods[n.mood]; color: n.text; font.family: n.face; font.weight: Font.Bold; font.pixelSize: 22 }
                Text { text: n.mood === 0 ? "Shh… everything's calm." : "Processor at " + Math.round(n.cpu) + "%"; color: n.muted; font.family: n.face; font.pixelSize: 15 }
                Text { Layout.topMargin: 8; text: "Awake for " + P.uptime(n.d.uptime); color: n.text; font.family: n.face; font.weight: Font.DemiBold; font.pixelSize: 15 }
            }
        }
        RowLayout {
            Layout.topMargin: 14
            spacing: 14
            // the bottle: milk level is free memory
            Item {
                width: 30; height: 58
                Rectangle { x: 9; y: 0; width: 12; height: 9; radius: 5; color: n.blush }
                Rectangle { x: 5; y: 8; width: 20; height: 5; radius: 2; color: n.night ? "#8a7c94" : "#d8cfe0" }
                Rectangle {
                    id: glass
                    x: 3; y: 12; width: 24; height: 46; radius: 7
                    color: "transparent"; border.color: n.night ? "#8a7c94" : "#d8cfe0"; border.width: 2
                    Rectangle { anchors.bottom: parent.bottom; anchors.bottomMargin: 2; x: 2; width: parent.width - 4; height: (parent.height - 4) * n.milk; radius: 5; color: n.night ? "#f4e8d8" : "#fffaf0"
                        border.color: n.night ? "#f4e8d8" : "#efe4d2" }
                }
            }
            ColumnLayout {
                spacing: 1
                Text { text: "Bottle"; color: n.muted; font.family: n.face; font.pixelSize: 13 }
                Text { text: n.freeGB.toFixed(1) + " GB of milk left"; color: n.text; font.family: n.face; font.weight: Font.DemiBold; font.pixelSize: 16 }
                Text { Layout.topMargin: 6; text: "Nappy"; color: n.muted; font.family: n.face; font.pixelSize: 13 }
                Text { text: n.v(n.d.disk) < 90 ? "Dry (" + Math.round(n.v(n.d.disk)) + "% of the disk used)" : "Needs a change: disk " + Math.round(n.v(n.d.disk)) + "% full"
                       color: n.v(n.d.disk) < 90 ? n.text : "#e07474"; font.family: n.face; font.weight: Font.DemiBold; font.pixelSize: 16 }
                Text { visible: P.hasGpu(n.d); Layout.topMargin: 6; text: "Playtime"; color: n.muted; font.family: n.face; font.pixelSize: 13 }
                Text { visible: P.hasGpu(n.d); text: "Graphics card at " + Math.round(n.v(n.d.gpu)) + "% · " + P.vram(n.d) + " of video memory"
                       color: n.text; font.family: n.face; font.weight: Font.DemiBold; font.pixelSize: 16 }
            }
        }
    }
}
