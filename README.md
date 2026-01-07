# Mise en œuvre d'une infrastructure cloud de supervision centralisée sous AWS

## Description

Ce dépôt contient le rapport et les fichiers associés pour le projet "Mise en œuvre d'une infrastructure cloud de supervision centralisée sous AWS" — déploiement de Zabbix conteneurisé pour la supervision d'un parc hybride (Linux & Windows).

## Contenu du dépôt

- `compte rendu final.pdf` : Rapport final (PDF).
- `compte-rendu-exam.docx` : Rapport au format Word.
- `extract_pdf.py` : Script Python pour extraire le texte du PDF et générer `compte_rendu_final.txt`.
- `compte_rendu_final.txt` : (Généré) texte extrait du PDF.
- `images/` : Images et schémas inclus dans le rapport.

## Prérequis

- Python 3.8+
- Module Python `pypdf`

## Installation rapide

Ouvrez un terminal depuis la racine du dépôt et installez `pypdf` :

```bash
python -m pip install --upgrade pip
python -m pip install pypdf
```

## Utilisation

1. Vérifiez que `compte rendu final.pdf` est présent à la racine du dépôt (ou dans un sous-dossier).
2. Lancez le script d'extraction :

```bash
python Mise-en-uvre-d-une-infrastructure-cloud-de-supervision-centralis-e-sous-AWS-/extract_pdf.py
```

3. Le script créera `compte_rendu_final.txt` dans le même dossier que le script. Ouvrez ce fichier pour lire le texte extrait.

## Remarques

- Le script détecte automatiquement le premier fichier PDF trouvé dans l'arborescence du workspace et tente de choisir un fichier dont le nom contient "compte" ou "final". Si plusieurs PDFs existent, vérifiez que le bon fichier est présent.
- Si l'extraction ne donne pas un texte parfaitement mis en forme (sauts de ligne, numérotation, figures), vous pouvez nettoyer `compte_rendu_final.txt` manuellement ou me demander d'ajouter un script de post-traitement.

## Auteur

Réalisé par : (à compléter)

## Licence

À préciser.

---

Besoin d'un nettoyage automatique du texte extrait ou d'un `requirements.txt` ? Dites-moi et je l'ajoute.
