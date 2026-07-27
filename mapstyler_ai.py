import os
from datetime import date

from qgis.PyQt.QtCore import Qt
from qgis.PyQt.QtGui import QIcon, QColor
from qgis.PyQt.QtWidgets import (
    QAction, QDialog, QVBoxLayout, QHBoxLayout, QLabel, QComboBox,
    QPushButton, QCheckBox, QMessageBox, QProgressBar, QGroupBox,
    QFormLayout, QInputDialog, QTextEdit, QTabWidget, QWidget, QLineEdit,
    QFileDialog
)
from qgis.core import (
    QgsProject, QgsWkbTypes, QgsFillSymbol, QgsLineSymbol, QgsMarkerSymbol,
    QgsSingleSymbolRenderer, QgsCategorizedSymbolRenderer, QgsRendererCategory,
    QgsMapLayerType, QgsPrintLayout, QgsLayoutItemMap,
    QgsLayoutItemLabel, QgsLayoutItemLegend, QgsLayoutItemScaleBar,
    QgsLayoutItemPicture, QgsLayoutPoint, QgsLayoutSize, QgsUnitTypes,
    QgsLayoutExporter
)

THEMES = {
    "Google Maps": {
        "building": "#E8D8C4", "building_outline": "#C5B39D", "lake": "#AADAFF", "river": "#4A90E2",
        "vegetation": "#CDE8B5", "forest": "#8BC47C", "polygon": "#F2F0EB", "line": "#FFFFFF", "point": "#D64541"
    },
    "ArcGIS Light": {
        "building": "#D8C7B5", "building_outline": "#8C7A68", "lake": "#B9E1F5", "river": "#4B9CD3",
        "vegetation": "#D8EBCB", "forest": "#6FAE5A", "polygon": "#F4F4F2", "line": "#6B6B6B", "point": "#C94C4C"
    },
    "ArcGIS Dark": {
        "building": "#8B8178", "building_outline": "#D6CEC7", "lake": "#4A7896", "river": "#2D9CDB",
        "vegetation": "#5C7A5A", "forest": "#2F6B3A", "polygon": "#30343B", "line": "#E0B84F", "point": "#FF6B5E"
    },
    "Mapbox": {
        "building": "#D7C9BD", "building_outline": "#A99A8D", "lake": "#9ED3F2", "river": "#3288BD",
        "vegetation": "#B7D7A8", "forest": "#4F9D69", "polygon": "#ECE9E3", "line": "#F28E2B", "point": "#E15759"
    },
    "OpenStreetMap": {
        "building": "#D9C3B8", "building_outline": "#B39B8E", "lake": "#AAD3DF", "river": "#4F9DB8",
        "vegetation": "#CDEBB0", "forest": "#8DC56B", "polygon": "#F2EFE9", "line": "#E892A2", "point": "#CC3D3D"
    },
    "National Geographic": {
        "building": "#CDBA8A", "building_outline": "#6F6045", "lake": "#88C9D8", "river": "#2B7A9B",
        "vegetation": "#B6C77A", "forest": "#5E7D38", "polygon": "#E8DDB8", "line": "#8A5A2B", "point": "#A33A2B"
    },
    "Satellite Overlay": {
        "building": "#F2C57C", "building_outline": "#5C4033", "lake": "#59B4D9", "river": "#0077B6",
        "vegetation": "#77A95B", "forest": "#356B35", "polygon": "#8A8A8A", "line": "#FFD166", "point": "#FF595E"
    },
    "Minimal": {
        "building": "#D8D2CC", "building_outline": "#77706A", "lake": "#C7E6F5", "river": "#6BAED6",
        "vegetation": "#DCECCF", "forest": "#86B875", "polygon": "#F5F5F5", "line": "#555555", "point": "#D95F4C"
    },
    "Telecom": {
        "building": "#F3C8B5", "building_outline": "#8A5A44", "lake": "#A8D8F0", "river": "#246FA8",
        "vegetation": "#C5DDA2", "forest": "#548235", "polygon": "#E8E9F3", "line": "#7A3DB8", "point": "#F28C28"
    },
    "Engineering": {
        "building": "#C9B8A7", "building_outline": "#4D4D4D", "lake": "#A6D4E8", "river": "#1F77B4",
        "vegetation": "#BFD7B5", "forest": "#4C8C4A", "polygon": "#E7E7E7", "line": "#333333", "point": "#D62728"
    },
    "Cadastral": {
        "building": "#D9B38C", "building_outline": "#7A5230", "lake": "#C0E1F0", "river": "#3D8FBF",
        "vegetation": "#D7E8C5", "forest": "#679C52", "polygon": "#FFF8DC", "line": "#7F5A3C", "point": "#B23A2F"
    },
    "Hydrology": {
        "building": "#D7CCC8", "building_outline": "#795548", "lake": "#81D4FA", "river": "#1565C0",
        "vegetation": "#A5D6A7", "forest": "#2E7D32", "polygon": "#E3F2FD", "line": "#0277BD", "point": "#00838F",
        "background": "#EAF6FC", "road_major": "#0367A6", "road_secondary": "#4FA3D1", "road_minor": "#8AC6E3"
    },
    "OSM Standard": {
        "building": "#D9C3B8", "building_outline": "#B59E91", "lake": "#AAD3DF", "river": "#72B5CC",
        "vegetation": "#CDEBB0", "forest": "#8DC56B", "polygon": "#F2EFE9", "line": "#D7B16A", "point": "#CC3D3D",
        "background": "#F2EFE9", "road_major": "#E892A2", "road_secondary": "#F3C68B", "road_minor": "#FFFFFF"
    }
}

# Paramètres complémentaires utilisés lorsque le thème ne les définit pas explicitement.
for _theme in THEMES.values():
    _theme.setdefault("background", _theme.get("polygon", "#F2F0EB"))
    _theme.setdefault("road_major", _theme.get("line", "#D95F4C"))
    _theme.setdefault("road_secondary", _theme.get("line", "#E6A85C"))
    _theme.setdefault("road_minor", "#FFFFFF" if _theme.get("background", "#FFFFFF") != "#30343B" else "#B8B8B8")

CLASS_COLORS = [
    "#D32F2F", "#F57C00", "#FBC02D", "#7CB342", "#00897B",
    "#0288D1", "#3949AB", "#8E24AA", "#6D4C41", "#546E7A",
    "#C2185B", "#5D4037"
]

PREFERRED_FIELDS = [
    "class", "type", "fclass", "highway", "category", "road_type",
    "roadclass", "nature", "function", "status", "kind"
]


class MapStylerDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("MapStyler AI 3.0")
        self.setMinimumSize(720, 650)
        layout = QVBoxLayout(self)

        title = QLabel("<h2>MapStyler AI Pro</h2><p>Professional Cartographic Designer for QGIS</p>")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(title)

        self.tabs = QTabWidget()
        layout.addWidget(self.tabs)

        # Onglet Analyse
        analysis_tab = QWidget()
        analysis_layout = QVBoxLayout(analysis_tab)
        self.report = QTextEdit()
        self.report.setReadOnly(True)
        self.report.setPlaceholderText("Cliquez sur Analyser pour controler la geometrie.")
        analysis_layout.addWidget(self.report)
        self.analyze_button = QPushButton("Analyser la geometrie")
        analysis_layout.addWidget(self.analyze_button)
        self.tabs.addTab(analysis_tab, "Analyse")

        # Onglet Styles
        style_tab = QWidget()
        style_layout = QVBoxLayout(style_tab)
        options = QGroupBox("Configuration du style")
        form = QFormLayout(options)
        self.theme_combo = QComboBox()
        self.theme_combo.addItems(THEMES.keys())
        form.addRow("Theme :", self.theme_combo)
        self.visible_only = QCheckBox("Traiter uniquement les couches visibles")
        self.visible_only.setChecked(True)
        form.addRow(self.visible_only)
        self.reorder = QCheckBox("Reorganiser intelligemment les couches")
        self.reorder.setChecked(True)
        form.addRow(self.reorder)
        self.ask_lines = QCheckBox("Demander le champ de classification pour chaque couche ligne")
        self.ask_lines.setChecked(True)
        form.addRow(self.ask_lines)
        self.disable_labels = QCheckBox("Desactiver toutes les etiquettes")
        self.disable_labels.setChecked(True)
        form.addRow(self.disable_labels)
        style_layout.addWidget(options)
        row = QHBoxLayout()
        self.apply_button = QPushButton("Appliquer le style")
        self.restore_button = QPushButton("Restaurer les styles")
        row.addWidget(self.apply_button)
        row.addWidget(self.restore_button)
        style_layout.addLayout(row)
        self.tabs.addTab(style_tab, "Styles")

        # Onglet Mise en page
        layout_tab = QWidget()
        layout_form = QFormLayout(layout_tab)
        self.map_title = QLineEdit("Carte thematique")
        self.map_subtitle = QLineEdit("")
        self.map_author = QLineEdit("Wassim Lamloumi")
        self.map_source = QLineEdit("")
        self.page_size = QComboBox()
        self.page_size.addItems(["A4", "A3"])
        self.orientation = QComboBox()
        self.orientation.addItems(["Automatique", "Portrait", "Paysage"])
        self.layout_name = QLineEdit("MapStyler AI - Carte")
        layout_form.addRow("Titre :", self.map_title)
        layout_form.addRow("Sous-titre :", self.map_subtitle)
        layout_form.addRow("Auteur :", self.map_author)
        layout_form.addRow("Source :", self.map_source)
        layout_form.addRow("Format :", self.page_size)
        layout_form.addRow("Orientation :", self.orientation)
        layout_form.addRow("Nom de la mise en page :", self.layout_name)
        self.create_layout_button = QPushButton("Creer / mettre a jour la mise en page")
        layout_form.addRow(self.create_layout_button)
        self.tabs.addTab(layout_tab, "Mise en page")

        # Onglet Export
        export_tab = QWidget()
        export_form = QFormLayout(export_tab)
        self.dpi = QComboBox()
        self.dpi.addItems(["150", "300", "600"])
        self.dpi.setCurrentText("300")
        self.export_path = QLineEdit()
        browse = QPushButton("Parcourir...")
        path_row = QHBoxLayout()
        path_row.addWidget(self.export_path)
        path_row.addWidget(browse)
        path_widget = QWidget()
        path_widget.setLayout(path_row)
        export_form.addRow("Resolution :", self.dpi)
        export_form.addRow("Fichier PDF :", path_widget)
        self.export_button = QPushButton("Creer la carte et exporter en PDF")
        export_form.addRow(self.export_button)
        self.tabs.addTab(export_tab, "Export PDF")
        self.browse_button = browse

        self.progress = QProgressBar()
        layout.addWidget(self.progress)
        self.close_button = QPushButton("Fermer")
        layout.addWidget(self.close_button)


class MapStylerAI:
    def __init__(self, iface):
        self.iface = iface
        self.action = None
        self.dialog = None
        self.plugin_dir = os.path.dirname(__file__)
        self.original_styles = {}
        self.original_order = []

    def initGui(self):
        self.action = QAction(QIcon(os.path.join(self.plugin_dir, "icon.svg")), "MapStyler AI", self.iface.mainWindow())
        self.action.triggered.connect(self.run)
        self.iface.addPluginToMenu("MapStyler AI", self.action)
        self.iface.addToolBarIcon(self.action)

    def unload(self):
        if self.action:
            self.iface.removePluginMenu("MapStyler AI", self.action)
            self.iface.removeToolBarIcon(self.action)

    def run(self):
        if self.dialog is None:
            self.dialog = MapStylerDialog(self.iface.mainWindow())
            self.dialog.analyze_button.clicked.connect(self.analyze_project)
            self.dialog.apply_button.clicked.connect(self.apply_styles)
            self.dialog.restore_button.clicked.connect(self.restore_styles)
            self.dialog.close_button.clicked.connect(self.dialog.close)
            self.dialog.create_layout_button.clicked.connect(self.create_layout)
            self.dialog.export_button.clicked.connect(self.export_pdf)
            self.dialog.browse_button.clicked.connect(self.choose_pdf_path)
        self.dialog.show()
        self.dialog.raise_()
        self.dialog.activateWindow()

    def target_layers(self):
        project = QgsProject.instance()
        layers = [l for l in project.mapLayers().values() if l.type() == QgsMapLayerType.VectorLayer]
        if self.dialog and self.dialog.visible_only.isChecked():
            root = project.layerTreeRoot()
            layers = [l for l in layers if root.findLayer(l.id()) and root.findLayer(l.id()).isVisible()]
        return layers

    @staticmethod
    def geometry_name(layer):
        geom = QgsWkbTypes.geometryType(layer.wkbType())
        return {
            QgsWkbTypes.GeometryType.PointGeometry: "point",
            QgsWkbTypes.GeometryType.LineGeometry: "line",
            QgsWkbTypes.GeometryType.PolygonGeometry: "polygon",
        }.get(geom, "unknown")

    @staticmethod
    def semantic_type(layer):
        name = layer.name().lower()
        if any(k in name for k in ["building", "buildings", "bati", "bâtiment", "batiment", "footprint"]):
            return "building"
        if any(k in name for k in ["lake", "lac", "reservoir", "étang", "etang"]):
            return "lake"
        if any(k in name for k in ["river", "rivière", "riviere", "stream", "waterway", "oued"]):
            return "river"
        if any(k in name for k in ["forest", "forêt", "foret", "wood"]):
            return "forest"
        if any(k in name for k in ["vegetation", "végétation", "park", "parc", "green"]):
            return "vegetation"
        return "generic"

    def analyze_project(self):
        layers = self.target_layers()
        counts = {"point": 0, "line": 0, "polygon": 0, "unknown": 0}
        empty_layers = 0
        no_crs = 0
        total_features = 0
        valid_geometries = 0
        invalid_geometries = 0
        missing_geometries = 0
        layer_geometry_report = []
        line_suggestions = []

        for layer in layers:
            counts[self.geometry_name(layer)] += 1
            if layer.featureCount() == 0:
                empty_layers += 1
            if not layer.crs().isValid():
                no_crs += 1

            layer_total = 0
            layer_valid = 0
            layer_invalid = 0
            layer_missing = 0
            for feature in layer.getFeatures():
                layer_total += 1
                geometry = feature.geometry()
                if geometry is None or geometry.isNull() or geometry.isEmpty():
                    layer_missing += 1
                elif geometry.isGeosValid():
                    layer_valid += 1
                else:
                    layer_invalid += 1

            total_features += layer_total
            valid_geometries += layer_valid
            invalid_geometries += layer_invalid
            missing_geometries += layer_missing
            layer_score = round((layer_valid / layer_total) * 100) if layer_total else 100
            layer_geometry_report.append(
                f"• {layer.name()} : {layer_score}/100 "
                f"({layer_valid} valides, {layer_invalid} invalides, {layer_missing} vides)"
            )

            if self.geometry_name(layer) == "line":
                suggestion = self.suggest_field(layer)
                line_suggestions.append(f"• {layer.name()} : {suggestion or 'aucun champ recommandé'}")

        geometry_score = round((valid_geometries / total_features) * 100) if total_features else 100
        report = [
            "DIAGNOSTIC DE LA GÉOMÉTRIE",
            "",
            f"Couches vectorielles analysées : {len(layers)}",
            f"Entités analysées : {total_features}",
            f"Géométries valides : {valid_geometries}",
            f"Géométries invalides : {invalid_geometries}",
            f"Géométries vides ou absentes : {missing_geometries}",
            f"Score de géométrie : {geometry_score}/100",
            "",
            "100/100 signifie que toutes les géométries analysées sont valides.",
            "Les couches vides n'abaissent pas le score, car elles ne contiennent aucune géométrie à contrôler.",
            "",
            "Résultat par couche :",
        ]
        report.extend(layer_geometry_report or ["• Aucune couche vectorielle détectée"])
        report.extend([
            "",
            f"Couches vides : {empty_layers}",
            f"Couches sans CRS valide : {no_crs}",
            "",
            "Classification suggérée pour les lignes :",
        ])
        report.extend(line_suggestions or ["• Aucune couche ligne détectée"])
        report.extend([
            "",
            "Recommandations :",
            "• Utiliser une palette cohérente entre toutes les couches.",
            "• Conserver deux bleus distincts pour les lacs et les rivières.",
            "• Classer les lignes par attribut lorsque le champ est pertinent.",
            "• Restaurer les styles d'origine à tout moment avec le bouton dédié."
        ])
        self.dialog.report.setPlainText("\n".join(report))

    @staticmethod
    def suggest_field(layer):
        names = [f.name() for f in layer.fields()]
        lower = {n.lower(): n for n in names}
        for preferred in PREFERRED_FIELDS:
            if preferred in lower:
                return lower[preferred]
        for name in names:
            if any(k in name.lower() for k in ["class", "type", "category", "nature", "road"]):
                return name
        return names[0] if names else None

    def save_original_state(self, layers):
        if self.original_styles:
            return
        project = QgsProject.instance()
        self.original_order = [node.layerId() for node in project.layerTreeRoot().findLayers()]
        for layer in layers:
            self.original_styles[layer.id()] = {
                "renderer": layer.renderer().clone() if layer.renderer() else None,
                "labels_enabled": layer.labelsEnabled()
            }

    def choose_line_fields(self, layers):
        result = {}
        for layer in layers:
            if self.geometry_name(layer) != "line":
                continue
            fields = [f.name() for f in layer.fields()]
            if not fields:
                result[layer.id()] = None
                continue
            suggested = self.suggest_field(layer)
            options = ["Aucun classement (style unique)"] + fields
            default_index = options.index(suggested) if suggested in options else 0
            selected, ok = QInputDialog.getItem(
                self.dialog,
                "Classification des lignes",
                f"Couche : {layer.name()}\nChoisissez le champ de classification :",
                options,
                default_index,
                False
            )
            if not ok:
                return None
            result[layer.id()] = None if selected == options[0] else selected
        return result

    def apply_styles(self):
        layers = self.target_layers()
        if not layers:
            QMessageBox.warning(self.dialog, "MapStyler AI", "Aucune couche vectorielle à traiter.")
            return
        self.save_original_state(layers)
        line_fields = {}
        if self.dialog.ask_lines.isChecked():
            line_fields = self.choose_line_fields(layers)
            if line_fields is None:
                return

        theme = THEMES[self.dialog.theme_combo.currentText()]
        self.dialog.progress.setMaximum(len(layers))
        for i, layer in enumerate(layers, 1):
            geom = self.geometry_name(layer)
            semantic = self.semantic_type(layer)
            if geom == "polygon":
                fill = theme.get(semantic, theme["polygon"])
                outline = theme["building_outline"] if semantic == "building" else "#707070"
                symbol = QgsFillSymbol.createSimple({"color": fill, "outline_color": outline, "outline_width": "0.35"})
                layer.setRenderer(QgsSingleSymbolRenderer(symbol))
            elif geom == "line":
                field = line_fields.get(layer.id())
                if field:
                    self.apply_categorized_line(layer, field, theme)
                else:
                    color = theme["river"] if semantic == "river" else theme["line"]
                    symbol = QgsLineSymbol.createSimple({"color": color, "width": "0.8", "capstyle": "round", "joinstyle": "round"})
                    layer.setRenderer(QgsSingleSymbolRenderer(symbol))
            elif geom == "point":
                symbol = QgsMarkerSymbol.createSimple({"name": "circle", "color": theme["point"], "outline_color": "#FFFFFF", "size": "3.2"})
                layer.setRenderer(QgsSingleSymbolRenderer(symbol))

            if self.dialog.disable_labels.isChecked():
                layer.setLabelsEnabled(False)
            layer.triggerRepaint()
            self.dialog.progress.setValue(i)

        if self.dialog.reorder.isChecked():
            self.reorder_layers(layers)
        self.iface.mapCanvas().setCanvasColor(QColor(theme.get("background", "#F2F0EB")))
        self.iface.mapCanvas().refresh()
        QMessageBox.information(self.dialog, "MapStyler AI", "Le style professionnel a été appliqué avec succès.")

    def apply_categorized_line(self, layer, field_name, theme):
        idx = layer.fields().indexOf(field_name)
        values = list(layer.uniqueValues(idx, 200))
        categories = []
        clean_values = [v for v in values if v not in (None, "") and str(v).strip().lower() not in ("unknown", "unknown type")]

        major_words = ("motorway", "trunk", "primary", "autoroute", "principal", "major", "national")
        secondary_words = ("secondary", "tertiary", "collector", "regional", "secondaire")
        minor_words = ("residential", "service", "track", "path", "local", "minor", "street")

        for i, value in enumerate(sorted(clean_values, key=lambda x: str(x))):
            text = str(value).lower()
            if any(word in text for word in major_words):
                color, width = theme["road_major"], 1.8
            elif any(word in text for word in secondary_words):
                color, width = theme["road_secondary"], 1.25
            elif any(word in text for word in minor_words):
                color, width = theme["road_minor"], 0.75
            else:
                color = [theme["road_major"], theme["road_secondary"], theme["road_minor"], theme["line"]][i % 4]
                width = [1.45, 1.1, 0.8, 0.6][i % 4]
            symbol = QgsLineSymbol.createSimple({
                "color": color,
                "width": str(width),
                "capstyle": "round",
                "joinstyle": "round"
            })
            categories.append(QgsRendererCategory(value, symbol, str(value)))
        layer.setRenderer(QgsCategorizedSymbolRenderer(field_name, categories))

    def reorder_layers(self, layers):
        priority = {"generic": 10, "building": 50, "vegetation": 20, "forest": 18, "lake": 25, "river": 35}
        root = QgsProject.instance().layerTreeRoot()
        sortable = []
        for layer in layers:
            geom_bonus = {"polygon": 0, "line": 30, "point": 60}.get(self.geometry_name(layer), 0)
            sortable.append((priority.get(self.semantic_type(layer), 10) + geom_bonus, layer))
        for _, layer in sorted(sortable, key=lambda item: item[0]):
            node = root.findLayer(layer.id())
            if node and node.parent() == root:
                clone = node.clone()
                root.insertChildNode(0, clone)
                root.removeChildNode(node)

    def choose_pdf_path(self):
        default_name = (QgsProject.instance().baseName() or "carte") + ".pdf"
        path, _ = QFileDialog.getSaveFileName(self.dialog, "Exporter la carte en PDF", default_name, "PDF (*.pdf)")
        if path:
            if not path.lower().endswith(".pdf"):
                path += ".pdf"
            self.dialog.export_path.setText(path)

    def page_dimensions(self):
        size = self.dialog.page_size.currentText()
        portrait = (210.0, 297.0) if size == "A4" else (297.0, 420.0)
        extent = self.iface.mapCanvas().extent()
        orientation = self.dialog.orientation.currentText()
        if orientation == "Paysage" or (orientation == "Automatique" and extent.width() > extent.height()):
            return portrait[1], portrait[0]
        return portrait

    def create_layout(self):
        project = QgsProject.instance()
        manager = project.layoutManager()
        name = self.dialog.layout_name.text().strip() or "MapStyler AI - Carte"
        old = manager.layoutByName(name)
        if old:
            manager.removeLayout(old)

        layout = QgsPrintLayout(project)
        layout.initializeDefaults()
        layout.setName(name)
        manager.addLayout(layout)

        page = layout.pageCollection().page(0)
        page_w, page_h = self.page_dimensions()
        page.setPageSize(QgsLayoutSize(page_w, page_h, QgsUnitTypes.LayoutUnit.LayoutMillimeters))

        margin = 10.0
        header_h = 22.0
        footer_h = 18.0
        legend_w = 52.0

        title = QgsLayoutItemLabel(layout)
        title.setText(self.dialog.map_title.text().strip() or "Carte")
        font = title.font()
        font.setPointSize(18)
        font.setBold(True)
        title.setFont(font)
        title.adjustSizeToText()
        layout.addLayoutItem(title)
        title.attemptMove(QgsLayoutPoint(margin, 7, QgsUnitTypes.LayoutUnit.LayoutMillimeters))

        subtitle_text = self.dialog.map_subtitle.text().strip()
        if subtitle_text:
            subtitle = QgsLayoutItemLabel(layout)
            subtitle.setText(subtitle_text)
            font2 = subtitle.font()
            font2.setPointSize(9)
            subtitle.setFont(font2)
            subtitle.adjustSizeToText()
            layout.addLayoutItem(subtitle)
            subtitle.attemptMove(QgsLayoutPoint(margin, 15, QgsUnitTypes.LayoutUnit.LayoutMillimeters))

        map_item = QgsLayoutItemMap(layout)
        map_item.setRect(0, 0, 100, 100)
        map_item.setExtent(self.iface.mapCanvas().extent())
        map_item.setFrameEnabled(True)
        layout.addLayoutItem(map_item)
        map_item.attemptMove(QgsLayoutPoint(margin, header_h, QgsUnitTypes.LayoutUnit.LayoutMillimeters))
        map_item.attemptResize(QgsLayoutSize(page_w - 2 * margin - legend_w - 5, page_h - header_h - footer_h - margin, QgsUnitTypes.LayoutUnit.LayoutMillimeters))

        legend = QgsLayoutItemLegend(layout)
        legend.setTitle("Legende")
        legend.setLinkedMap(map_item)
        legend.setAutoUpdateModel(True)
        legend.setFrameEnabled(True)
        layout.addLayoutItem(legend)
        legend.attemptMove(QgsLayoutPoint(page_w - margin - legend_w, header_h, QgsUnitTypes.LayoutUnit.LayoutMillimeters))
        legend.attemptResize(QgsLayoutSize(legend_w, page_h - header_h - footer_h - 42, QgsUnitTypes.LayoutUnit.LayoutMillimeters))

        scale = QgsLayoutItemScaleBar(layout)
        scale.setStyle("Single Box")
        scale.setLinkedMap(map_item)
        scale.setUnits(QgsUnitTypes.DistanceUnit.DistanceKilometers)
        scale.setNumberOfSegments(4)
        scale.setNumberOfSegmentsLeft(0)
        scale.setUnitsPerSegment(1)
        scale.setUnitLabel("km")
        scale.applyDefaultSize()
        layout.addLayoutItem(scale)
        scale.attemptMove(QgsLayoutPoint(margin + 4, page_h - footer_h + 2, QgsUnitTypes.LayoutUnit.LayoutMillimeters))

        north = QgsLayoutItemPicture(layout)
        north.setPicturePath(os.path.join(self.plugin_dir, "north_arrow.svg"))
        north.setResizeMode(QgsLayoutItemPicture.ResizeMode.Zoom)
        layout.addLayoutItem(north)
        north.attemptMove(QgsLayoutPoint(page_w - margin - 21, page_h - footer_h - 38, QgsUnitTypes.LayoutUnit.LayoutMillimeters))
        north.attemptResize(QgsLayoutSize(18, 25, QgsUnitTypes.LayoutUnit.LayoutMillimeters))

        info = QgsLayoutItemLabel(layout)
        crs = project.crs().authid() or self.iface.mapCanvas().mapSettings().destinationCrs().authid()
        parts = []
        author = self.dialog.map_author.text().strip()
        source = self.dialog.map_source.text().strip()
        if author:
            parts.append("Auteur : " + author)
        if source:
            parts.append("Source : " + source)
        parts.append("Projection : " + crs)
        parts.append("Date : " + date.today().strftime("%d/%m/%Y"))
        info.setText("\n".join(parts))
        f = info.font()
        f.setPointSize(7)
        info.setFont(f)
        info.adjustSizeToText()
        layout.addLayoutItem(info)
        info.attemptMove(QgsLayoutPoint(page_w - margin - legend_w, page_h - footer_h + 1, QgsUnitTypes.LayoutUnit.LayoutMillimeters))

        self.current_layout = layout
        QMessageBox.information(self.dialog, "MapStyler AI", "La mise en page a ete creee dans le Gestionnaire de mises en page QGIS.")
        return layout

    def export_pdf(self):
        path = self.dialog.export_path.text().strip()
        if not path:
            self.choose_pdf_path()
            path = self.dialog.export_path.text().strip()
        if not path:
            return
        layout = self.create_layout()
        if not layout:
            return
        settings = QgsLayoutExporter.PdfExportSettings()
        settings.dpi = int(self.dialog.dpi.currentText())
        result = QgsLayoutExporter(layout).exportToPdf(path, settings)
        if result == QgsLayoutExporter.ExportResult.Success:
            QMessageBox.information(self.dialog, "MapStyler AI", "PDF cree avec succes :\n" + path)
        else:
            QMessageBox.critical(self.dialog, "MapStyler AI", "Echec de l'export PDF. Code : " + str(result))

    def restore_styles(self):
        if not self.original_styles:
            QMessageBox.information(self.dialog, "MapStyler AI", "Aucun style d'origine n'a encore été enregistré.")
            return
        project = QgsProject.instance()
        for layer_id, state in self.original_styles.items():
            layer = project.mapLayer(layer_id)
            if not layer:
                continue
            if state["renderer"]:
                layer.setRenderer(state["renderer"].clone())
            layer.setLabelsEnabled(state["labels_enabled"])
            layer.triggerRepaint()
        self.iface.mapCanvas().refresh()
        QMessageBox.information(self.dialog, "MapStyler AI", "Les styles d'origine ont été restaurés.")
