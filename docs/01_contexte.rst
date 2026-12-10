
Présentation et contexte industriel
===================================

Contexte général
----------------

Le sulfate de potassium (K₂SO₄), également appelé SOP (*Sulfate of Potash*),
est un sel minéral principalement utilisé dans l'industrie des engrais.
Il constitue une source de potassium et de soufre pour les cultures.
Il est particulièrement intéressant pour les sols et les cultures sensibles
aux ions chlorure, car il permet d'apporter du potassium sans introduire
de chlorure supplémentaire.

Le sulfate de potassium peut être obtenu à partir de différentes matières
premières et par plusieurs voies de production. Parmi celles-ci figurent
la réaction du chlorure de potassium avec l'acide sulfurique (procédé
Mannheim), la valorisation de saumures naturelles et le traitement de
minerais potassiques contenant des sulfates.

Dans le cas des minerais potassiques, la schoénite constitue un intermédiaire
intéressant pour la production de K₂SO₄. Sa transformation en présence de
chlorure de potassium permet de produire du sulfate de potassium tout en
transférant le magnésium dans la phase liquide, principalement sous forme
de chlorure de magnésium.

Matières premières et produits
------------------------------

Le procédé étudié repose sur les matières et produits suivants :

* **Schoénite** : K₂SO₄·MgSO₄·6H₂O. Elle constitue la matière première
  principale et apporte les ions potassium, sulfate et magnésium.
* **Chlorure de potassium** : KCl. Il apporte le potassium nécessaire
  à la transformation de la schoénite.
* **Eau** : elle assure la dissolution des sels et constitue le milieu
  liquide dans lequel se déroulent les phénomènes de transfert et
  de cristallisation.
* **Sulfate de potassium** : K₂SO₄. Il représente le produit solide
  recherché.
* **Chlorure de magnésium** : MgCl₂. Il reste principalement dans la
  solution mère et doit être pris en compte dans la gestion des rejets
  et du recyclage.

La réaction globale considérée dans cette étude est :

.. math::

   K_2SO_4 \cdot MgSO_4 \cdot 6H_2O
   + 2KCl
   \rightarrow
   2K_2SO_4 + MgCl_2 + 6H_2O

Enjeux industriels
------------------

La production de sulfate de potassium à partir de sels potassiques
présente plusieurs enjeux :

* **Sélectivité de la cristallisation** : favoriser la formation de
  cristaux de K₂SO₄ tout en maintenant le magnésium dans la phase liquide.
* **Maîtrise de la consommation d'eau** : déterminer une quantité d'eau
  suffisante pour assurer la dissolution des réactifs et obtenir une
  séparation satisfaisante.
* **Récupération du potassium** : limiter les pertes de potassium dans
  la solution mère et dans la purge.
* **Gestion de la solution mère** : étudier le recyclage et la purge
  afin de limiter l'accumulation des espèces dissoutes.
* **Fiabilité de la modélisation** : représenter correctement les
  équilibres entre les phases solide et liquide dans un système
  contenant plusieurs électrolytes.

Objectifs de l'étude
--------------------

L'objectif général est d'étudier la valorisation de la schoénite en
sulfate de potassium par conversion avec le chlorure de potassium,
en combinant une simulation de procédé sous DWSIM et une modélisation
thermodynamique sous Python.

Les objectifs spécifiques sont les suivants :

* Établir le bilan matière de la réaction à partir d'une base de calcul
  de 100 kg/h de schoénite.
* Déterminer la quantité stœchiométrique de KCl nécessaire à la réaction.
* Étudier l'influence de la quantité d'eau sur la dissolution de la
  schoénite et la cristallisation du K₂SO₄.
* Évaluer la quantité de K₂SO₄ récupérée, sa pureté et le taux de
  récupération du potassium.
* Étudier l'effet du recyclage et de la purge de la solution mère.
* Comparer les résultats obtenus par DWSIM et par le modèle Python
  fondé sur le modèle électrolytique de Pitzer.
* Identifier les limites des modèles et les améliorations possibles.

Base de calcul et périmètre
---------------------------

La base de calcul retenue pour l'étude est de 100 kg/h de schoénite.
Les conditions de référence utilisées dans les simulations sont
récapitulées ci-dessous.

.. list-table::
   :header-rows: 1
   :widths: 35 30 35

   * - Paramètre
     - Valeur
     - Statut
   * - Débit de schoénite
     - 100 kg/h
     - Base de calcul pédagogique
   * - Débit de KCl
     - Environ 37,0 kg/h
     - Valeur proche de la stœchiométrie
   * - Eau d'appoint, cas de base
     - 44,1 kg/h
     - Hypothèse de l'étude
   * - Température
     - 25 °C
     - Condition de référence
   * - Taux de recyclage
     - 50 %
     - Hypothèse de simulation

Une étude complémentaire considère une quantité d'eau d'appoint
d'environ 150 kg/h afin d'examiner son influence sur la pureté du
produit solide et sur la récupération du potassium. Cette valeur
correspond à un scénario de simulation et non à une consigne industrielle
validée.

Le périmètre de l'étude comprend :

* la conversion de la schoénite par le KCl ;
* la dissolution des espèces ioniques dans la phase liquide ;
* l'étude des équilibres solide-liquide et de la cristallisation du K₂SO₄ ;
* la séparation du produit solide et de la solution mère ;
* le recyclage partiel et la purge de la solution mère ;
* la comparaison des résultats issus des deux approches de modélisation.

La préparation du minerai, le lavage du produit, le séchage des cristaux,
la cinétique de cristallisation et le dimensionnement détaillé des
équipements ne sont pas étudiés de manière approfondie.

Origine et statut des données
-----------------------------

Il est important de distinguer les données industrielles, les données
bibliographiques et les hypothèses utilisées pour construire les modèles.

**Données industrielles**

Aucune donnée confidentielle ou mesure provenant d'une unité industrielle
réelle n'est considérée comme disponible dans la base de calcul présentée
ici. Les débits utilisés ne doivent donc pas être interprétés comme des
débits de production réels.

**Données bibliographiques**

Les informations relatives aux utilisations du sulfate de potassium,
aux voies de production et aux propriétés des sels sont issues de la
littérature technique et scientifique. Les résultats expérimentaux
publiés sur des minerais potassiques apparentés servent de références
pour discuter les tendances du procédé. Ils ne constituent pas une
validation directe du modèle de conversion de la schoénite étudié ici.

**Hypothèses pédagogiques et données de simulation**

Les valeurs suivantes sont des choix retenus pour construire le cas
d'étude :

* débit de schoénite fixé à 100 kg/h ;
* débit de KCl fixé à environ 37,0 kg/h ;
* débit d'eau d'appoint de 44,1 kg/h pour le cas de base ;
* température de référence de 25 °C ;
* taux de recyclage de 50 % ;
* scénario complémentaire avec environ 150 kg/h d'eau d'appoint.

Ces hypothèses permettent de comparer les résultats des modèles DWSIM
et Python. Elles doivent être considérées comme des paramètres de
simulation et non comme des données industrielles mesurées.
