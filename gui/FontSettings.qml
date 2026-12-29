// Theme Deck — choose a theme's fonts. Three rows (window titles, the panel clock, the desktop widget), each with the
// font in use drawn in itself, its size, bold where it applies, a Change… button and a reset. Change… opens the chooser:
// every font the deck has (its library, every other theme's fonts, the ones you added, and anything installed), each
// shown as a live sample, with search, filters and "Add your own…". Everything runs through `themes font …`, so the
// terminal deck and the picker always agree; changes to the theme that's on show up straight away.
import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import QtQuick.Dialogs

ColumnLayout {
    id: fs
    property var theme: null              // one entry of `themes json` (with fontPrefs and fontDefaults)
    property var catalog: []              // `themes font catalog`.fonts
    property bool isCurrent: false        // the theme that's on: changes apply live
    property bool busy: false
    property string sample: "Konsole — ~/music"
    signal command(string args, string what)    // "clock 'Gloock' 16 --bold", shown as `what` while it runs
    signal addFonts(var paths)
    spacing: 8

    SystemPalette { id: pal; colorGroup: SystemPalette.Active }
    readonly property var pr: theme && theme.fontPrefs ? theme.fontPrefs : ({})
    readonly property var df: theme && theme.fontDefaults ? theme.fontDefaults : ({})

    function entry(family) {
        for (var i = 0; i < catalog.length; i++) if (catalog[i].f === family) return catalog[i]
        return null
    }
    function sourceLabel(e) {
        if (!e) return ""
        return e.s === "theme" ? "from " + e.t : e.s === "library" ? "Deck library" : e.s === "yours" ? "Yours" : "Installed"
    }
    function slotFamily(slot) {
        if (slot === "title") return pr.titleFamily || df.titleFamily || ""
        if (slot === "clock") return pr.clockFamily || df.clockFamily || ""
        return pr.widgetFamily || df.widgetFamily || ""
    }
    function overridden(slot) {
        if (slot === "title") return !!(pr.titleFamily || pr.titleSize || pr.titleBold)
        if (slot === "clock") return !!(pr.clockFamily || pr.clockSize || pr.clockBold)
        return !!(pr.widgetFamily || pr.widgetScale)
    }
    function boldOf(slot) {
        if (slot === "title") return pr.titleBold !== "" && pr.titleBold !== undefined ? pr.titleBold === "1" : parseInt(df.titleWeight) >= 600
        return pr.clockBold !== "" && pr.clockBold !== undefined ? pr.clockBold === "1" : parseInt(df.clockWeight) >= 600
    }
    function q(s) { return "'" + String(s).replace(/'/g, "'\\''") + "'" }
    function send(slot, rest, what) { if (theme) fs.command(slot + " " + rest + " --theme " + q(theme.key), what) }

    Label {
        Layout.fillWidth: true; wrapMode: Text.WordWrap; opacity: 0.7; font.pixelSize: 11
        text: fs.isCurrent ? "Changes show up right away (window titles may need a fresh login for a font you've only just added)."
                           : "Saved for " + (fs.theme ? fs.theme.name : "this theme") + " and used whenever you apply it."
    }

    Repeater {
        model: [
            { slot: "title", name: "Window titles", unit: "pt", min: 6, max: 36, bold: true },
            { slot: "clock", name: "Panel clock", unit: "pt", min: 6, max: 48, bold: true },
            { slot: "widget", name: "Desktop widget", unit: "%", min: 60, max: 200, bold: false }
        ]
        delegate: Rectangle {
            id: row
            required property var modelData
            readonly property string slot: modelData.slot
            readonly property string fam: fs.slotFamily(slot)
            readonly property var ent: fs.entry(fam)
            Layout.fillWidth: true
            implicitHeight: rowCol.implicitHeight + 16
            radius: 6
            color: Qt.rgba(pal.windowText.r, pal.windowText.g, pal.windowText.b, 0.05)
            border.width: fs.overridden(slot) ? 1 : 0
            border.color: pal.highlight
            FontLoader { id: rowFont; source: row.ent && row.ent.p.length ? "file://" + row.ent.p[0] : "" }
            ColumnLayout {
                id: rowCol
                anchors.left: parent.left; anchors.right: parent.right; anchors.top: parent.top; anchors.margins: 8
                spacing: 4
                RowLayout {
                    spacing: 6
                    Label { text: row.modelData.name; font.bold: true }
                    Label { visible: fs.overridden(row.slot); text: "· yours"; color: pal.highlight }
                    Item { Layout.fillWidth: true }
                    ToolButton {
                        visible: fs.overridden(row.slot); enabled: !fs.busy
                        text: "↺"; font.pixelSize: 15
                        onClicked: fs.command("reset " + row.slot + " --theme " + fs.q(fs.theme.key), "Putting the theme's own " + row.modelData.name.toLowerCase() + " font back…")
                        ToolTip.visible: hovered; ToolTip.text: "Back to the theme's own"; ToolTip.delay: 400
                    }
                    Button {
                        text: "Change…"; enabled: !fs.busy && !!fs.theme
                        onClicked: { chooser.slot = row.slot; chooser.slotName = row.modelData.name; chooser.current = row.fam; chooser.open() }
                    }
                }
                Label {   // the font in use, drawn in itself
                    Layout.fillWidth: true; elide: Text.ElideRight
                    text: row.fam ? row.fam : (row.slot === "widget" ? "The widget's own fonts" : "Your own font")
                    font.family: row.ent && row.ent.p.length ? (rowFont.status === FontLoader.Ready ? rowFont.name : "") : (row.fam || Qt.application.font.family)
                    font.pixelSize: 22
                    font.bold: row.modelData.bold && fs.boldOf(row.slot)
                }
                RowLayout {
                    spacing: 8
                    Label { text: row.ent ? fs.sourceLabel(row.ent) : ""; opacity: 0.6; font.pixelSize: 11; Layout.fillWidth: true; elide: Text.ElideRight }
                    Label { text: "Size"; opacity: 0.8 }
                    SpinBox {
                        id: sizeBox
                        from: row.modelData.min; to: row.modelData.max; stepSize: row.slot === "widget" ? 10 : 1
                        editable: true; enabled: !fs.busy
                        readonly property int shown: row.slot === "title" ? parseInt(fs.pr.titleSize || fs.df.titleSize) || 10
                                                   : row.slot === "clock" ? parseInt(fs.pr.clockSize || fs.df.clockSize) || 11
                                                   : parseInt(fs.pr.widgetScale) || 100
                        value: shown
                        onShownChanged: value = shown
                        textFromValue: function (v) { return v + (row.slot === "widget" ? " %" : " pt") }
                        valueFromText: function (t) { return parseInt(t) || shown }
                        onValueModified: sizeTimer.restart()
                        Timer {   // wait for the clicks to settle before applying
                            id: sizeTimer; interval: 700
                            onTriggered: if (sizeBox.value !== sizeBox.shown)
                                fs.send(row.slot, String(sizeBox.value) + (row.slot === "widget" ? "%" : ""), row.modelData.name + ": " + sizeBox.textFromValue(sizeBox.value) + "…")
                        }
                    }
                    CheckBox {
                        visible: row.modelData.bold; text: "Bold"; enabled: !fs.busy
                        checked: fs.boldOf(row.slot)
                        onToggled: fs.send(row.slot, checked ? "--bold" : "--regular", row.modelData.name + (checked ? ": bold…" : ": regular…"))
                    }
                }
            }
        }
    }
    RowLayout {
        Layout.fillWidth: true
        Button { text: "Add your own fonts…"; enabled: !fs.busy; onClicked: addDialog.open() }
        Item { Layout.fillWidth: true }
        Button {
            visible: fs.overridden("title") || fs.overridden("clock") || fs.overridden("widget")
            text: "Reset all"; enabled: !fs.busy
            onClicked: fs.command("reset --theme " + fs.q(fs.theme.key), "Putting the theme's own fonts back…")
        }
    }

    FileDialog {
        id: addDialog
        title: "Add your own fonts"
        fileMode: FileDialog.OpenFiles
        nameFilters: ["Fonts and font archives (*.ttf *.otf *.ttc *.TTF *.OTF *.zip)", "All files (*)"]
        onAccepted: {
            var out = []
            for (var i = 0; i < selectedFiles.length; i++) out.push(decodeURIComponent(String(selectedFiles[i]).replace(/^file:\/\//, "")))
            if (out.length) fs.addFonts(out)
        }
    }

    // ---------------------------------------------------------------- the chooser
    Popup {
        id: chooser
        objectName: "fontChooser"
        property string slot: "clock"
        property string slotName: ""
        property string current: ""
        property string picked: ""
        property string source: "all"      // all | theme | library | yours | installed
        property string style: "all"       // all | Sans | Serif | Display | Handwriting | Monospace
        property string query: ""
        parent: Overlay.overlay
        modal: true; focus: true
        width: Math.min(parent ? parent.width - 80 : 900, 980)
        height: parent ? parent.height - 80 : 700
        x: parent ? (parent.width - width) / 2 : 0; y: parent ? (parent.height - height) / 2 : 0
        onOpened: { picked = current; query = ""; searchField.text = ""; searchField.forceActiveFocus() }
        readonly property string sampleText: slot === "title" ? fs.sample
                                           : slot === "clock" ? Qt.formatTime(new Date(), "h:mm") + "   " + Qt.formatDate(new Date(), "dddd d MMMM")
                                           : "CPU 37%   ·   6.1G / 16.0G   ·   up 3d 04h"
        readonly property var shown: {
            var out = [], q = query.toLowerCase()
            for (var i = 0; i < fs.catalog.length; i++) {
                var e = fs.catalog[i]
                if (source !== "all" && e.s !== source) continue
                if (style !== "all" && e.c !== style) continue
                if (q && e.f.toLowerCase().indexOf(q) < 0 && String(e.t).toLowerCase().indexOf(q) < 0) continue
                out.push(e)
            }
            return out
        }
        function count(src) { var n = 0; for (var i = 0; i < fs.catalog.length; i++) if (src === "all" || fs.catalog[i].s === src) n++; return n }
        function use() {
            if (!picked) return
            var what = slotName + ": " + picked + "…"
            fs.send(slot, fs.q(picked), what)
            close()
        }

        contentItem: ColumnLayout {
            spacing: 10
            RowLayout {
                Label { text: "Choose a font for the " + chooser.slotName.toLowerCase(); font.pixelSize: 20; font.bold: true; Layout.fillWidth: true; elide: Text.ElideRight }
                Label { text: fs.theme ? fs.theme.name : ""; opacity: 0.6 }
            }
            RowLayout {
                spacing: 8
                TextField {
                    id: searchField
                    Layout.fillWidth: true
                    placeholderText: "Search " + fs.catalog.length + " fonts (a name, or a theme)"
                    onTextChanged: chooser.query = text
                    Keys.onReturnPressed: if (chooser.shown.length === 1) { chooser.picked = chooser.shown[0].f; chooser.use() }
                }
                ComboBox {
                    id: styleBox
                    textRole: "t"; valueRole: "v"
                    model: [ { v: "all", t: "Every style" }, { v: "Sans", t: "Sans serif" }, { v: "Serif", t: "Serif" }, { v: "Display", t: "Display" },
                             { v: "Handwriting", t: "Handwriting" }, { v: "Monospace", t: "Monospace" } ]
                    onActivated: chooser.style = currentValue
                }
            }
            RowLayout {   // where the fonts come from
                spacing: 6
                Repeater {
                    model: [ { v: "all", t: "All" }, { v: "theme", t: "From the themes" }, { v: "library", t: "Deck library" },
                             { v: "yours", t: "Yours" }, { v: "installed", t: "Installed" } ]
                    delegate: Button {
                        required property var modelData
                        text: modelData.t + "  " + chooser.count(modelData.v)
                        checkable: true; checked: chooser.source === modelData.v
                        flat: !checked
                        onClicked: chooser.source = modelData.v
                    }
                }
                Item { Layout.fillWidth: true }
            }
            ListView {
                id: fontList
                Layout.fillWidth: true; Layout.fillHeight: true
                clip: true; spacing: 2
                model: chooser.shown
                cacheBuffer: 400
                ScrollBar.vertical: ScrollBar { policy: ScrollBar.AlwaysOn }
                delegate: Rectangle {
                    id: fr
                    required property var modelData
                    readonly property bool on: chooser.picked === modelData.f
                    width: fontList.width - 14; height: 74; radius: 6
                    color: on ? Qt.rgba(pal.highlight.r, pal.highlight.g, pal.highlight.b, 0.22)
                              : (frHover.hovered ? Qt.rgba(pal.windowText.r, pal.windowText.g, pal.windowText.b, 0.06) : "transparent")
                    border.width: on ? 1 : 0; border.color: pal.highlight
                    FontLoader { id: fl; source: fr.modelData.p.length ? "file://" + fr.modelData.p[0] : "" }
                    HoverHandler { id: frHover }
                    ColumnLayout {
                        anchors.fill: parent; anchors.margins: 8; spacing: 2
                        RowLayout {
                            Label { text: fr.modelData.f; font.bold: true }
                            Label { text: fr.modelData.f === chooser.current ? "· in use" : ""; color: pal.highlight }
                            Item { Layout.fillWidth: true }
                            Label { text: fr.modelData.c + "  ·  " + fs.sourceLabel(fr.modelData); opacity: 0.6; font.pixelSize: 11; elide: Text.ElideRight; Layout.maximumWidth: 360 }
                        }
                        Text {
                            Layout.fillWidth: true; elide: Text.ElideRight
                            text: chooser.sampleText
                            color: pal.windowText
                            font.family: fr.modelData.p.length ? (fl.status === FontLoader.Ready ? fl.name : "") : fr.modelData.f
                            font.pixelSize: 28
                        }
                    }
                    MouseArea {
                        anchors.fill: parent
                        onClicked: chooser.picked = fr.modelData.f
                        onDoubleClicked: { chooser.picked = fr.modelData.f; chooser.use() }
                    }
                }
                Label {
                    anchors.centerIn: parent; visible: fontList.count === 0
                    text: chooser.source === "yours" ? "No fonts of your own yet. Add some with “Add your own…” below." : "Nothing matches."
                    opacity: 0.6
                }
            }
            RowLayout {
                Button { text: "Add your own…"; onClicked: addDialog.open() }
                Label { text: chooser.shown.length + " shown"; opacity: 0.6 }
                Item { Layout.fillWidth: true }
                Button { text: "Cancel"; onClicked: chooser.close() }
                Button {
                    text: chooser.picked ? "Use " + chooser.picked : "Pick a font"
                    enabled: !!chooser.picked && chooser.picked !== chooser.current
                    highlighted: true
                    onClicked: chooser.use()
                }
            }
        }
    }
}
