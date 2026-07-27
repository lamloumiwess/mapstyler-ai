# Changelog - MapStyler AI

## [3.0.0] - 2026-07-27

### Ajouts
- Premiere version publique
- 13 themes cartographiques integres
- Analyse de la validite geometrique des couches vectorielles
- Creation automatique d'une mise en page PDF (titre, legende, barre d'echelle, nord, cartouche)
- Export PDF a 150/300/600 dpi
- Restauration des styles d'origine

### Correction
- Qualification explicite des enums PyQt/QGIS pour la compatibilite Qt6
  (`Qt.AlignmentFlag.AlignCenter`, `QgsWkbTypes.GeometryType.*`,
  `QgsUnitTypes.LayoutUnit.LayoutMillimeters`, `QgsUnitTypes.DistanceUnit.DistanceKilometers`,
  `QgsLayoutItemPicture.ResizeMode.Zoom`, `QgsLayoutExporter.ExportResult.Success`)
  dans `mapstyler_ai.py`.
