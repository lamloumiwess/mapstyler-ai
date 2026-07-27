# Changelog - MapStyler AI

## [3.0.0] - 2026-07-27

### Added
- First public release
- 13 built-in cartographic themes
- Vector layer geometry validity analysis
- Automatic PDF map layout (title, legend, scale bar, north arrow, cartouche)
- PDF export at 150/300/600 dpi
- Original style restore

### Fixed
- Qualified PyQt/QGIS enums for Qt6 compatibility
  (`Qt.AlignmentFlag.AlignCenter`, `QgsWkbTypes.GeometryType.*`,
  `QgsUnitTypes.LayoutUnit.LayoutMillimeters`, `QgsUnitTypes.DistanceUnit.DistanceKilometers`,
  `QgsLayoutItemPicture.ResizeMode.Zoom`, `QgsLayoutExporter.ExportResult.Success`)
  in `mapstyler_ai.py`.
- Translated the whole user interface from French to English.
