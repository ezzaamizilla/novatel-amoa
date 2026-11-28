# Méthodologie du cas d'étude

> Cas d'étude académique — contexte fictif. Les chiffres sont des hypothèses et des cibles, pas des résultats.

## 1. Objectif

Construire un dossier AMOA complet et défendable en entretien, sur un domaine hors FMCG : la refonte du parcours de réclamations clients d'un opérateur télécom fictif, NovaTel.

Le dossier ne cherche pas à démontrer une maîtrise technique du développement. Il démontre la capacité à :

- cadrer un problème métier et un périmètre ;
- modéliser un processus existant et cible ;
- traduire des besoins en user stories, règles et critères d'acceptation ;
- prioriser et planifier ;
- préparer la recette et l'adoption.

## 2. Démarche en six étapes

### Étape 1 — Cadrage

- Formuler le problème central : absence de vision unique et de pilotage fiable.
- Définir le périmètre : réclamations B2C, quatre canaux, cycle complet.
- Exclure explicitement : B2B, contentieux, fraude, remplacement du CRM, chatbot.
- Poser les hypothèses de volume et de performance, à confirmer par une baseline.

**Livrables :** note de cadrage, tableau de bord des objectifs, RACI.

### Étape 2 — AS-IS

- Décrire le parcours réel, y compris ses variantes conditionnelles (« parfois »).
- Identifier les points de friction et les ruptures : identité, traitement, pilotage.
- Chiffrer les ordres de grandeur : 420 recontacts/jour, 84 h de traitement répété.

**Livrable :** BPMN AS-IS + tableau des frictions.

### Étape 3 — TO-BE

- Concevoir un parcours cible autour du ticket unique, de la vision 360 et du SLA.
- Conserver les systèmes existants (CRM, facturation, réseau) et les intégrer.
- Définir les règles de priorité, de routage, d'escalade et de réouverture.

**Livrable :** BPMN TO-BE + tableau des gains attendus.

### Étape 4 — Spécification

- Découper le besoin en 18 user stories, estimées et priorisées en MoSCoW.
- Rédiger les critères d'acceptation des user stories Must.
- Définir les exigences non fonctionnelles et leurs critères de vérification.
- Fixer la Definition of Ready et la Definition of Done.

**Livrables :** backlog CSV, règles de gestion, NFR.

### Étape 5 — Prototypage

- Produire cinq maquettes basse fidélité : file d'attente, fiche ticket, création guidée, dashboard, portail client.
- Relier chaque écran à des user stories et à des scénarios UAT.
- Valider la hiérarchie de l'information et les règles visibles (priorité, SLA, doublons).

**Livrable :** maquettes HTML + captures.

### Étape 6 — Recette et changement

- Construire 14 scénarios UAT avec critères d'entrée et de sortie.
- Définir la gestion des anomalies S1 à S4.
- Préparer l'adoption avec ADKAR, un plan de formation et des KPI d'adoption.
- Macro-planifier 16 semaines et identifier le chemin critique.

**Livrables :** plan UAT, plan de conduite du changement, planning et registre des risques.

## 3. Choix méthodologiques

| Choix | Raison |
|---|---|
| **BPMN 2.0** | Langage lisible par le métier et l'IT, vérifiable dans un outil standard. |
| **MoSCoW** | Arbitrage simple et explicite entre MVP et releases ultérieures. |
| **Impact × urgence** | Priorisation objective, reproductible et acceptable par les agents. |
| **SLA par catégorie** | Délais différenciés selon la criticité métier. |
| **ADKAR** | Cadre structuré pour traiter les résistances, pas seulement la formation. |
| **Maquettes basse fidélité** | Valider les parcours et les règles avant d'investir dans le design. |

## 4. Outils et reproductibilité

- **HTML/CSS** pour le dossier et les maquettes, avec une mise en page A4 fixe.
- **Python** pour générer les SVG et les fichiers BPMN 2.0.
- **Edge headless** pour produire le PDF et les captures.
- **CSV** pour les données du backlog, de la UAT et des KPI.

Les scripts sont versionnés dans le dépôt. Le dossier PDF est régénérable à partir de `index.html`.

## 5. Limites de la démarche

- Pas de baseline réelle : les chiffres de départ sont des hypothèses.
- Pas de validation par des agents ou des clients réels : les maquettes n'ont pas été testées.
- Pas de chiffrage budgétaire ni de plan de charge détaillé.
- Pas de déploiement : aucun résultat de production n'est revendiqué.
- Le BPMN est volontairement simplifié pour rester lisible en entretien.

## 6. Ce que je ferais ensuite

1. Mesurer une baseline sur quatre semaines (volume, AHT, SLA, recontacts, CSAT).
2. Valider les règles de priorité et de routage avec les superviseurs.
3. Tester les maquettes avec 5 à 8 agents et 3 superviseurs.
4. Chiffrer le MVP avec les squads et l'AMOE.
5. Cadrer la reprise de l'historique et la conformité avec le DPO.

---

*Cas d'étude académique — NovaTel est fictif. Les chiffres sont des hypothèses et des cibles.*
