Modèle Python
=============

Architecture du code
--------------------

Le code se trouve dans le dossier ``python/`` du dépôt (documentation de l'API au chapitre :doc:`api`).

.. list-table::
   :header-rows: 1
   :widths: 25 75

   * - Fichier
     - Rôle
   * - ``thermo_pitzer.py``
     - Équilibre solide-liquide du système K⁺, Mg²⁺, Na⁺ / Cl⁻, SO₄²⁻ / H₂O : appelle PHREEQC avec la base
       ``pitzer.dat`` et renvoie les solides précipités et la composition de la liqueur.
   * - ``flowsheet.py``
     - Procédé complet avec recyclage : alimentations fraîches, cristalliseur à l'équilibre, séparation,
       split purge/recyclage, bilans élémentaires.
   * - ``studies.py``
     - Lance toutes les études et écrit les tableaux (CSV) et les figures (PNG) dans ``resultats/``.

Algorithme
----------

#. Convertir les alimentations fraîches en quantités de K, Mg, Cl, SO₄ et d'eau totale (eau libre + eau
   d'hydratation de la schoénite : 6 H₂O par mole).
#. Ajouter la liqueur recyclée de l'itération précédente (zéro à la première).
#. Calculer l'équilibre à la température choisie : solides précipités et liqueur.
#. Diviser la liqueur : fraction *r* recyclée, fraction *1 − r* purgée.
#. Répéter jusqu'à convergence du recyclage (écart relatif < 10⁻⁸).
#. Calculer les indicateurs et vérifier les bilans élémentaires (écart nul dans tous les cas simulés).

Le modèle est un **calcul d'équilibre** : aucune cinétique, aucune taille de cristaux, aucune liqueur
entraînée dans le gâteau.

Résultats
---------

Cas de base : mêmes entrées que DWSIM
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Avec 100 kg/h de schoénite, 37,0 kg/h de KCl et **44,1 kg/h d'eau d'appoint**, le modèle donne à 25 °C :

* **30,3 kg/h de K₂SO₄** cristallisé seulement ;
* **59,7 kg/h de schoénite non dissoute** et 15,2 kg/h de KCl non dissous dans le solide séparé ;
* une pureté du solide de **28,8 %** et un rendement de **35 %**.

Avec si peu d'eau, la liqueur est saturée : la schoénite et le KCl ne se dissolvent pas, la réaction ne peut
pas se faire complètement. Le cas de base de DWSIM, **conversion complète avec 44,1 kg/h d'eau, n'est donc pas
thermodynamiquement réalisable**.

Effet de l'eau d'appoint
~~~~~~~~~~~~~~~~~~~~~~~~

.. figure:: _static/figures/fig1_eau_appoint.png
   :width: 95%
   :alt: Effet de l'eau d'appoint

   K₂SO₄ cristallisé en fonction de l'eau d'appoint (25 °C, recyclage 50 %).

.. csv-table:: Effet de l'eau d'appoint (100 kg/h de schoénite, 37,0 kg/h de KCl, 25 °C)
   :file: data/eau.csv
   :header-rows: 1

* **En dessous de ≈ 150 kg/h**, la schoénite n'est pas entièrement dissoute : le solide est un mélange de K₂SO₄
  et de schoénite (et de KCl pour les très faibles quantités d'eau).
* **À partir de ≈ 150 kg/h**, le solide est du K₂SO₄ presque pur (99,5 %) : on atteint le maximum de
  **58,07 kg/h de K₂SO₄** (rendement 67 %).
* **Au-delà**, plus d'eau dissout davantage de K₂SO₄ : la production décroît (≈ 39 kg/h à 300 kg/h d'eau).

Il existe donc un **optimum** d'eau d'appoint : assez pour dissoudre la schoénite, pas plus. L'article de
référence recommande de même de limiter l'eau à 1,1 fois le minimum calculé par l'équilibre de phases.

Effet du taux de recyclage
~~~~~~~~~~~~~~~~~~~~~~~~~~

.. csv-table:: Effet du recyclage (eau d'appoint 150 kg/h, 25 °C)
   :file: data/recyclage.csv
   :header-rows: 1

Le produit est **identique quel que soit le taux de recyclage** (58,07 kg/h). Explication : la liqueur recyclée est
déjà saturée ; la renvoyer ne modifie pas l'équilibre, seulement le débit interne (les itérations passent de 1 à
154 quand le taux monte à 0,9). La perte de potassium dissous dans la purge est fixée par la solubilité et par
la quantité d'eau qui sort ; **pour la réduire il faut évacuer moins d'eau avec la purge**, par exemple en
concentrant la purge par évaporation, ce qui rejoint le thème du module (*évaporation et cristallisation*).

Effet de la température
~~~~~~~~~~~~~~~~~~~~~~~

.. figure:: _static/figures/fig2_temperature.png
   :width: 85%
   :alt: Effet de la température

   Récupération de K et pureté en fonction de la température (eau d'appoint 150 kg/h).

.. csv-table:: Effet de la température (eau d'appoint 150 kg/h)
   :file: data/temperature.csv
   :header-rows: 1

Le rendement diminue quand la température augmente, ce qui rejoint le sens de variation de l'étude de validation.
À partir de 30 °C, avec 150 kg/h d'eau, de la schoénite reste non dissoute : la dépendance en température de ces
résultats dépend des données de ``pitzer.dat`` pour la schoénite et doit être **confirmée** avant toute
conclusion (cette plage est hors du domaine de température de l'article pour ce cas).

Effet du rapport KCl / schoénite
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. csv-table:: Effet du débit de KCl (100 kg/h de schoénite, eau d'appoint 150 kg/h, 25 °C)
   :file: data/kcl.csv
   :header-rows: 1

Un **défaut** de KCl laisse de la schoénite non dissoute (pureté 92 % à 30 kg/h). Un léger **excès** de KCl (≥ 40 kg/h)
consomme toute la schoénite (pureté 100 %) et fait passer le rendement de 67 % à 74 % ; cette hausse est attribuable
à l'effet d'ion commun (K⁺ en excès, qui diminue la solubilité de K₂SO₄), interprétation à confirmer.
