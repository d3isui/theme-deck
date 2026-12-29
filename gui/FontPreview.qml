// Theme Deck — the font preview. Loads the theme's own font files straight from its folder in the library (nothing is
// installed), then draws a window title live over the variant's real title bar (pre-rendered from its decoration, with
// the buttons in place), at the size and weight the theme sets, plus the clock font and a character sample.
import QtQuick
import QtQuick.Controls
import QtQuick.Layouts

ColumnLayout {
    id: fp
    property var theme: null          // one entry of `themes json`
    property var variant: null        // one of theme.variants
    property var catalog: []          // `themes font catalog`.fonts: where to find the font files you picked
    property string sample: "Konsole — ~/music"
    property date now: new Date()
    spacing: 10

    SystemPalette { id: pal; colorGroup: SystemPalette.Active }
    Timer { interval: 20000; running: fp.visible; repeat: true; onTriggered: fp.now = new Date() }

    // ---------------------------------------------------------------- the theme's font files
    readonly property var files: theme && theme.fonts ? theme.fonts : []
    property int tick: 0
    readonly property bool ready: {
        tick; var n = loaders.count
        for (var i = 0; i < n; i++) { var o = loaders.objectAt(i); if (!o || o.status === FontLoader.Loading) return false }
        return n === files.length
    }
    Instantiator {
        id: loaders
        model: fp.files
        onObjectAdded: fp.tick++
        onObjectRemoved: fp.tick++
        delegate: FontLoader {
            required property string modelData
            source: "file://" + modelData
            onStatusChanged: fp.tick++
        }
    }

    // WM_FONT is a QFont string: family,pointSize,pixelSize,styleHint,weight,style,...
    readonly property var wm: {
        var s = theme && theme.wmFont ? String(theme.wmFont) : ""
        if (!s) return null
        var f = s.split(","), w = parseInt(f[4]) || 400
        if (w <= 99) w = w >= 81 ? 900 : w >= 69 ? 700 : w >= 60 ? 600 : w >= 55 ? 500 : w >= 37 ? 400 : 300   // Qt 5 weights
        return { family: f[0], pt: parseFloat(f[1]) || 10, weight: w, italic: f[5] === "1" }
    }
    // your own choices for this theme (themes font …), drawn from their files the same way
    readonly property var pr: theme && theme.fontPrefs ? theme.fontPrefs : ({})
    function fileOf(family) {
        if (!family) return ""
        for (var i = 0; i < catalog.length; i++) if (catalog[i].f === family) return catalog[i].p.length ? catalog[i].p[0] : ""
        return ""
    }
    FontLoader { id: titlePick; source: fp.fileOf(fp.pr.titleFamily) ? "file://" + fp.fileOf(fp.pr.titleFamily) : "" }
    FontLoader { id: clockPick; source: fp.fileOf(fp.pr.clockFamily) ? "file://" + fp.fileOf(fp.pr.clockFamily) : "" }
    function picked(loader, family) {   // a family you picked -> the name to draw it with ("" while its file loads)
        if (!fp.fileOf(family)) return family
        return loader.status === FontLoader.Ready ? loader.name : ""
    }
    // the title as it will be: the theme's (or yours, when it keeps yours) with your choices on top
    readonly property var tw: {
        var b = wm || { family: Qt.application.font.family, pt: Qt.application.font.pointSize, weight: Font.Bold, italic: false }
        var o = { family: b.family, pt: b.pt, weight: b.weight, italic: b.italic, mine: false, fromTheme: !!wm }
        if (pr.titleFamily) { o.family = pr.titleFamily; o.mine = true; o.italic = false }
        if (pr.titleSize) { o.pt = parseFloat(pr.titleSize); o.mine = true }
        if (pr.titleBold === "1") { o.weight = 700; o.mine = true } else if (pr.titleBold === "0") { o.weight = 400; o.mine = true }
        return o
    }
    function titleFam() { return pr.titleFamily ? picked(titlePick, pr.titleFamily) : (wm ? fam(wm.family) : Qt.application.font.family) }
    readonly property string clockFamily: pr.clockFamily ? pr.clockFamily : (theme ? String(theme.clockFont || "") : "")
    readonly property int clockWeight: pr.clockBold === "1" ? 700 : pr.clockBold === "0" ? 400 : (theme ? (parseInt(theme.clockWeight) || 400) : 400)
    function clockFam() { return pr.clockFamily ? picked(clockPick, pr.clockFamily) : fam(clockFamily) }
    // an empty family while the files load forces the text to re-shape once they are in
    function fam(f) { return ready ? f : "" }
    function weightName(w) { return w >= 900 ? "Black" : w >= 800 ? "ExtraBold" : w >= 700 ? "Bold" : w >= 600 ? "SemiBold" : w >= 500 ? "Medium" : w <= 300 ? "Light" : "Regular" }
    readonly property var meta: variant && variant.cardMeta ? variant.cardMeta : null

    // ---------------------------------------------------------------- the window, live
    Item {
        id: holder
        visible: fp.meta !== null
        Layout.fillWidth: true
        readonly property real s: fp.meta ? Math.min(1, width / fp.meta.w) : 1
        Layout.preferredHeight: fp.meta ? fp.meta.h * s : 0
        Item {
            width: fp.meta ? fp.meta.w : 0; height: fp.meta ? fp.meta.h : 0
            scale: holder.s; transformOrigin: Item.TopLeft
            Image {
                anchors.fill: parent
                source: fp.variant && fp.variant.card ? "file://" + fp.variant.card : ""
                smooth: false
            }
            Rectangle {   // the soft glow some themes put behind the title
                visible: !!(fp.meta && fp.meta.halo) && title.text !== ""
                color: fp.meta && fp.meta.halo ? fp.meta.halo : "transparent"
                radius: 12; opacity: 0.8
                x: title.x + (title.horizontalAlignment === Text.AlignHCenter ? (title.width - title.contentWidth) / 2 : 0) - 12
                y: title.y + (title.height - title.contentHeight) / 2 - 3
                width: Math.min(title.contentWidth, title.width) + 24; height: title.contentHeight + 6
            }
            Text {
                id: title
                x: fp.meta ? fp.meta.left : 0
                width: fp.meta ? Math.max(0, fp.meta.right - fp.meta.left) : 0
                y: fp.meta ? fp.meta.bandY : 0; height: fp.meta ? fp.meta.bandH : 0
                horizontalAlignment: fp.meta && fp.meta.align === "left" ? Text.AlignLeft : Text.AlignHCenter
                verticalAlignment: Text.AlignVCenter
                elide: Text.ElideRight
                text: fp.sample
                color: fp.meta ? fp.meta.colour : "white"
                font.family: fp.titleFam()
                font.pointSize: fp.tw.pt
                font.weight: fp.tw.weight
                font.italic: fp.tw.italic
            }
        }
    }
    TextField {
        Layout.fillWidth: true
        placeholderText: "Type a window title to try it"
        text: fp.sample
        onTextEdited: fp.sample = text
    }
    Label {
        Layout.fillWidth: true; wrapMode: Text.WordWrap; opacity: 0.7; font.pixelSize: 11
        text: fp.tw.mine || fp.wm
              ? "Window titles: " + fp.tw.family + " " + fp.weightName(fp.tw.weight) + (fp.tw.italic ? " Italic" : "") + ", " + fp.tw.pt + " pt"
                + (fp.tw.mine ? " (your choice)" : (fp.files.length ? "" : " (from your system)"))
              : "Window titles: this theme keeps your own title font, shown here as your system font."
    }

    // ---------------------------------------------------------------- the clock font and a sample
    Rectangle {
        id: specBox
        visible: fp.clockFamily !== ""
        Layout.fillWidth: true
        Layout.preferredHeight: spec.implicitHeight + 24
        radius: 6
        color: fp.variant && fp.variant.solid ? fp.variant.solid : pal.base
        readonly property color ink: (0.299 * color.r + 0.587 * color.g + 0.114 * color.b) > 0.55 ? "#141414" : "#f4f4f4"
        ColumnLayout {
            id: spec
            anchors.left: parent.left; anchors.right: parent.right; anchors.top: parent.top; anchors.margins: 12
            spacing: 2
            RowLayout {
                spacing: 14
                Text {
                    text: Qt.formatTime(fp.now, "h:mm")
                    color: specBox.ink
                    font.family: fp.clockFam(); font.weight: fp.clockWeight; font.pixelSize: 44
                }
                Text {
                    Layout.alignment: Qt.AlignVCenter
                    text: Qt.formatDate(fp.now, "dddd d MMMM")
                    color: specBox.ink
                    font.family: fp.clockFam(); font.weight: fp.clockWeight; font.pixelSize: 18
                }
            }
            Text {
                Layout.fillWidth: true; wrapMode: Text.WordWrap
                text: "AaBbCcDdEeFfGgHhIiJjKkLlMm NnOoPpQqRrSsTtUuVvWwXxYyZz 0123456789 !?&%@"
                color: specBox.ink; opacity: 0.85
                font.family: fp.clockFam(); font.weight: fp.clockWeight; font.pixelSize: 17
            }
            Text {
                Layout.fillWidth: true; wrapMode: Text.WordWrap
                text: fp.sample
                color: specBox.ink
                font.family: fp.clockFam(); font.weight: fp.clockWeight; font.pixelSize: 26
            }
        }
    }
    Label {
        visible: fp.clockFamily !== ""
        Layout.fillWidth: true; wrapMode: Text.WordWrap; opacity: 0.7; font.pixelSize: 11
        text: "Clock: " + fp.clockFamily + " " + fp.weightName(fp.clockWeight) + (fp.pr.clockFamily || fp.pr.clockBold ? " (your choice)" : "")
              + ". Drawn from the font's own file, so nothing changes until you apply it."
    }
}
