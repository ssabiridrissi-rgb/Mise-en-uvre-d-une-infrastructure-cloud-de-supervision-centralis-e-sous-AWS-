# 📡 Supervision cloud centralisée sur AWS avec Zabbix

**Déploiement d'un serveur Zabbix conteneurisé sur AWS pour superviser en temps réel un parc hybride Linux & Windows.**

![AWS](https://img.shields.io/badge/AWS-EC2_·_VPC-FF9900?logo=amazonwebservices&logoColor=white)
![Docker](https://img.shields.io/badge/Docker_Compose-2496ED?logo=docker&logoColor=white)
![Zabbix](https://img.shields.io/badge/Zabbix-Server_·_Agent-D40000?logo=zabbix&logoColor=white)
![Ubuntu](https://img.shields.io/badge/Ubuntu-22.04-E95420?logo=ubuntu&logoColor=white)
![Windows](https://img.shields.io/badge/Windows_Server-2022-0078D6?logo=windows&logoColor=white)

Projet final du module **Ingénierie des infrastructures cloud**, Génie informatique (2025/2026), encadré par Pr. Azeddine Khiat.

📄 **Rapport complet :** [docs/rapport-aws-zabbix.pdf](docs/rapport-aws-zabbix.pdf)

---

## 🎯 Objectifs

- Concevoir une infrastructure réseau isolée sur **AWS** (VPC, sous-réseau public, routage, groupes de sécurité)
- Déployer **Zabbix** (serveur, interface web, base de données) avec **Docker Compose**
- Superviser des clients **Linux** et **Windows** grâce à l'agent Zabbix
- Centraliser la surveillance du CPU, de la RAM et de la disponibilité dans une interface unique

## 🏗️ Architecture

```
                         Internet
                            │
                   ┌────────┴────────┐
                   │ Internet Gateway│
                   └────────┬────────┘
┌───────────────── VPC 10.0.0.0/16 ─────────────────────────────────┐
│  ┌──────────── Sous-réseau public 10.0.1.0/24 ─────────────────┐  │
│  │                                                             │  │
│  │   ┌──────────────────────────┐            ┌──────────────┐ │  │
│  │   │ Zabbix Server (t3.large) │── 10050 ──▶│ Client Linux │ │  │
│  │   │ Ubuntu 22.04 · Docker    │◀── 10051 ──│ (t3.medium)  │ │  │
│  │   │ zabbix-server · web · db │            └──────────────┘ │  │
│  │   │                          │            ┌──────────────┐ │  │
│  │   │                          │── 10050 ──▶│Client Windows│ │  │
│  │   │                          │◀── 10051 ──│ (t3.large)   │ │  │
│  │   └──────────────────────────┘            └──────────────┘ │  │
│  └─────────────────────────────────────────────────────────────┘  │
└───────────────────────────────────────────────────────────────────┘
```

| Ressource | Configuration |
|---|---|
| VPC | `10.0.0.0/16`, une zone de disponibilité |
| Sous-réseau public | `10.0.1.0/24` + table de routage `0.0.0.0/0 → IGW` |
| SG serveur | SSH (22) depuis mon IP · Web Zabbix · TCP 10051 (agents → serveur) |
| SG clients | TCP 10050 (serveur → agents) · SSH (22) · RDP (3389) |
| Zabbix Server | Ubuntu 22.04, t3.large : conteneurs `zabbix-db`, `zabbix-server`, `zabbix-web` |
| Client Linux | Ubuntu 22.04, t3.medium : `zabbix-agent` |
| Client Windows | Windows Server 2022, t3.large : agent Zabbix Windows |

## 🚀 Étapes de déploiement

1. **Réseau** : création du VPC, du sous-réseau public, de l'Internet Gateway et de la table de routage
2. **Sécurité** : un groupe de sécurité pour le serveur, un pour les clients
3. **Instances EC2** : serveur Zabbix, client Linux, client Windows
4. **Serveur** : installation de Docker et Docker Compose, puis `docker-compose up -d`
5. **Agents** : installation et configuration (`Server`, `ServerActive`, `Hostname`) dans `zabbix_agentd.conf`
6. **Supervision** : déclaration des hôtes dans l'interface web, vérification du statut et des graphiques

## 📸 Aperçu

| Schéma du VPC | Conteneurs Zabbix |
|---|---|
| ![Schéma VPC](images/shema%20vpc3.png) | ![Lancement des conteneurs](images/lancement%20des%20conteneurs%2016.png) |

| Clients supervisés | Charge CPU / RAM |
|---|---|
| ![Statuts verts](images/statuts%20verts%20des%20deux%20clients18.png) | ![Graphique](images/Graphique%20de%20charge%20CPU%20ou%20RAM%20d'un%20client.19.png) |

<details>
<summary>Toutes les étapes en images</summary>

| Étape | Capture |
|---|---|
| Création du VPC | ![](images/creation%20vpc2.png) |
| Configuration du sous-réseau | ![](images/configu_subnet4.png) |
| Création des sous-réseaux | ![](images/creation%20sous%20reseaux5.png) |
| Table de routage | ![](images/creation%20de%20%20la%20table%20de%20routage6.png) |
| Route vers Internet | ![](images/ajouter%20la%20route%20vers%20internet7.png) |
| Sous-réseau public + IGW | ![](images/Subnet%20public%20configur%C3%A9%20avec%20Route%20Table%20et%20IGW8.png) |
| Groupe de sécurité serveur | ![](images/security%20group%2010.png) |
| Groupe de sécurité clients | ![](images/security%20groupe%20linux%20et%20wind%2011.png) |
| Instance serveur Zabbix | ![](images/vreation%20de%20zabbix%20server.png) |
| Instance Linux | ![](images/creation%20instance%20linux%2012.png) |
| Instance Windows | ![](images/creation%20d'instance%20windows13.png) |
| Installation de Docker | ![](images/installation%20du%20docker%2014.png) |
| Installation de Docker Compose | ![](images/install%20docker%20compos%2015.png) |
| Configuration de l'agent | ![](images/zabbix_agentd.conf.17.png) |
| Connexion à Zabbix | ![](images/login%20Zabbix.png) |
| Interface Zabbix | ![](images/interface%20Zabbix.png) |

</details>

## 📁 Contenu du dépôt

```
├── docs/
│   ├── rapport-aws-zabbix.pdf    # Rapport complet
│   └── rapport-aws-zabbix.docx
└── images/                       # Captures de chaque étape
```

---

👤 **Saad Sabir Idrissi** — Élève ingénieur Data & IA · [Portfolio](https://saad-sabir-idrissi.vercel.app) · [LinkedIn](https://www.linkedin.com/in/saad-sabir-idrissi)
