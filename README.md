# Mise en œuvre d'une infrastructure cloud de supervision centralisée sous AWS

## Description

Ce dépôt contient le rapport et les fichiers associés pour le projet "Mise en œuvre d'une infrastructure cloud de supervision centralisée sous AWS" — déploiement de Zabbix conteneurisé pour la supervision d'un parc hybride (Linux & Windows).

## Contenu du dépôt

- `compte rendu final.pdf` : Rapport final (PDF).
- `compte-rendu-exam.docx` : Rapport au format Word.
- `extract_pdf.py` : Script Python pour extraire le texte du PDF et générer `compte_rendu_final.txt`.
- `compte_rendu_final.txt` : (Généré) texte extrait du PDF.
- `images/` : Images et schémas inclus dans le rapport.

### Ressources visuelles (Images)

Les images suivantes documentent l'infrastructure AWS et le déploiement de Zabbix :

#### Infrastructure VPC

Cette section illustre la mise en place de l'infrastructure réseau de base sur AWS :

- ![VPC Schema](images/shema%20vpc3.png) - **Schéma VPC** : Vue d'ensemble de l'architecture VPC avec tous ses composants et interconnexions.
- ![Creation VPC](images/creation%20vpc2.png) - **Création du VPC** : Étapes de création du Virtual Private Cloud (VPC) qui isolera toute l'infrastructure.
- ![Subnets Creation](images/creation%20sous%20reseaux5.png) - **Création des sous-réseaux** : Division du VPC en sous-réseaux publics et privés pour segmenter les ressources.
- ![Subnet Public Configuration](images/Subnet%20public%20configuré%20avec%20Route%20Table%20et%20IGW8.png) - **Configuration du subnet public** : Configuration du sous-réseau public avec la table de routage et l'Internet Gateway (IGW).

#### Routage réseau

Configuration du système de routage pour permettre la communication interne et externe :

- ![Route Table Creation](images/creation%20de%20%20la%20table%20de%20routage6.png) - **Table de routage** : Création de la table de routage définissant les règles de transit des paquets.
- ![Internet Route](images/ajouter%20la%20route%20vers%20internet7.png) - **Route Internet** : Ajout de la route par défaut vers Internet via l'Internet Gateway.

#### Groupes de sécurité

Gestion des pare-feu au niveau des instances pour contrôler le trafic entrant/sortant :

- ![Security Group](images/security%20group%2010.png) - **Groupe de sécurité** : Configuration des règles de sécurité pour filtrer le trafic.
- ![Security Groups Linux & Windows](images/security%20groupe%20linux%20et%20wind%2011.png) - **Groupes pour Linux & Windows** : Règles spécifiques adaptées aux instances Linux et Windows.

#### Instances EC2

Déploiement des machines virtuelles sur lesquelles s'exécutera Zabbix :

- ![Linux Instance Creation](images/creation%20instance%20linux%2012.png) - **Création instance Linux** : Lancement de l'instance EC2 Linux qui hébergera le serveur Zabbix et les conteneurs Docker.
- ![Windows Instance Creation](images/creation%20d%27instance%20windows13.png) - **Création instance Windows** : Lancement de l'instance EC2 Windows en tant que client à superviser.

#### Déploiement Docker

Containerisation et orchestration de l'application Zabbix :

- ![Docker Installation](images/installation%20du%20docker%2014.png) - **Installation Docker** : Processus d'installation de Docker sur l'instance Linux.
- ![Docker Compose Installation](images/install%20docker%20compos%2015.png) - **Installation Docker Compose** : Installation de Docker Compose pour gérer les conteneurs multi-services.
- ![Container Launch](images/lancement%20des%20conteneurs%2016.png) - **Lancement des conteneurs** : Démarrage des conteneurs Zabbix Server et Frontend.

#### Configuration Zabbix

Mise en place et configuration du système de supervision :

- ![Zabbix Server Creation](images/vreation%20de%20zabbix%20server.png) - **Création du serveur Zabbix** : Configuration initiale du serveur Zabbix dans le conteneur.
- ![Zabbix Agent Config](images/zabbix_agentd.conf.17.png) - **Configuration de l'agent Zabbix** : Configuration du fichier `zabbix_agentd.conf` pour la communication avec le serveur.
- ![Client Status](images/statuts%20verts%20des%20deux%20clients18.png) - **Statut des clients** : Vérification que les deux clients (Linux et Windows) sont connectés et opérationnels (statut vert).

#### Monitoring Zabbix

Interface et visualisation des données de supervision :

- ![CPU/RAM Load Graph](images/Graphique%20de%20charge%20CPU%20ou%20RAM%20d%27un%20client.19.png) - **Graphique CPU/RAM** : Visualisation en temps réel de la charge CPU et de la mémoire RAM d'un client supervisé.
- ![Zabbix Interface](images/interface%20Zabbix.png) - **Interface Zabbix** : Vue générale du tableau de bord Zabbix avec les différents widgets de supervision.
- ![Zabbix Login](images/login%20Zabbix.png) - **Page de connexion Zabbix** : Interface d'authentification pour accéder au système de monitoring.

#### Configuration locale

- ![Location](images/endroit1.png) - **Localisation** : Documentation du site ou de l'environnement physique du déploiement.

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
