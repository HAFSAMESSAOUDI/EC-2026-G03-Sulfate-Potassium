
Reproduction du travail
=======================

Objectif
--------

Cette section décrit les ressources logicielles, les fichiers,
les paramètres opératoires et les étapes nécessaires pour reproduire
l'étude de production du sulfate de potassium (K₂SO₄) à partir
de la conversion de la schoénite par le chlorure de potassium.

La démarche comprend quatre étapes principales :

* la simulation du procédé sous DWSIM ;
* l'exécution du modèle thermodynamique et des calculs sous Python ;
* l'exploitation des résultats à travers l'interface graphique K-SIM ;
* la génération de la documentation technique avec Sphinx.

Environnement logiciel
----------------------

Les logiciels et bibliothèques utilisés dans le projet sont présentés
dans le tableau suivant.

.. list-table:: Environnement logiciel
   :header-rows: 1
   :widths: 30 30 40

   * - Logiciel ou outil
     - Version
     - Utilisation
   * - DWSIM
     - À compléter
     - Modélisation et simulation du procédé
   * - Python
     - À compléter
     - Calculs thermodynamiques et bilans matière
   * - PHREEQC
     - À compléter
     - Calcul des équilibres électrolytiques avec Pitzer
   * - Streamlit
     - À préciser dans requirements.txt
     - Interface graphique K-SIM
   * - Sphinx
     - À préciser dans requirements.txt
     - Génération de la documentation
   * - Visual Studio Code
     - À compléter
     - Environnement de développement
   * - Git
     - À compléter
     - Gestion des versions du projet

Les versions doivent être relevées sur l'environnement réellement
utilisé afin de garantir la reproductibilité des calculs.

Structure des fichiers nécessaires
----------------------------------

La reproduction complète nécessite les fichiers de simulation,
les modules Python, les données d'entrée et les fichiers de documentation.

Une organisation indicative du projet est présentée ci-dessous :

.. code-block:: text

 K2SO4_Project/
├── DWSIM/
│   ├── simulation_K2SO4.dwxmz
│   └── rapports_simulation/
├── Python/
│   ├── README.md
│   ├── data/
│   │   └── Resultats_Simulation_DWSIM_K2SO4.xlsx
│   ├── pyproject.toml
│   ├── requirements.txt
│   ├── scripts/
│   │   └── run_simulation.py
│   ├── src/
│   │   └── k2so4/
│   └── tests/
│       ├── test_application.py
│       ├── test_crystallization.py
│       ├── test_mass_balance.py
│       └── test_stoichiometry.py
├── GUI/
│   ├── app.py
│   ├── engine.py
│   ├── schema.py
│   └── style.css
├── Resultats/
│   ├── comparaison.csv
│   ├── resultats_python.csv
│   └── resultats_dwsim.csv
└── docs/
    ├── conf.py
    ├── index.rst
    ├── context.rst
    ├── procede.rst
    ├── thermodynamique.rst
    ├── methodologie.rst
    ├── dwsim.rst
    ├── python.rst
    ├── gui.rst
    ├── resultat.rst
    ├── optimisation.rst
    ├── conclusion.rst
    ├── reproductibilite.rst
    ├── references.rst
    └── _static/

Cette arborescence représente l'organisation logique des ressources.
Les noms des fichiers doivent être adaptés à la version finale
du dépôt Git.

Paramètres de calcul
--------------------

La base de calcul retenue est de 100 kg/h de schoénite.

Les principaux paramètres du cas de référence sont présentés
dans le tableau suivant.

.. list-table:: Paramètres opératoires
   :header-rows: 1
   :widths: 30 20 20 30

   * - Paramètre
     - Valeur
     - Unité
     - Statut
   * - Débit de schoénite
     - 100
     - kg/h
     - Base de calcul
   * - Débit de KCl
     - 37,0
     - kg/h
     - Proche de la stœchiométrie
   * - Eau d'appoint
     - 44,1
     - kg/h
     - Scénario nominal
   * - Eau d'appoint
     - 150
     - kg/h
     - Scénario complémentaire
   * - Température
     - 25
     - °C
     - Condition de référence
   * - Taux de recyclage
     - 50
     - %
     - Hypothèse de simulation

Les paramètres doivent être renseignés dans les mêmes unités
dans les deux environnements de calcul.

Scénarios étudiés
-----------------

Les scénarios suivants sont utilisés pour analyser le comportement
du procédé.

**Scénario nominal**

* Schoénite : 100 kg/h.
* KCl : environ 37,0 kg/h.
* Eau d'appoint : 44,1 kg/h.
* Température : 25 °C.
* Recyclage : 50 %.

Ce scénario sert de référence pour l'étude initiale.

**Scénario avec augmentation de l'eau**

* Schoénite : 100 kg/h.
* KCl : environ 37,0 kg/h.
* Eau d'appoint : environ 150 kg/h.
* Température : 25 °C, si maintenue dans le calcul.
* Recyclage : 50 %, si maintenu dans le calcul.

Ce scénario permet d'étudier l'influence de l'eau sur la dissolution
de la schoénite, la récupération du K₂SO₄ et la pureté du produit.

Les autres paramètres doivent rester constants pour isoler
l'influence du débit d'eau.

Procédure de reproduction
-------------------------

Étape 1 : simulation sous DWSIM
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Ouvrir le fichier de simulation DWSIM fourni dans le dossier
   ``DWSIM/``.
2. Vérifier les composants chimiques et les propriétés utilisées.
3. Vérifier les débits d'alimentation de schoénite, de KCl et d'eau.
4. Vérifier les paramètres du réacteur, du séparateur et du recyclage.
5. Exécuter la simulation.
6. Vérifier la convergence du flowsheet.
7. Relever les débits et les compositions des courants.
8. Enregistrer le rapport de simulation et les résultats obtenus.

Les résultats doivent être conservés avec les unités et les conditions
opératoires correspondantes.

Étape 2 : exécution du modèle Python
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Depuis le répertoire principal du projet, créer un environnement
virtuel :

.. code-block:: powershell

   python -m venv .venv
   .venv\Scripts\activate

Installer les dépendances nécessaires :

.. code-block:: powershell

   python -m pip install -r requirements.txt

Vérifier que les fichiers de données et les modules nécessaires
sont présents.

Exécuter ensuite le script principal du modèle Python :

.. code-block:: powershell

   python Python/nom_du_script_principal.py

Le nom de la commande doit être remplacé par celui du véritable
script d'exécution du projet.

Vérifier les messages affichés, la convergence des calculs
et la cohérence des bilans matière.

Étape 3 : génération et sauvegarde des résultats
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Les résultats obtenus doivent être enregistrés dans le dossier
``Resultats/``.

Les fichiers doivent notamment contenir :

* les débits des courants ;
* les quantités de K₂SO₄ récupérées ;
* les fractions massiques et les puretés ;
* les taux de conversion et de récupération ;
* les paramètres opératoires utilisés ;
* les écarts entre DWSIM et Python.

Le fichier ``comparaison.csv`` est ensuite utilisé pour présenter
les indicateurs comparatifs dans la documentation.

Il est recommandé de conserver un fichier distinct pour chaque
scénario afin de ne pas mélanger les résultats.

Étape 4 : lancement de l'interface graphique
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

L'interface graphique K-SIM est développée avec Streamlit.

Depuis le répertoire principal du projet, exécuter :

.. code-block:: powershell

   streamlit run GUI/app.py

L'application s'ouvre dans le navigateur à l'adresse locale
indiquée dans le terminal.

L'utilisateur peut ensuite :

* renseigner les paramètres opératoires ;
* lancer les calculs disponibles dans l'interface ;
* consulter les indicateurs de performance ;
* visualiser les tableaux et graphiques ;
* exporter les résultats lorsque cette fonctionnalité est disponible.

Étape 5 : génération de la documentation Sphinx
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Installer les dépendances de documentation :

.. code-block:: powershell

   python -m pip install sphinx furo

Se placer dans le dossier contenant ``conf.py`` et les fichiers
``.rst``, puis exécuter :

.. code-block:: powershell

   python -m sphinx -b html . _build/html

La documentation HTML générée est disponible dans :

.. code-block:: text

   _build/html/index.html

Ouvrir ce fichier dans un navigateur pour consulter la documentation.

Vérification de la reproductibilité
-----------------------------------

Afin de vérifier la reproductibilité de l'étude, les points suivants
doivent être contrôlés :

* les mêmes fichiers de simulation et les mêmes paramètres d'entrée
  sont utilisés ;
* les unités des débits et des températures sont cohérentes ;
* les bilans matière des éléments K, Mg, Cl et S sont vérifiés ;
* les calculs Python convergent ;
* les résultats DWSIM sont enregistrés avec leurs conditions
  opératoires ;
* les fichiers CSV correspondent aux résultats effectivement calculés ;
* les graphiques et tableaux de la documentation sont cohérents
  avec les fichiers de résultats.

La reproduction doit être réalisée à partir d'une même version
du projet afin d'éviter les différences liées aux modifications
du code ou des fichiers de données.

Auteurs et répartition du travail
---------------------------------

Le projet a été réalisé par les membres du groupe dans le cadre
du module consacré à l'évaporation et à la cristallisation.

La répartition des tâches est présentée ci-dessous.

.. list-table:: Répartition du travail
   :header-rows: 1
   :widths: 25 45 30

   * - Membre
     - Tâches réalisées
     - Livrables
   * - À compléter
     - Étude bibliographique et description du procédé
     - Documentation scientifique
   * - À compléter
     - Modélisation et simulation sous DWSIM
     - Fichier de simulation et résultats
   * - À compléter
     - Modélisation thermodynamique sous Python
     - Scripts et résultats numériques
   * - À compléter
     - Développement de l'interface graphique
     - Application K-SIM
   * - À compléter
     - Comparaison, analyse et documentation
     - Documentation Sphinx

Les noms et les responsabilités doivent être adaptés à la
contribution réelle de chaque membre.

Version du projet et traçabilité
--------------------------------

Les résultats présentés dans cette documentation doivent être
associés à une version précise du projet.

Dépôt Git :

.. code-block:: text

   URL : https://github.com/HAFSAMESSAOUDI/EC-2026-G03-Sulfate-Potassium

Informations de version :

* Branche : à compléter.
* Tag : à compléter.
* Commit : à compléter.
* Date de référence : à compléter.

Pour identifier le commit utilisé, exécuter depuis le répertoire
principal du dépôt :

.. code-block:: powershell

   git rev-parse HEAD

Pour afficher les derniers commits :

.. code-block:: powershell

   git log -5 --oneline

Pour afficher les tags existants :

.. code-block:: powershell

   git tag

Les résultats, les scripts et la documentation doivent être
synchronisés avec le commit indiqué. Toute modification ultérieure
des fichiers de calcul doit être identifiée par un nouveau commit.

Limites de reproduction
-----------------------

La reproduction complète dépend de la disponibilité des fichiers
de simulation, des scripts Python, des bases de données
thermodynamiques et des fichiers de résultats.

Une reproduction exacte peut être limitée par :

* les différences de versions entre les logiciels ;
* les différences de bibliothèques Python ;
* la disponibilité et la version de PHREEQC et de sa base Pitzer ;
* les paramètres thermodynamiques utilisés ;
* les différences de configuration des solveurs ;
* les fichiers de résultats qui ne sont pas automatiquement
  générés par les scripts.

Pour garantir une meilleure traçabilité, il est recommandé
de conserver les fichiers d'entrée, les résultats numériques,
les versions logicielles et le commit Git correspondant
à chaque version de l'étude.

