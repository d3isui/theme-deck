import QtQuick
import QtQuick.Layouts
import "../code/hud.js" as HUD
import org.kde.plasma.plasmoid
import org.kde.plasma.core as PlasmaCore
import org.kde.plasma.plasma5support as Plasma5Support
import org.kde.kirigami as Kirigami
import "../code/parse.js" as P

PlasmoidItem {
    id: root
    // the system probe, for the graphics readout
    readonly property string hudProbe: Qt.resolvedUrl("../code/hud.sh").toString().replace(/^file:\/\//, "")
    readonly property string hudCmd: "sh '" + hudProbe + "' fast"
    property var hudLast: null
    property double hudT: 0
    property var d: ({})
    // Readings glide to each new sample instead of jumping (about 0.6 s at ~25 fps, then nothing until the next one).
    // Plasma's animation speed set to Instant turns this and every idle animation off.
    readonly property bool motionOn: Kirigami.Units.longDuration > 0
    property var dFrom: ({})
    property var dTo: ({})
    property int seq: 0
    property double glideT0: 0
    function blend(a, b, t) {
        var o = {}
        for (var k in b) {
            var x = a[k], y = b[k]
            if (k === "seq" || k === "raw") o[k] = y
            else if (typeof y === "number" && typeof x === "number" && isFinite(x) && isFinite(y)) o[k] = x + (y - x) * t
            else if (Array.isArray(y) && Array.isArray(x) && x.length === y.length) {
                var arr = []
                for (var i = 0; i < y.length; i++) arr.push(typeof y[i] === "number" && isFinite(x[i]) && isFinite(y[i]) ? x[i] + (y[i] - x[i]) * t : y[i])
                o[k] = arr
            } else o[k] = y
        }
        return o
    }
    function ease(n) {
        root.seq++; n.raw = Object.assign({}, n); n.seq = root.seq   // raw: the sample itself, for widgets that keep a history
        if (!root.motionOn || !isFinite(Number(root.d.cpu))) { glide.stop(); root.dTo = n; root.d = n; return }
        root.dFrom = root.d; root.dTo = n; root.glideT0 = Date.now(); glide.restart()
    }
    Timer {
        id: glide
        interval: 40; repeat: true
        onTriggered: {
            var t = Math.min(1, (Date.now() - root.glideT0) / 600), e = 1 - Math.pow(1 - t, 3)
            root.d = t >= 1 ? root.dTo : root.blend(root.dFrom, root.dTo, e)
            if (t >= 1) stop()
        }
    }

    Plasma5Support.DataSource {
        id: hud
        engine: "executable"
        connectedSources: []
        onNewData: (source, data) => {
            const cur = HUD.parse(data["stdout"]), now = Date.now()
            root.ease(HUD.derive(root.hudLast, cur, now - root.hudT))
            root.hudLast = cur; root.hudT = now
            disconnectSource(source)
        }
    }
    Timer { interval: 2000; running: true; repeat: true; triggeredOnStart: true; onTriggered: hud.connectSource(root.hudCmd) }
    readonly property string probe: Qt.resolvedUrl("../code/np.sh").toString().replace(/^file:\/\//, "")
    readonly property string cmdPoll: "sh '" + probe + "'"
    property var np: ({})

    Plasmoid.backgroundHints: PlasmaCore.Types.DefaultBackground | PlasmaCore.Types.ConfigurableBackground
    preferredRepresentation: Plasmoid.formFactor === PlasmaCore.Types.Planar ? fullRepresentation : compactRepresentation
    toolTipMainText: np.title || "Nothing playing"
    toolTipSubText: np.artist || ""

    Plasma5Support.DataSource {
        id: exec
        engine: "executable"
        connectedSources: []
        onNewData: (source, data) => {
            if (source === root.cmdPoll) root.np = P.parse(data["stdout"])
            disconnectSource(source)
        }
    }
    function run(what) {
        exec.connectSource("sh '" + probe + "' " + what)
        refresh.restart()
    }
    Timer { id: refresh; interval: 350; onTriggered: exec.connectSource(root.cmdPoll) }
    Timer { interval: 1500; running: true; repeat: true; triggeredOnStart: true; onTriggered: exec.connectSource(root.cmdPoll) }

    compactRepresentation: MouseArea {
        Layout.minimumWidth: lbl.implicitWidth + 10
        onClicked: root.expanded = !root.expanded
        Text {
            id: lbl
            anchors.centerIn: parent
            text: (root.np.status === "Playing" ? "▶ " : "") + (root.np.title || "—")
            color: Kirigami.Theme.textColor
            elide: Text.ElideRight
        }
    }

    // The deck's widget font (themes font widget …, or the picker): one family for every label in the widget, and a
    // size for the whole widget. Read from a small file every few seconds, so a change shows up without re-applying.
    // Labels keep their own font until you pick one, and get it back exactly when you reset.
    readonly property string fontCmd: "cat \"${XDG_DATA_HOME:-$HOME/.local/share}/theme-deck/widget-font\" 2>/dev/null; echo"
    property string fontFace: ""
    property real fontScale: 1
    property var fontOrig: new Map()
    function fontWalk(it) {
        if (!it) return
        if (it.font !== undefined && it.text !== undefined && it.font && typeof it.font.family === "string") {
            if (!root.fontOrig.has(it)) root.fontOrig.set(it, it.font.family)
            var want = root.fontFace || root.fontOrig.get(it)
            if (it.font.family !== want) it.font.family = want
        }
        var ch = it.children
        for (var i = 0; ch && i < ch.length; i++) root.fontWalk(ch[i])
    }
    function fontRead(out) {
        var face = "", sc = 1, lines = String(out || "").split("\n")
        for (var i = 0; i < lines.length; i++) {
            var m = lines[i].match(/^(face|scale)=(.*)$/)
            if (!m) continue
            if (m[1] === "face") face = m[2].trim()
            else { var n = parseFloat(m[2]); if (isFinite(n)) sc = Math.max(0.6, Math.min(2, n)) }
        }
        root.fontScale = sc
        var changed = face !== root.fontFace
        root.fontFace = face
        if (face !== "" || changed) root.fontWalk(root.fullRepresentationItem)
    }
    Plasma5Support.DataSource {
        id: fontSrc
        engine: "executable"
        connectedSources: []
        onNewData: (source, data) => { root.fontRead(data["stdout"]); disconnectSource(source) }
    }
    Timer { interval: 3000; running: true; repeat: true; triggeredOnStart: true; onTriggered: fontSrc.connectSource(root.fontCmd) }

    fullRepresentation: Item {
        Layout.minimumWidth: (300) * root.fontScale
        Layout.preferredWidth: (380) * root.fontScale
        Layout.preferredHeight: (player.implicitHeight) * root.fontScale
        Layout.minimumHeight: (player.implicitHeight) * root.fontScale
        Player {
            scale: root.fontScale; transformOrigin: Item.TopLeft
            d: root.d
            motion: root.motionOn
            id: player
            width: parent.width / root.fontScale
            np: root.np
            text: Kirigami.Theme.textColor
            muted: Kirigami.Theme.disabledTextColor
            accent: Kirigami.Theme.highlightColor
            sun: Kirigami.Theme.neutralTextColor
            onCommand: (what) => root.run(what)
        }
    }
}
