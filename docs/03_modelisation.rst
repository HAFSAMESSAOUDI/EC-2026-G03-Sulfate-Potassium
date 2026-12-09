Modélisation thermodynamique
============================

Pourquoi un modèle d'électrolytes
---------------------------------

La liqueur du procédé est une solution **concentrée** de K⁺, Mg²⁺, Cl⁻ et SO₄²⁻ (force ionique de 6 à 20 mol/kg
d'eau dans nos cas). La loi de Raoult, qui suppose des solutions idéales, ne représente ni la solubilité des sels
ni la sursaturation. Le modèle de **Pitzer** est la référence pour ce type de saumures.

Modèle de Pitzer
----------------

L'énergie de Gibbs d'excès de la solution s'écrit, pour une masse :math:`w_w` d'eau,

.. math::

   \frac{G^{ex}}{w_w R T} = f(I) + \sum_i \sum_j m_i m_j \lambda_{ij}(I)
   + \sum_i \sum_j \sum_k m_i m_j m_k \mu_{ijk}

où :math:`f(I)` est un terme de Debye-Hückel dépendant de la force ionique :math:`I`, et les coefficients
:math:`\lambda_{ij}` et :math:`\mu_{ijk}` rassemblent les interactions binaires et ternaires (paramètres
:math:`\beta^{(0)}`, :math:`\beta^{(1)}`, :math:`C^{\varphi}`, :math:`\theta`, :math:`\psi`). Les coefficients
d'activité et d'osmose s'en déduisent par dérivation.

**Équilibre solide-liquide.** Un solide est en équilibre avec la solution lorsque son indice de saturation

.. math::

   SI = \log_{10}\frac{\mathrm{IAP}}{K_{sp}(T)} = 0

où IAP est le produit des activités ioniques. Un solide ne précipite que si :math:`SI > 0`.

Mise en œuvre : PHREEQC et ``pitzer.dat``
-----------------------------------------

Les paramètres de Pitzer **ne sont pas recopiés à la main** dans ce projet : ils proviennent du fichier
``pitzer.dat`` livré avec le moteur PHREEQC (US Geological Survey), appelé depuis Python avec le paquet
``phreeqpython``. Ce fichier contient les paramètres du système Na-K-Mg-Ca-Cl-SO₄-H₂O et les constantes de
solubilité des minéraux de ce système. L'origine exacte des paramètres (Harvie, Møller et Weare, 1984 ;
Plummer *et al.*, 1988) est à vérifier dans l'en-tête du fichier et dans le manuel PHREEQC avant citation.

Les phases solides autorisées à précipiter dans le calcul sont : arcanite (K₂SO₄), schoénite, léonite, sylvite
(KCl), carnallite, bischofite, kaïnite, glaserite, halite, hexahydrite, epsomite et kiesérite. Chaque phase est
introduite avec une quantité initiale nulle et n'apparaît que si elle est sursaturée.

Validation 1 : solubilité de K₂SO₄ dans l'eau et dans MgCl₂ (25 °C)
---------------------------------------------------------------------

.. csv-table:: Solubilité de K₂SO₄ calculée (25 °C)
   :file: data/solubilite.csv
   :header-rows: 1

* Dans l'eau pure, le modèle donne **11,06 g de K₂SO₄ pour 100 g d'eau** à 25 °C ; la valeur de la littérature
  est de l'ordre de 11 g/100 g (valeur de mémoire, **à vérifier** dans un handbook).
* La solubilité **augmente** avec la teneur en MgCl₂ (effet de sel) : c'est ce qui limite la quantité de K₂SO₄
  qui cristallise dans la liqueur mère.

Validation 2 : comparaison avec l'étude expérimentale de Chen *et al.*
-----------------------------------------------------------------------

Cas simulé : 50,0 g de minerai de léonite + 32,0 g de KCl + 82,5 g d'eau à 298,15 K. La composition du minerai
est celle du tableau 1 de l'article (% massique : Mg 7,12 ; K 19,59 ; Na 0,82 ; Cl 3,15 ; S 16,55).
L'eau d'hydratation du minerai (≈ 18,7 g pour 100 g) est **reconstituée par différence** et les insolubles
(1,02 %) sont ignorés : ce sont des hypothèses du groupe.
