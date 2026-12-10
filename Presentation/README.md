# Présentation finale : Valorisation des sels potassiques en K₂SO₄ (voie schoénite)

Présentation de 15 diapositives du projet de groupe sur la production de sulfate de potassium (K₂SO₄) à partir de schoénite et de KCl, par modélisation sous **DWSIM** et **Python (PHREEQC / Pitzer)**.

- **Établissement** : Université Hassan 1er, Faculté des Sciences et Techniques de Settat
- **Filière** : Ingénieur Procédés et Ingénierie Chimique
- **Réalisé par** : Aicha ABOUZIA, Nouhaila HAJJAJE
- **Encadré par** : Pr. Hafsa MESSAOUDI
- **Année universitaire** : 2026/2027

## Contenu du dossier

| Fichier | Rôle |
| --- | --- |
| `Presentation_K2SO4_version_amelioree_v5.pptx` | Source éditable (PowerPoint) |
| `Presentation_K2SO4_version_amelioree_v5.pdf` | Version facilement consultable (sans logiciel particulier) |
| `README.md` | Ce document |

## Structure de la présentation

| Diapo | Contenu |
| --- | --- |
| 1 | Page de titre |
| 2 | Plan de la présentation |
| 3 | Contexte, problématique, objectifs, matières premières et produits |
| 4 | Voies de production (schoénite, glasérite, Mannheim) et choix du procédé |
| 5 | Réaction globale et bilan stœchiométrique (base : 100 kg/h de schoénite) |
| 6 | Schéma de procédé étudié (réaction/cristallisation, séparation, purge/recyclage) |
| 7 | Pourquoi un modèle thermodynamique électrolytique (limite de Raoult, Pitzer, indice de saturation) |
| 8 | Mise en œuvre du modèle de Pitzer sous Python (PHREEQC, `pitzer.dat`, `phreeqpython`) |
| 9 | Simulation sous DWSIM : hypothèses, modèle livré, résultats |
| 10 | Modèle Python : architecture des modules et algorithme itératif |
| 11 | Comparaison critique DWSIM / Python |
| 12 | Interface graphique K-SIM : exploitation des calculs |
| 13 | Limites, incertitudes et portée des résultats |
| 14 | Conclusion, références scientifiques et ressources |
| 15 | Remerciements |

## Hypothèses et choix principaux

- **Base de calcul** : 100 kg/h de schoénite (K₂SO₄·MgSO₄·6H₂O), avec 2 KCl en proportion stœchiométrique.
- **Réaction globale** : K₂SO₄·MgSO₄·6H₂O + 2 KCl → 2 K₂SO₄ + MgCl₂ + 6 H₂O.
- **DWSIM** : modèle de loi de Raoult (sans ions), réacteur de conversion à 100 %, séparateur de composants idéal, avec recyclage et purge. Le modèle eNRTL n'a pas été retenu (problème d'enregistrement et résultats incohérents dans l'environnement utilisé).
- **Python** : calcul d'équilibre solide-liquide avec PHREEQC et le modèle de Pitzer, itéré sur le recyclage jusqu'à une convergence inférieure à 10⁻⁸.

## Résultats principaux (DWSIM)

| Indicateur | Valeur |
| --- | --- |
| Conversion de la schoénite | 99,94 % |
| K₂SO₄ vers le produit | 86,49 kg/h |
| Purge totale | 94,62 kg/h |
| MgCl₂ dans la purge | 25,0 % massique |

Ces valeurs découlent de la stœchiométrie et d'une séparation idéale. Elles ne prédisent pas une cristallisation réelle. L'étude des équilibres de phases est réalisée sous Python.

## Limites à garder en tête

- Base de calcul pédagogique, sans mesures industrielles vérifiées.
- Pas de cinétique, de granulométrie ni de liqueur entraînée.
- Pas de bilan énergétique complet ; lavage, séchage et dimensionnement hors périmètre.
- Comparaison bibliographique indicative uniquement (Chen et al. portent sur un minerai de léonite).
- Les résultats sont des scénarios numériques pédagogiques, à ne pas extrapoler directement à une unité industrielle.

## Ouvrir et modifier la présentation

1. Ouvrir le fichier `.pptx` avec PowerPoint (ou LibreOffice Impress) pour modifier le contenu.
2. La police utilisée est **Aptos**. Si elle est absente, PowerPoint la remplace automatiquement, ce qui peut décaler légèrement les mises en page.
3. Pour une simple consultation, utiliser le fichier `.pdf`.

## Références

- Chen, H., Zhu, M., Song, X. & Yu, J. (2019). *Process parameter sensitivity investigation on the reaction crystallization production of K₂SO₄ with salt lake leonite ore.* RSC Advances, 9, 31004–31012. DOI : 10.1039/c9ra06662d.
- Harvie, C. E., Møller, N. & Weare, J. H. (1984). *The prediction of mineral solubilities in natural waters to high ionic strengths.* Geochimica et Cosmochimica Acta, 48, 723–751.
- Pitzer, K. S. (1991). *Activity Coefficients in Electrolyte Solutions.* 2e édition, CRC Press.
- Parkhurst, D. L. & Appelo, C. A. J. (2013). *Description of input and examples for PHREEQC version 3.* USGS Techniques and Methods 6-A43.
- Morales et al. (2022). *Enthalpies of formation and standard entropies for some potassium Tutton salts.* Référence complète à vérifier.
- Documentation DWSIM : Electrolyte NRTL et Precipitation Reactor ; PHREEQC / base `pitzer.dat`.

