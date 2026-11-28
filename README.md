# NovaTel — Refonte du parcours de réclamations clients

> **Cas d'étude académique AMOA — contexte fictif.**
> NovaTel est un opérateur télécom imaginaire. Les chiffres sont des hypothèses de travail et des objectifs cibles, pas des résultats de production.

Dossier de conception AMOA de 15 pages, accompagné de ses artefacts : processus BPMN 2.0, backlog de 18 user stories, 5 maquettes, plan de recette UAT, analyse des risques et plan de conduite du changement.

**Auteur :** Zakaria Ezzaami — élève ingénieur INPT, Innovation & AMOA.
**Version :** 1.0 — novembre 2026.

---

## Le problème

NovaTel reçoit environ **1 200 réclamations par jour** via quatre canaux (agence, téléphone, email, réseaux sociaux). Les demandes sont traitées dans des outils séparés, parfois sans ticket. Le client répète son problème, l'agent reconstruit le contexte et le superviseur pilote sous Excel.

| Indicateur (hypothèse) | Valeur de départ | Cible |
|---|---:|---:|
| Recontacts à 7 jours | 35 % | ≤ 24,5 % |
| Respect des SLA | 62 % | ≥ 90 % |
| CSAT | 3,1 / 5 | ≥ 4,0 / 5 |
| AHT | 12 min | ≤ 9 min 36 |

**Problème central :** absence de vision unique du client et de sa réclamation, et absence de pilotage fiable des délais et de la qualité.

---

## Ce que contient le dossier

| Livrable | Contenu | Fichier |
|---|---|---|
| Dossier PDF | 15 pages : cadrage, KPI, périmètre, RACI, AS-IS, TO-BE, backlog, règles, maquettes, UAT, changement, planning, bilan | [`portfolio_amoa_novatel.pdf`](portfolio_amoa_novatel.pdf) |
| Dossier web | Version HTML imprimable du dossier | [`index.html`](index.html) |
| BPMN | Processus AS-IS et TO-BE, XML BPMN 2.0 + exports SVG | [`bpmn/`](bpmn/) |
| Backlog | 18 user stories, MoSCoW, points, critères d'acceptation | [`data/backlog.csv`](data/backlog.csv) |
| Recette | 14 scénarios UAT et résultats attendus | [`data/uat.csv`](data/uat.csv) |
| KPI | Baseline, cibles, formules, propriétaires | [`data/kpi.csv`](data/kpi.csv) |
| Maquettes | 5 écrans HTML basse fidélité + galerie | [`wireframes/index.html`](wireframes/index.html) |
| Visualiseur BPMN | Lecture interactive des fichiers BPMN (bpmn-js) | [`bpmn/viewer.html`](bpmn/viewer.html) |
| Méthode | Démarche, outils, choix et limites | [`docs/methodologie.md`](docs/methodologie.md) |
| Recette détaillée | Cadre UAT, scénarios, anomalies, critères de sortie | [`docs/recette_uat.md`](docs/recette_uat.md) |
| Bilan | Compétences démontrées, limites, suite | [`docs/bilan_limites.md`](docs/bilan_limites.md) |

---

## Aperçu

### File d'attente agent

![File d'attente agent](screenshots/wireframe_file_attente.png)

### Fiche ticket et vision 360

![Fiche ticket](screenshots/wireframe_fiche_ticket.png)

### Dashboard superviseur

![Dashboard superviseur](screenshots/wireframe_dashboard.png)

### Processus TO-BE

![Processus TO-BE](bpmn/exports/to_be.svg)

---

## Structure du dépôt

```text
novatel_amoa/
├── index.html                     # dossier 15 pages (HTML/CSS)
├── portfolio_amoa_novatel.pdf     # version PDF
├── assets/
│   └── styles.css                 # mise en page A4 et impression
├── bpmn/
│   ├── as_is.bpmn                 # BPMN 2.0 AS-IS
│   ├── to_be.bpmn                 # BPMN 2.0 TO-BE
│   ├── exports/                   # SVG pour le dossier
│   ├── generate_diagrams.py       # génération des SVG
│   ├── generate_bpmn.py           # génération des XML BPMN
│   └── viewer.html                # visualiseur bpmn-js
├── data/
│   ├── backlog.csv
│   ├── uat.csv
│   └── kpi.csv
├── docs/
│   ├── methodologie.md
│   ├── recette_uat.md
│   └── bilan_limites.md
├── screenshots/                   # captures des maquettes et du PDF
└── wireframes/                    # 5 maquettes HTML + galerie
```

---

## Consulter le dossier

### Version PDF

Ouvrir [`portfolio_amoa_novatel.pdf`](portfolio_amoa_novatel.pdf). Le PDF est au format A4 et contient 15 pages.

### Version web

Ouvrir [`index.html`](index.html) dans un navigateur. Le dossier utilise une mise en page A4 fixe, pensée pour l'impression et la lecture à l'écran.

### Maquettes

Ouvrir [`wireframes/index.html`](wireframes/index.html) pour la galerie, puis chaque écran. Les maquettes sont statiques ; quelques interactions légères (toast, sélection de ligne, étoiles CSAT) sont simulées.

### BPMN

- Les fichiers XML sont dans [`bpmn/as_is.bpmn`](bpmn/as_is.bpmn) et [`bpmn/to_be.bpmn`](bpmn/to_be.bpmn).
- Le visualiseur [`bpmn/viewer.html`](bpmn/viewer.html) utilise bpmn-js via CDN : il faut un serveur local et une connexion Internet.

```powershell
# Depuis le dossier novatel_amoa
python -m http.server 8000
# Puis ouvrir http://localhost:8000/bpmn/viewer.html
```

---

## Regénérer les artefacts

Prérequis : Python 3, Microsoft Edge (mode headless) et, pour le CV, MiKTeX.

```powershell
# Diagrammes SVG
python bpmn/generate_diagrams.py

# Fichiers BPMN 2.0
python bpmn/generate_bpmn.py

# PDF du dossier (Edge headless)
$url = ([System.Uri]::new((Resolve-Path index.html))).AbsoluteUri
& "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" `
  --headless=new --disable-gpu --no-pdf-header-footer `
  --print-to-pdf="$PWD\portfolio_amoa_novatel.pdf" `
  --virtual-time-budget=8000 `
  $url
```

Les captures des maquettes se régénèrent avec Edge headless en ouvrant chaque page de `wireframes/` et en utilisant `--screenshot`.

---

## Limites

- Projet **non déployé** : aucun résultat de production n'est revendiqué.
- Les chiffres de départ et les cibles sont des **hypothèses de cadrage**, à confirmer par une mesure de baseline.
- Pas de chiffrage budgétaire détaillé ni d'engagement contractuel.
- Maquettes basse fidélité : elles valident le parcours et les règles, pas le design final.
- Le dossier est un exercice académique ; il ne remplace pas une mission AMOA réelle.

---

## Auteur

**Zakaria Ezzaami**
Élève ingénieur INPT — Innovation & AMOA
[github.com/ezzaamizilla](https://github.com/ezzaamizilla) · [LinkedIn](https://www.linkedin.com/in/zakaria-ezzaami) · [zakariaezzaami337@gmail.com](mailto:zakariaezzaami337@gmail.com)

---

*Cas d'étude académique — NovaTel est une entreprise fictive. Toute ressemblance avec un opérateur réel serait fortuite.*
