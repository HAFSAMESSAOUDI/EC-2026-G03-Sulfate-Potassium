# Modèle de simulation DWSIM

## 1. Présentation

Ce dossier regroupe les fichiers natifs DWSIM et les données nécessaires à l'ouverture, à l'exécution et à l'analyse de la simulation du procédé de production du sulfate de potassium (K₂SO₄).

Le procédé étudié repose sur la réaction de la schoénite avec le chlorure de potassium (KCl), suivie de la séparation des produits, de la récupération de la liqueur mère et du recyclage d'une partie de celle-ci.

**Réaction globale étudiée :**

\[
K_2SO_4 \cdot MgSO_4 \cdot 6H_2O + 2KCl
\rightarrow 2K_2SO_4 + MgCl_2 + MgSO_4 + 6H_2O
\]

*Remarque : cette équation doit être vérifiée et harmonisée avec la réaction réellement implémentée dans le fichier DWSIM et le modèle Python.*

## 2. Contenu du dossier

| Fichier | Description |
|---|---|
| `*.dwxmz` ou `*.dwxm` | Fichier natif de simulation DWSIM |
| `README.md` | Présentation et conditions d'utilisation du modèle |
| `data/` | Données et paramètres complémentaires utilisés dans la simulation |
| `rapport_simulation.pdf` | Rapport des résultats de simulation, si disponible |

## 3. Environnement de simulation

Les informations suivantes décrivent l'environnement utilisé pour réaliser le modèle :

- **Logiciel :** DWSIM.
- **Version :** à compléter selon la version réellement utilisée.
- **Système d'unités :** SI (kg/h, °C, bar ou unités effectivement utilisées).
- **Composants :** schoénite, KCl, K₂SO₄, MgCl₂ et eau, selon les composants effectivement définis dans le fichier.
- **Paquet thermodynamique :** à préciser selon la configuration réelle du fichier.
- **Paramètres d'interaction :** à renseigner si le modèle en utilise.

## 4. Description du procédé simulé

Le schéma de simulation comprend les principales étapes suivantes :

1. Introduction des réactifs frais : schoénite, KCl et eau d'appoint.
2. Réaction chimique globale dans le réacteur de conversion.
3. Séparation idéale du K₂SO₄ de la phase liquide.
4. Récupération de la liqueur mère.
5. Division du courant de liqueur mère entre purge et recyclage.
6. Retour de la fraction recyclée vers le procédé.

Le taux de recyclage nominal considéré dans le scénario de référence est de **50 %**, conformément au paramétrage de la simulation.

## 5. Hypothèses et spécifications

Le modèle repose sur les hypothèses suivantes, sous réserve de leur confirmation dans le fichier natif :

- Régime permanent.
- Réaction représentée par une conversion globale imposée.
- Séparation idéale du produit solide et de la phase liquide.
- Division de la liqueur mère selon un taux de recyclage fixé.
- Absence de modélisation détaillée de la cinétique de réaction.
- Absence de description rigoureuse de la nucléation et de la croissance cristalline.

Les spécifications des équipements, les conversions imposées et les paramètres de convergence doivent être consultés dans le fichier DWSIM.

## 6. Thermodynamique et cristallisation

Le procédé implique un système multicomposant contenant des sels, de l'eau et des espèces hydratées.

La représentation thermodynamique de tels systèmes nécessite une attention particulière, notamment concernant :

- Les équilibres liquide-solide.
- La solubilité du K₂SO₄ en fonction de la température.
- La présence éventuelle de sels doubles et d'hydrates.
- Les effets des interactions ioniques.
- La composition de la liqueur mère.

Les données de solubilité et les paramètres thermodynamiques doivent être documentés avec leurs sources bibliographiques et leurs domaines de validité.

**Limite importante :** un calcul de flash liquide-vapeur ne représente pas automatiquement une cristallisation solide-liquide. De même, un séparateur idéal ne constitue pas un modèle d'équilibre de cristallisation.

Les phénomènes de solubilité, de sursaturation, de nucléation et de croissance cristalline qui ne sont pas explicitement représentés dans DWSIM doivent être traités par un modèle externe ou présentés comme des limites de la simulation.

## 7. Méthode de convergence

Le procédé comporte une boucle de recyclage de la liqueur mère.

La convergence dépend notamment :

- Du taux de recyclage.
- Des spécifications des courants.
- De l'ordre de calcul des équipements.
- Des tolérances et méthodes numériques configurées dans DWSIM.

La méthode de convergence et les tolérances effectivement utilisées doivent être précisées à partir des paramètres du fichier natif.

## 8. Scénario nominal

Le scénario nominal est défini par les débits d'alimentation suivants :

| Courant | Débit massique |
|---|---:|
| Schoénite fraîche | 100 kg/h |
| KCl frais | 37 kg/h |
| Eau d'appoint | 44,1 kg/h |
| Taux de recyclage | 50 % |

Les résultats de référence comprennent notamment :

- Le débit de K₂SO₄ produit.
- La conversion de la schoénite.
- Le débit de purge.
- La composition de la liqueur mère.
- L'écart du bilan matière global.

Les valeurs doivent être interprétées en tenant compte des hypothèses de séparation et de réaction du modèle.

## 9. Limites du modèle

La simulation DWSIM constitue une représentation simplifiée du procédé. Ses résultats ne doivent pas être interprétés comme une validation expérimentale ou industrielle.

Les principales limites concernent :

- La représentation des électrolytes et des interactions ioniques.
- La prise en compte des hydrates et des sels doubles.
- La prédiction de la solubilité et des équilibres solide-liquide.
- La modélisation de la cristallisation réelle.
- Les hypothèses de séparation idéale.

Les opérations réellement simulées dans DWSIM doivent être distinguées des calculs réalisés par le modèle Python externe.

## 10. Ouverture de la simulation

Pour ouvrir le modèle :

1. Installer la version de DWSIM utilisée pour créer le fichier.
2. Télécharger le fichier natif de simulation.
3. Ouvrir le fichier avec DWSIM.
4. Vérifier la disponibilité des composants et des paramètres thermodynamiques.
5. Vérifier les spécifications des équipements et les courants d'alimentation.
6. Exécuter la simulation et vérifier la convergence.

En cas d'incompatibilité entre versions, certaines fonctionnalités ou propriétés thermodynamiques peuvent nécessiter une vérification.

## 11. Références

Les références bibliographiques, les données de solubilité et les sources des paramètres thermodynamiques sont regroupées dans la documentation scientifique du projet.

Elles doivent être associées aux hypothèses et aux valeurs utilisées dans le modèle.