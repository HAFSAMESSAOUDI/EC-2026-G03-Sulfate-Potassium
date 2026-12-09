Le procédé étudié
=================

Contexte et voies de production du K₂SO₄
-----------------------------------------

Le sulfate de potassium (sulphate of potash, SOP) est un engrais potassique sans chlore. Il peut être produit
par plusieurs voies, décrites notamment dans la littérature brevets consultée pour ce projet
(:ref:`10_references <refs-brevets>`) :

.. list-table::
   :header-rows: 1
   :widths: 22 48 30

   * - Voie
     - Principe
     - Statut dans ce projet
   * - **Schoénite** (Voie A)
     - La schoénite K₂SO₄·MgSO₄·6H₂O réagit avec KCl en solution : K₂SO₄ cristallise, MgCl₂ reste dissous.
     - **Voie étudiée**
   * - **Glaserite**
     - KCl (MOP) et Na₂SO₄ donnent la glaserite 3K₂SO₄·Na₂SO₄, qui réagit à son tour avec KCl pour donner le SOP
       (procédé en deux étages, représenté sur un diagramme de Jänecke).
     - Évoquée pour comparaison
   * - **Mannheim**
     - KCl + H₂SO₄ à haute température.
     - Hors périmètre (pas de cristallisation sélective)

Réactions
---------

Réaction globale de conversion (cristallisation réactive) :

.. math::

   \mathrm{K_2SO_4{\cdot}MgSO_4{\cdot}6H_2O\,(s) \;+\; 2\,KCl\,(s) \;\longrightarrow\; 2\,K_2SO_4\,(s) \;+\; MgCl_2\,(aq) \;+\; 6\,H_2O}

Équilibres de dissolution utilisés dans le modèle thermodynamique :

.. math::

   \mathrm{K_2Mg(SO_4)_2{\cdot}6H_2O\,(s) \rightleftharpoons 2K^+ + Mg^{2+} + 2SO_4^{2-} + 6H_2O}

   \mathrm{K_2SO_4\,(s) \rightleftharpoons 2K^+ + SO_4^{2-}}

   \mathrm{KCl\,(s) \rightleftharpoons K^+ + Cl^-}

**Cristallisation sélective** : dans la liqueur riche en MgCl₂, seul K₂SO₄ devient sursaturé ; il précipite donc
sélectivement, tandis que le magnésium reste en solution. La quantité qui cristallise est fixée par la
solubilité de K₂SO₄ dans cette liqueur (chapitre :doc:`03_modelisation`), et non par la stœchiométrie seule.

Stœchiométrie de référence
--------------------------

Calcul personnel du groupe, avec les masses molaires utilisées dans DWSIM (conversion complète, sans eau de
procédé) :

.. csv-table:: Base de calcul : 100 kg/h de schoénite
   :header: "Courant", "M (g/mol)", "kmol/h", "kg/h"
   :widths: 40, 20, 20, 20

   "Schoénite (entrée)", "402,72", "0,2483", "100,0"
   "KCl (entrée, 2 mol/mol)", "74,55", "0,4966", "37,0"
   "K₂SO₄ (sortie)", "174,26", "0,4966", "86,5"
   "MgCl₂ (sortie)", "95,21", "0,2483", "23,6"
   "H₂O libérée (6 mol/mol)", "18,015", "1,490", "26,8"

Schéma du procédé simulé
------------------------

Le schéma retenu pour les deux outils comporte :

#. un **cristalliseur-réacteur** qui reçoit la schoénite, le KCl, l'eau d'appoint et la liqueur recyclée ;
#. une **séparation solide-liquide** qui extrait le K₂SO₄ (produit) de la liqueur mère ;
#. un **séparateur de flux** qui divise la liqueur mère en un **recyclage** vers le réacteur et une **purge**
   évacuant le MgCl₂ (sans purge, MgCl₂ s'accumulerait indéfiniment).

Le séchage et le lavage du produit, présents dans les procédés industriels, ne sont **pas** modélisés.

.. figure:: _static/dwsim/flowsheet.png
   :width: 100%
   :alt: Flowsheet DWSIM avec recyclage

   Flowsheet DWSIM : MIX-1 → RCONV-1 → MIX-2 → CS-1 (séparateur de composants) → SPL-1 (purge / recyclage)
   → bloc Recycle R-1 → retour vers MIX-1.

Article de référence expérimental
---------------------------------

L'étude expérimentale de Chen *et al.* (*RSC Advances*, 2019) porte sur la cristallisation réactive de K₂SO₄ à
partir d'un **minerai de léonite** (K₂SO₄·MgSO₄·4H₂O) et de KCl, étape voisine de la voie schoénite
(la réaction schoénite + KCl y est présentée comme étape industrielle dans l'introduction). Les paramètres
relevés dans l'article, utilisés ici pour la validation, sont :

* température de référence 298,15 K (étude de 283,15 à 308,15 K) ;
* eau minimale calculée par l'équilibre de phases : 75,2 g pour 50,0 g de minerai et 32,0 g de KCl ;
  eau recommandée : 1,1 fois ce minimum ;
* récupération de potassium ≈ 58,9 % pour le produit brut.

.. _refs-brevets:

.. note::

   Les brevets cités dans le chapitre :doc:`10_references` décrivent le procédé industriel. Ce sont des documents
   techniques, pas des articles évalués par des pairs.
