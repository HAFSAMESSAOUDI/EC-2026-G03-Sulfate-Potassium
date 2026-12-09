Simulation DWSIM
================

Édition et modèle thermodynamique
---------------------------------

La simulation a été réalisée avec **DWSIM Patreon Edition**. Deux modèles ont été essayés :

#. **Electrolyte NRTL** avec les ions K⁺, Mg²⁺, Cl⁻ et SO₄²⁻ : le calcul fonctionne, mais **le fichier ne peut pas
   être enregistré** (message d'erreur indiquant qu'un niveau d'abonnement supérieur est requis) et le calcul du
   mélange a donné des valeurs incohérentes (courant à 200 K, entièrement solide). Cette version n'est donc
   pas livrée ; les captures sont conservées en :ref:`annexe <annexe-enrtl>`.
#. **Raoult's Law**, sans ions : version **livrée**. Elle donne un bilan de matière correct mais ne modélise ni la
   solubilité ni la cristallisation.

Compléments : la documentation de DWSIM indique que le package Electrolyte NRTL et le Precipitation Reactor
sont réservés à l'édition Plus (voir :doc:`references`).

Composés
--------

Water, KCl, K₂SO₄ et MgCl₂ proviennent de la base de données de DWSIM. La **schoénite** n'y existe pas : elle a été
créée avec le *Compound Creator*.

.. csv-table:: Propriétés saisies pour la schoénite K₂SO₄·MgSO₄·6H₂O
   :header: "Propriété", "Valeur", "Statut"
   :widths: 28, 26, 46

   "Masse molaire", "402,7218 g/mol", "Calculée (402,71) puis ajustée pour que DWSIM valide l'équilibre de masse de la réaction"
   "ΔfH (solide, 298 K)", "−4540 kJ/mol, soit ≈ −11 273 kJ/kg", "Tables NBS (Wagman) citées par Morales *et al.* (2022) ; saisie comme « gaz idéal » par défaut de DWSIM"
   "Cp du solide", "≈ 1,24 kJ/(kg·K)", "**Estimation** du groupe (≈ 500 J/mol/K), non vérifiée"
   "Masse volumique du solide", "≈ 2150 kg/m³", "De mémoire, **non vérifiée**"
   "Tb, Tc, Pc, Zc, ω, Tf, ΔHfus", "2000 K ; 3000 K ; 10⁷ Pa ; 0,27 ; 0,5 ; 1500 K ; 100 kJ/mol", "**Valeurs fictives** exigées par DWSIM, sans signification physique (un sel hydraté se déshydrate au lieu de fondre)"

.. figure:: _static/dwsim/compound_constantes.png
   :width: 90%
   :alt: Compound Creator, propriétés constantes de la schoénite

   Compound Creator : propriétés constantes de la schoénite (état d'une capture intermédiaire ; les valeurs
   finales sont celles du fichier ``Schoenite.json`` du dépôt).

Réaction
--------

Réaction de type **Conversion** : schoénite −1, KCl −2, K₂SO₄ +2, MgCl₂ +1, eau +6, composé de base : schoénite.
Avec la masse molaire de 402,7 g/mol, DWSIM refusait la réaction (écart de masse de 0,0217 kg/kmol) ; le
coefficient de l'eau a donc été ajusté à **5,99879** (écart de 0,02 %), valeur qui a permis la validation.

.. figure:: _static/dwsim/reaction.png
   :width: 70%
   :alt: Fenêtre de la réaction de conversion

   Réaction de conversion dans DWSIM (stœchiométrie validée, conversion 100 %).

Flowsheet
---------

.. list-table::
   :header-rows: 1
   :widths: 20 30 50

   * - Bloc
     - Objet DWSIM
     - Réglage
   * - MIX-1
     - Mixer
     - Alimentations fraîches (schoénite, KCl, eau) + retour de recyclage
   * - RCONV-1
     - Conversion Reactor
     - Réaction de conversion, **isotherme à 298,15 K**, ΔP = 0
   * - MIX-2
     - Mixer
     - Rassemble les deux sorties du réacteur (vapeur/liquide de Raoult)
   * - CS-1
     - Component Separator
     - K₂SO₄ : 100 % vers « produit » ; tous les autres composés : 0 %
   * - SPL-1
     - Splitter
     - 50 % recyclage / 50 % purge (**hypothèse**)
   * - R-1
     - Recycle
     - Renvoie le recyclage vers MIX-1

Résultats
---------

Le flowsheet converge et le bilan global est fermé. Les débits ci-dessous ont été **convertis en kg/h** à partir des
fractions molaires et des débits molaires relevés sur les captures (cas KCl = 37,0 kg/h).

.. csv-table:: Courants du premier passage (sans recyclage), kg/h
   :header: "Courant", "Eau", "K₂SO₄", "MgCl₂", "Schoénite", "Total"
   :widths: 24, 15, 15, 15, 16, 15

   "7 (sortie 1 du réacteur)", "38,95", "0,08", "0,00", "0,00", "39,03"
   "8 (sortie 2 du réacteur)", "31,97", "86,41", "23,63", "0,06", "142,07"
   "11 (mélange 7 + 8)", "70,93", "86,49", "23,63", "0,06", "181,11"

.. csv-table:: Courants de la boucle de recyclage convergée, kg/h
   :header: "Courant", "Eau", "K₂SO₄", "MgCl₂", "Schoénite", "Total"
   :widths: 24, 15, 15, 15, 16, 15

   "produit", "0,00", "86,49", "0,00", "0,00", "86,49"
   "liqueur mère", "141,85", "0,00", "47,26", "0,13", "189,24"
   "Purge", "70,93", "0,00", "23,63", "0,06", "94,62"
   "Retour (recyclage)", "70,93", "0,00", "23,63", "0,06", "94,62"

**Indicateurs.**

* Conversion de la schoénite : **99,94 %** (le KCl à 37,0 kg/h est légèrement limitant).
* K₂SO₄ au produit : **86,49 kg/h** (maximum stœchiométrique 86,54 kg/h).
* Bilan global : entrées fraîches (100 + 37,0 + 44,1 = 181,1 kg/h) = produit + purge (86,49 + 94,62 = 181,11 kg/h).
* Purge : 94,62 kg/h à **25,0 % massique de MgCl₂** : tout le MgCl₂ formé quitte par la purge.

.. note::

   À l'état stationnaire, **le taux de recyclage ne change pas le produit** : il augmente seulement les débits
   internes. Ce que DWSIM calcule ici est donc imposé par la stœchiométrie et par le séparateur idéal.

Valeurs non exploitées
----------------------

Les températures (383 K, 959 K...), fractions de vapeur et puissances affichées par DWSIM avec Raoult (de
l'ordre de −55 à −600 kW) sont des **artefacts** du modèle, du réacteur isotherme et des enthalpies de formation
de type gaz idéal ; elles ne sont pas reportées. Seuls les débits et les compositions sont exploités.

.. _annexe-enrtl:

Annexe : essai avec Electrolyte NRTL
------------------------------------

.. figure:: _static/dwsim/enrtl_erreur_sauvegarde.png
   :width: 90%
   :alt: Erreur d'enregistrement avec Electrolyte NRTL

   Message d'erreur à l'enregistrement du fichier avec le package Electrolyte NRTL (le message complet est
   tronqué à l'écran). Résultats lus avant l'erreur : conversion de la réaction 99,939 %.
