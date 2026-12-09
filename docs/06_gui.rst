
Interface graphique et utilisation
==================================

Présentation générale
---------------------

L'application K-SIM est une interface graphique interactive développée
avec **Streamlit** et le langage Python. Elle permet de réaliser des
calculs liés à la production du sulfate de potassium (K₂SO₄) à partir
de la schoénite et du chlorure de potassium (KCl).

L'objectif de cette interface est de faciliter l'exploitation du modèle
de calcul en permettant à l'utilisateur de modifier les paramètres
opératoires, de visualiser les résultats et d'étudier l'influence
de certaines variables sur les performances du procédé.

L'application est organisée autour de plusieurs fichiers :

* ``app.py`` : point d'entrée de l'interface Streamlit ;
* ``engine.py`` : moteur de calcul utilisé par l'application ;
* ``schema.py`` : définition des éléments de présentation du procédé ;
* ``style.css`` : personnalisation de l'apparence graphique.

L'interface utilise également des bibliothèques Python pour le traitement
des données et la représentation graphique.

Fonctionnalités principales
----------------------------

L'application permet notamment de :

* modifier les débits des matières premières ;
* définir le taux de conversion de la réaction ;
* définir le taux de recyclage de la solution mère ;
* visualiser les indicateurs de performance du procédé ;
* consulter les tableaux de bilans matière ;
* visualiser les résultats sous forme de graphiques interactifs ;
* comparer certains résultats avec les valeurs de référence issues
  de la simulation DWSIM ;
* réaliser une étude de sensibilité ;
* exporter les résultats disponibles au format CSV.

Paramètres d'entrée
-------------------

Les paramètres d'entrée sont modifiables directement depuis l'interface.
Les valeurs initiales présentées dans le tableau correspondent au cas
de base utilisé dans le projet.

.. list-table::
   :header-rows: 1
   :widths: 30 20 20 30

   * - Paramètre
     - Unité
     - Valeur initiale
     - Plage admissible
   * - Débit de schoénite
     - kg/h
     - 100
     - À partir de 0
   * - Débit de KCl
     - kg/h
     - 37
     - À partir de 0
   * - Débit d'eau d'appoint
     - kg/h
     - 44,1
     - À partir de 0
   * - Taux de conversion
     - %
     - 99,9354
     - 0 à 100
   * - Taux de recyclage
     - %
     - 50
     - 0 à 90

Les bornes maximales des débits doivent être précisées conformément
aux limites effectivement définies dans le code de l'interface.

Résultats et sorties
--------------------

Après la modification des paramètres, l'application présente les
résultats du calcul sous différentes formes.

**Indicateurs de performance**

Les indicateurs permettent de suivre notamment :

* la quantité de sulfate de potassium produite ;
* le taux de conversion ;
* le débit de purge ;
* la concentration massique de MgCl₂ dans la purge.

**Bilans matière**

Des tableaux permettent de consulter les débits des différents
courants et les résultats des bilans matière.

**Visualisation graphique**

L'application propose des graphiques interactifs permettant
d'interpréter les résultats et de suivre les variations de certains
paramètres du procédé.

**Comparaison et analyse**

Une comparaison avec les résultats de référence de DWSIM est proposée.
L'application comporte également une étude de sensibilité permettant
d'examiner l'influence des paramètres opératoires sur les résultats.

**Exportation**

Les résultats disponibles peuvent être exportés au format CSV afin
de faciliter leur exploitation dans un tableur ou un autre outil
d'analyse.

Captures d'écran de l'application
---------------------------------

Les captures suivantes doivent illustrer les principales parties
de l'interface.

.. figure:: _static/gui/interface_principale.png
   :alt: Interface principale de l'application K-SIM
   :align: center
   :width: 90%

   Figure : Interface principale de l'application K-SIM.

.. figure:: _static/gui/parametres_entree.png
   :alt: Paramètres d'entrée de l'application
   :align: center
   :width: 90%

   Figure : Zone de saisie des paramètres opératoires.

.. figure:: _static/gui/resultats.png
   :alt: Résultats et indicateurs de performance
   :align: center
   :width: 90%

   Figure : Affichage des indicateurs et des résultats du calcul.

.. figure:: _static/gui/graphiques.png
   :alt: Graphiques de visualisation des résultats
   :align: center
   :width: 90%

   Figure : Visualisation graphique et analyse des résultats.

Installation et lancement local
-------------------------------

L'application nécessite Python ainsi que les bibliothèques indiquées
dans le fichier ``requirements.txt``.

Depuis le répertoire principal du projet, créer et activer un
environnement virtuel :

.. code-block:: powershell

   python -m venv .venv
   .venv\Scripts\activate

Installer les dépendances :

.. code-block:: powershell

   python -m pip install -r requirements.txt

Lancer ensuite l'application avec la commande :

.. code-block:: powershell

   streamlit run GUI/app.py

Une fois le serveur démarré, Streamlit affiche dans le terminal
l'adresse locale permettant d'accéder à l'application depuis
un navigateur web.

Dépendances principales
-----------------------

Les bibliothèques utilisées par l'interface comprennent notamment :

* **Streamlit** : création et exécution de l'interface graphique ;
* **Pandas** : manipulation des tableaux de données ;
* **NumPy** : opérations numériques ;
* **Plotly** : création de graphiques interactifs.

Les versions exactes doivent être consultées dans le fichier
``requirements.txt`` du projet.

Scénario d'utilisation
----------------------

Un scénario simple permet de tester l'application à partir du cas
de base retenu dans l'étude.

1. Lancer l'application avec la commande indiquée précédemment.
2. Accéder à l'interface dans le navigateur.
3. Saisir un débit de schoénite de 100 kg/h.
4. Définir le débit de KCl à 37 kg/h.
5. Fixer le débit d'eau d'appoint à 44,1 kg/h.
6. Définir le taux de conversion à 99,9354 %.
7. Fixer le taux de recyclage à 50 %.
8. Consulter les indicateurs et les tableaux de bilans matière.
9. Examiner les graphiques et les résultats de comparaison.
10. Exporter les résultats au format CSV si nécessaire.

Ce scénario permet de reproduire le cas de base de l'application.
Les résultats obtenus doivent être interprétés en tenant compte
des hypothèses et des limites du modèle de calcul.

Gestion des erreurs et limites
------------------------------

Les erreurs peuvent notamment être liées à des valeurs d'entrée
invalides, à des paramètres incompatibles ou à des problèmes
d'installation des dépendances.

Les contrôles et les messages d'erreur doivent être décrits à partir
du comportement réellement implémenté dans le code de l'application.
Il convient notamment de vérifier :

* le comportement lorsque les débits sont nuls ;
* le comportement lorsque les taux dépassent leurs bornes ;
* la gestion des valeurs manquantes ou incorrectes ;
* le comportement en cas d'échec du calcul ;
* les messages affichés à l'utilisateur.

Les résultats affichés dépendent des hypothèses du moteur de calcul.
La comparaison avec DWSIM doit donc être considérée en tenant compte
des différences entre les deux approches de modélisation.

Déploiement et accessibilité
----------------------------

L'application peut être exécutée localement à l'aide de Streamlit.
Un déploiement sur une plateforme compatible avec les applications
Python, telle que Streamlit Community Cloud, peut également être envisagé.

GitHub Pages permet d'héberger des fichiers statiques, notamment
la documentation Sphinx générée en HTML, mais ne permet pas d'exécuter
directement une application Streamlit nécessitant un serveur Python.

Ainsi, la documentation et l'application interactive correspondent
à deux éléments distincts :

* la documentation Sphinx peut être publiée sur GitHub Pages ;
* l'application Streamlit nécessite un hébergement compatible
  avec l'exécution d'un serveur Python.

L'URL publique de l'application sera ajoutée après son déploiement.
