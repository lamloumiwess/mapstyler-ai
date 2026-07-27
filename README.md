# MapStyler AI 3.0

*A cartographic styling assistant for QGIS — see [Usage (English)](#usage-english) below.*

Auteur : **Wassim Lamloumi**

Fonctions principales :
- analyse geometrique uniquement avec le bouton Analyser ;
- 13 themes cartographiques inspires de references connues ;
- classification facultative de toutes les couches lignes ;
- creation automatique d'une mise en page A4/A3 avec titre, legende, barre d'echelle, nord et cartouche ;
- export PDF a 150, 300 ou 600 dpi ;
- restauration des styles d'origine.

Les themes Google, Esri, Mapbox et OSM sont des interpretations visuelles et ne copient pas de styles proprietaires.

## Utilisation

1. Ouvrir MapStyler AI (barre d'outils ou menu Extensions)
2. Onglet **Analyse** : cliquer sur "Analyser la geometrie" pour verifier la validite des couches
3. Onglet **Styles** : choisir un theme, cocher les options souhaitees, cliquer sur "Appliquer le style"
4. Onglet **Mise en page** : renseigner titre/auteur/source, cliquer sur "Creer / mettre a jour la mise en page"
5. Onglet **Export PDF** : choisir la resolution et le fichier de sortie, cliquer sur "Creer la carte et exporter en PDF"
6. "Restaurer les styles" annule les changements de style appliques par le plugin

## Usage (English)

1. Open MapStyler AI (toolbar icon or Plugins menu)
2. **Analysis** tab: click "Analyser la geometrie" to check geometry validity across your vector layers
3. **Styles** tab: pick a theme, tick the options you want, click "Appliquer le style" to restyle all target layers
4. **Layout** tab: fill in the title/author/source, click "Creer / mettre a jour la mise en page" to build a print layout
5. **Export PDF** tab: pick the resolution and output file, click "Creer la carte et exporter en PDF"
6. "Restaurer les styles" reverts any style changes applied by the plugin

## License

GNU General Public License v3.0 — see [LICENSE](LICENSE).
