# Générateur de sites web statiques

 

---

## Description du projet  
Outil en ligne de commande qui génère un site web statique complet à partir de fichiers Markdown situés dans un répertoire d’entrée. Chaque page HTML générée contient un menu de navigation.

---

## Fonctionnalités

### Noyau minimal

1. **Lecture des fichiers Markdown**  
   Parcourir et lire tous les fichiers `.md` depuis un dossier source.

2. **Conversion Markdown → HTML**  
   Convertir le contenu Markdown de chaque fichier en HTML.

3. **Assemblage d’une page HTML complète**  
   Produire une page HTML valide (associer chaque page avec un menu de navigation).

4. **Écriture des fichiers HTML dans le répertoire de sortie**  
   Créer un fichier `.html` pour chaque `.md`, avec le même nom (sans extension), dans un répertoire de sortie.

5. **Génération du menu de navigation**  
   Créer une liste HTML avec un lien vers chaque page générée.  
   Les libellés sont dérivés du nom de fichier.

6. **Ajout de styles CSS personnalisables**  
   Créer un fichier CSS (contenant toutes les personnalisations) et l’ajouter dans chaque page HTML.

---

### Fonctionnalités supplémentaires

7. **Support des sous-dossiers hiérarchiques**  
   Conserver la même structure dans le répertoire HTML et dans le menu de navigation.

8. **Support des extensions Markdown avancées**  
   Ajout éventuel de tableaux, images, etc.

---

## Bibliothèques utilisées 

Les bibliothèques externes ajoutées au projet sont :
- **Jinja2** : moteur de templates utilisé pour la génération de fichiers HTML basés sur des templates.
- **Markdown** : utilisé pour la conversion et le traitement de fichiers Markdown.

> Autres modules utilisés (`os`, `sys`, `pathlib`, `shutil`, etc.) qui font partie de la bibliothèque standard Python.

---

## Structure du projet 

- Le dossier `src` contient plusieurs fichiers `.py` qui regroupent le code et les fonctions nécessaires à chaque fonctionnalité (une fonctionnalité → un fichier Python), ainsi qu’un fichier `main.py` qui représente le point d’entrée du programme.
- `dossier` : dossier par défaut contenant les fichiers Markdown.
- `build` : dossier par défaut contenant le résultat de la conversion Markdown → HTML.
- `test` : contient les scripts de test des fonctionnalités avec **pytest** lors du développement de l’outil.
- `templates` : contient les templates HTML et CSS utilisés par Jinja2.
- `groupe.csv` : contient les membres du groupe.
- `LICENSE` : licence du projet.
- `README.md` : documentation du projet.

---

## Fonctionnement du projet

Le programme est lancé exclusivement via le fichier `main.py`.  
Il peut recevoir en paramètres un répertoire source contenant les fichiers Markdown
et un répertoire de sortie destiné à recevoir le site généré.
En l’absence de paramètres, des répertoires par défaut sont utilisés.

Le fonctionnement global du projet se déroule selon les étapes suivantes :

### 1. Lecture des fichiers Markdown
Le programme parcourt récursivement le répertoire source afin de détecter
et lire l’ensemble des fichiers ayant l’extension `.md`.

### 2. Conversion du Markdown vers le HTML
Le contenu de chaque fichier Markdown est converti en HTML.
À cette étape, seules les structures prises en charge par le langage Markdown
(titres, paragraphes, listes, liens, etc.) sont transformées.

Les éléments ne faisant pas partie du standard Markdown, tels que :
- l’entête de type *front matter* (`--- ... ---`)
- les fichiers multimédias (images, vidéos)

ne sont pas traités directement lors de cette conversion.

### 3. Génération des pages HTML
À partir du contenu converti, les pages HTML complètes sont générées.
Cette étape inclut l’assemblage de la structure HTML globale
(en-tête, menu de navigation, contenu principal).

Le menu de navigation est construit dynamiquement et conserve
la structure exacte de l’arborescence du répertoire source.

### 4. Copie des assets (images)
Avant l’écriture finale des pages HTML, le programme copie les fichiers images
depuis le répertoire source vers le répertoire de sortie,
en conservant la même arborescence.

Cette étape est nécessaire car les fichiers Markdown ne contiennent
que des références aux images, sans inclure les fichiers eux-mêmes.

### 5. Écriture des fichiers HTML
Enfin, les pages HTML générées sont écrites dans le répertoire de sortie.
Chaque page peut ainsi accéder correctement aux ressources associées
(feuilles de style, images), garantissant un affichage fonctionnel
du site web statique.

### Remarque
La gestion des images est volontairement séparée de la conversion Markdown,
afin de respecter la philosophie du langage Markdown et de faciliter
l’extension future du projet (ajout de vidéos ou d’autres types d’assets).



## Limitations 

- Notre groupe n’est pas parvenu à conserver la même hiérarchie de dossiers dans le répertoire de sortie, alors que cela fonctionnait correctement pour le menu.  
  Le problème provenait d’une connaissance limitée du HTML : nous n’avions pas anticipé que les hyperliens ne seraient plus relatifs lors du passage dans un sous-dossier.  
  Une implémentation pour résoudre ce problème est possible, mais nous avons découvert cette contrainte tardivement, après avoir finalisé une grande partie du projet.  
  Le problème est apparu lors du parcours des fichiers Markdown, car nous n’avions enregistré que les noms et le contenu de ces fichiers.

