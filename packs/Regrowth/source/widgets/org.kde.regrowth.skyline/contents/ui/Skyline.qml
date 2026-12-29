import QtQuick
import "../code/parse.js" as P

// A ruined skyline at dusk. Four broken towers stand against a hazy sky; ivy climbs each one as high as its reading —
// processor, memory, graphics load and video memory used / total (disk and swap without a graphics card). The clock in
// tall, condensed Antonio above; fireflies blink in the dusk while idle.
Item {
    id: s
    property var d: ({})
    property bool motion: true
    property var info: ({})
    property color text: "#282c24"
    property color muted: "#6e7064"
    property color accent: "#5a7c3a"
    property color link; property color neutral; property color negative; property color positive
    property string face: "Antonio"
    property date now: new Date()
    implicitWidth: 460
    implicitHeight: 420
    Timer { interval: 5000; running: true; repeat: true; triggeredOnStart: true; onTriggered: s.now = new Date() }
    function v(x) { x = Number(x); return isFinite(x) ? Math.max(0, Math.min(100, x)) : 0 }
    readonly property bool gpu: P.hasGpu(d)
    readonly property var towers: [
        { n: "processor", f: v(d.cpu), s: P.pct(d.cpu) + "%", h: 210, w: 84 },
        { n: "memory", f: v(d.mem), s: P.pct(d.mem) + "%", h: 250, w: 96 },
        gpu ? { n: "graphics", f: v(d.gpu), s: P.pct(d.gpu) + "%", h: 186, w: 80 } : { n: "disk", f: v(d.disk), s: P.pct(d.disk) + "%", h: 186, w: 80 },
        gpu ? { n: "video memory", f: v(P.vramPct(d)), s: P.vram(d), h: 228, w: 90 }
            : { n: "swap", f: Number(d.swapTotal) > 0 ? v(100 * d.swapUsed / d.swapTotal) : 0, s: P.bytes(d.swapUsed, 1), h: 228, w: 90 }
    ]
    onTowersChanged: scene.requestPaint()

    Rectangle {
        id: sky
        anchors.fill: parent; radius: 6; clip: true
        gradient: Gradient { GradientStop { position: 0; color: "#e8c9a0" } GradientStop { position: 0.55; color: "#b8b6a0" } GradientStop { position: 1; color: "#6e7a6a" } }
        Text { x: 16; y: 2; text: Qt.formatTime(s.now, "h:mm"); color: "#2a2c26"; font.family: s.face; font.pixelSize: 76; font.weight: Font.Bold }
        Column { anchors.right: parent.right; anchors.rightMargin: 16; y: 16; spacing: 0
            Text { anchors.right: parent.right; text: Qt.formatDate(s.now, "dddd").toUpperCase(); color: "#2a2c26"; font.family: s.face; font.pixelSize: 22; font.weight: Font.Bold }
            Text { anchors.right: parent.right; text: Qt.formatDate(s.now, "MMMM d").toUpperCase(); color: "#4a4c44"; font.family: s.face; font.pixelSize: 17 }
            Text { anchors.right: parent.right; text: "DAY " + Math.floor(Number(s.d.uptime || 0) / 86400 + 1); color: "#6a4a30"; font.family: s.face; font.pixelSize: 15 } }
        Canvas {
            id: scene
            anchors.fill: parent
            onPaint: {
                var g = getContext("2d"); g.reset(); var W = width, H = height, ground = H - 58
                g.fillStyle = "rgba(60,70,60,0.35)"   // far, hazy towers
                var far = [[10, 120, 40], [60, 90, 30], [380, 140, 50], [420, 100, 30], [230, 70, 26]]
                for (var f = 0; f < far.length; f++) g.fillRect(far[f][0], ground - far[f][1], far[f][2], far[f][1])
                var x = 22
                for (var i = 0; i < 4; i++) {
                    var t = s.towers[i], h = t.h, w = t.w, top = ground - h
                    g.fillStyle = ["#7c7e76", "#8a8a80", "#74786e", "#82847a"][i]   // the tower, with a broken top
                    g.beginPath(); g.moveTo(x, ground); g.lineTo(x, top + 16); g.lineTo(x + w * 0.3, top + 4); g.lineTo(x + w * 0.45, top + 18)
                    g.lineTo(x + w * 0.7, top); g.lineTo(x + w, top + 12); g.lineTo(x + w, ground); g.closePath(); g.fill()
                    g.fillStyle = "rgba(30,32,28,0.55)"   // empty windows
                    for (var wy = top + 26; wy < ground - 10; wy += 18) for (var wx = x + 8; wx < x + w - 10; wx += 16) g.fillRect(wx, wy, 8, 10)
                    var ivyTop = ground - (h - 10) * t.f / 100   // ivy, climbing as high as the reading
                    for (var ly = ground - 4; ly > ivyTop; ly -= 5) {
                        var spread = w * (0.35 + 0.6 * (ly - ivyTop) / Math.max(1, ground - ivyTop))
                        for (var lx = x + (w - spread) / 2; lx < x + (w + spread) / 2; lx += 7) {
                            var jit = ((lx * 7 + ly * 13) % 5) - 2
                            g.fillStyle = ((lx + ly) % 3 < 1) ? "#80a050" : ((lx + ly) % 3 < 2 ? "#5a8c3e" : "#3c6a2c")
                            g.beginPath(); g.ellipse(lx + jit, ly + jit, 7, 5); g.fill()
                        }
                    }
                    x += w + 18
                }
                g.fillStyle = "#4a5a3e"; g.fillRect(0, ground, W, H - ground)   // overgrown ground
                g.fillStyle = "#5e7444"; for (var gx = 0; gx < W; gx += 9) { g.beginPath(); g.ellipse(gx, ground - 3, 12, 8); g.fill() }
            }
        }
        Row {
            x: 22; y: parent.height - 50; spacing: 18
            Repeater {
                model: s.towers
                Column {
                    width: modelData.w
                    Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.s; color: "#f2eee0"; font.family: s.face; font.pixelSize: modelData.s.length > 6 ? 15 : 22; font.weight: Font.Bold }
                    Text { anchors.horizontalCenter: parent.horizontalCenter; text: modelData.n.toUpperCase(); color: "#d8d4c0"; font.family: s.face; font.pixelSize: 11 }
                }
            }
        }
        Repeater {   // idle: fireflies
            model: 10
            Rectangle {
                id: fly; width: 4; height: 4; radius: 2; color: "#f4f0a0"
                property real bx: 20 + (index * 97) % 420
                x: bx; y: 120 + (index * 53) % 200; opacity: 0
                SequentialAnimation on opacity {
                    running: s.motion; loops: Animation.Infinite
                    PauseAnimation { duration: (index * 811) % 3000 }
                    NumberAnimation { to: 0.95; duration: 700; easing.type: Easing.InOutSine }
                    NumberAnimation { to: 0; duration: 900; easing.type: Easing.InOutSine }
                    PauseAnimation { duration: 1500 + (index * 377) % 2000 }
                }
                SequentialAnimation on x { running: s.motion; loops: Animation.Infinite
                    NumberAnimation { to: fly.bx + 14; duration: 3000 + index * 200; easing.type: Easing.InOutSine }
                    NumberAnimation { to: fly.bx - 14; duration: 3000 + index * 200; easing.type: Easing.InOutSine } }
            }
        }
    }
}
