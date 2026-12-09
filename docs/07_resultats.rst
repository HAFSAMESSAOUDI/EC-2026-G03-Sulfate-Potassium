
Comparaison quantitative des résultats
---------------------------------------

Le tableau suivant présente la comparaison des principaux indicateurs
obtenus par DWSIM et Python pour le scénario étudié.

.. csv-table:: Comparaison des résultats DWSIM et Python
   :file: ../Resultats/comparaison.csv
   :header-rows: 1
   :widths: 25 15 20 20 25

Les résultats montrent une très bonne concordance numérique entre
les deux approches. Les écarts relatifs restent inférieurs à 0,01 %
pour les cinq indicateurs considérés.

La conversion de la schoénite obtenue par Python est légèrement
supérieure à celle de DWSIM. En revanche, le débit de K₂SO₄,
le débit de purge et le débit de liqueur mère sont légèrement
inférieurs.

Ces différences restent très faibles à l'échelle des débits étudiés.

Interprétation des résultats
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

La proximité des résultats peut s'expliquer par la cohérence des
bilans matière et des paramètres utilisés pour ce scénario.

Toutefois, cette concordance numérique ne constitue pas à elle seule
une validation physique du procédé. Les deux modèles ne décrivent
pas nécessairement les mêmes phénomènes avec le même niveau de détail.

DWSIM repose sur une conversion réactionnelle et une séparation
idéale du produit, tandis que le modèle Python utilise une approche
thermodynamique électrolytique pour représenter les équilibres
entre les phases liquide et solide.

Il est donc nécessaire de distinguer la concordance des bilans
matière de la capacité des modèles à prédire la cristallisation réelle.

Les résultats doivent également être confrontés aux données
bibliographiques et aux limites des hypothèses retenues.
