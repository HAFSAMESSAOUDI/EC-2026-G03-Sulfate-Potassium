
Conclusion et perspectives
==========================

Conclusion générale
-------------------

Ce projet a porté sur l'étude de la valorisation des sels potassiques
en sulfate de potassium (K₂SO₄), par conversion de la schoénite
en présence de chlorure de potassium (KCl).

L'objectif principal était de représenter le procédé à l'aide
de deux approches complémentaires : une simulation de procédé
sous DWSIM et une modélisation thermodynamique sous Python,
fondée sur le modèle électrolytique de Pitzer via PHREEQC.

La première étape a consisté à établir la réaction globale,
à déterminer les quantités stœchiométriques des réactifs et
à définir une base de calcul de 100 kg/h de schoénite.
Le débit de KCl retenu est d'environ 37,0 kg/h.

La simulation DWSIM a permis de construire une représentation
du procédé intégrant la réaction, la séparation du produit solide
et le recyclage partiel de la solution mère. Pour les conditions
simulées, la quantité de K₂SO₄ obtenue est d'environ 86,5 kg/h.
Cette valeur correspond à une conversion imposée et à une
séparation idéale du produit. Elle ne représente donc pas
une prédiction directe de la cristallisation réelle.

En complément, le modèle Python a permis d'étudier les équilibres
électrolytiques et la répartition des espèces entre les phases
liquide et solide.

L'étude de l'influence du débit d'eau d'appoint a mis en évidence
deux comportements différents :

* Pour un débit d'eau de 44,1 kg/h, le modèle Python prévoit
  environ 30,3 kg/h de K₂SO₄ récupéré, une pureté d'environ 29 %
  et 59,7 kg/h de schoénite non dissoute.
* Pour un débit d'eau d'environ 150 kg/h, la quantité de K₂SO₄
  récupérée atteint environ 58,07 kg/h, avec une pureté d'environ
  99,5 % et un rendement d'environ 67 % par rapport à la
  production stœchiométrique maximale.

Ces résultats montrent que le débit d'eau d'appoint constitue
un paramètre important pour la dissolution de la schoénite et
la qualité du produit solide. Son augmentation améliore les
performances observées dans les scénarios étudiés, mais entraîne
également une consommation d'eau plus importante.

La comparaison entre DWSIM et Python a également permis de mettre
en évidence l'influence des hypothèses de modélisation sur les
résultats. Les différences observées s'expliquent notamment par
la conversion imposée et la séparation idéale dans DWSIM, ainsi
que par la prise en compte des équilibres solide-liquide dans
le modèle Python.

Ainsi, les deux outils présentent des intérêts complémentaires :
DWSIM permet de représenter l'organisation générale du procédé
et ses bilans matière, tandis que Python apporte une description
plus détaillée des équilibres électrolytiques.

Limites de l'étude
------------------

Malgré les résultats obtenus, plusieurs limites doivent être
prises en considération :

* Les débits opératoires utilisés reposent en partie sur des
  hypothèses pédagogiques et ne correspondent pas nécessairement
  à des données industrielles mesurées.
* La cristallisation réelle n'est pas calculée dans DWSIM,
  car le modèle utilise une conversion imposée et une séparation
  idéale du K₂SO₄.
* Le modèle Python repose principalement sur les équilibres
  thermodynamiques et ne décrit pas complètement la cinétique
  de nucléation et de croissance cristalline.
* La granulométrie, la morphologie des cristaux et les phénomènes
  de transfert de matière ne sont pas étudiés.
* Aucun bilan énergétique complet ne permet de quantifier
  les consommations de chauffage, de refroidissement ou
  d'évaporation.
* La comparaison avec les résultats bibliographiques reste
  indicative, car les matières premières et les conditions
  expérimentales ne sont pas strictement identiques.
* Les résultats obtenus à l'échelle de la base de calcul retenue
  ne peuvent pas être directement extrapolés à une installation
  industrielle.

Perspectives d'amélioration
---------------------------

Afin d'améliorer la précision et la représentativité des modèles,
plusieurs perspectives peuvent être envisagées.

**1. Amélioration des données d'entrée**

Remplacer progressivement les hypothèses pédagogiques par des
données expérimentales ou industrielles vérifiées, notamment
les débits, les compositions des matières premières et les
propriétés thermodynamiques des espèces présentes.

**2. Approfondissement de l'étude thermodynamique**

Compléter les données de solubilité et vérifier le domaine
de validité des paramètres du modèle Pitzer, en particulier
pour les températures et les concentrations étudiées.

**3. Optimisation des conditions opératoires**

Réaliser une étude paramétrique plus complète sur le débit
d'eau d'appoint, le taux de recyclage, le débit de purge,
la température et le rapport KCl/schoénite.

Cette étude permettrait de rechercher des conditions favorables
à la récupération du potassium et à la pureté du produit,
tout en limitant la consommation d'eau.

**4. Intégration du bilan énergétique**

Ajouter les besoins énergétiques associés aux opérations
de chauffage, de refroidissement, d'évaporation et de séchage
afin d'évaluer les performances énergétiques du procédé.

**5. Modélisation plus complète de la cristallisation**

Intégrer les phénomènes de nucléation et de croissance cristalline
afin de pouvoir étudier la taille et la distribution granulométrique
des cristaux de K₂SO₄.

**6. Amélioration de la récupération des produits**

Étudier le lavage des cristaux, la récupération du potassium
présent dans la solution mère et la valorisation éventuelle
des sels contenus dans la purge.

**7. Validation expérimentale**

Confronter les résultats des simulations à des essais expérimentaux
réalisés dans des conditions comparables. Cette étape permettrait
d'évaluer plus précisément la capacité prédictive des modèles.

**8. Développement de l'outil numérique**

Poursuivre le développement de l'application interactive K-SIM
afin de faciliter la modification des paramètres opératoires,
la visualisation des résultats, la comparaison des scénarios
et l'exploitation des résultats de simulation.

Conclusion finale
-----------------

Ce travail a permis de développer une première approche numérique
de la production de sulfate de potassium à partir de la schoénite
et du chlorure de potassium.

L'association de DWSIM et de Python a permis de combiner
la représentation globale du procédé avec une étude plus détaillée
des équilibres électrolytiques.

Les résultats montrent notamment l'importance du choix des
conditions opératoires, en particulier du débit d'eau, sur
la dissolution de la matière première et la qualité du produit
obtenu.

Cette étude constitue ainsi une base de travail pour des
investigations complémentaires visant à améliorer la récupération
du potassium, la pureté du K₂SO₄ et les performances globales
du procédé.
