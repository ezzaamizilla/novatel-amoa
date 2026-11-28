# Plan de recette (UAT)

> Cas d'étude académique — contexte fictif. **Les scénarios n'ont pas été exécutés** : le projet n'est pas déployé. Ce document décrit le cadre de recette prévu, pas des résultats.

## 1. Cadre

| Élément | Choix |
|---|---|
| Objectif | Vérifier que le système répond au besoin métier, pas seulement aux spécifications techniques |
| Environnement | Environnement de recette isolé, données anonymisées, jeux de test dédiés |
| Participants | 2 agents, 1 superviseur, 1 back-office, 1 qualité, 1 AMOA, 1 AMOE |
| Durée | 2 semaines : S1 = Must, S2 = Should + non-régression |
| Traçabilité | Chaque scénario est lié à une ou plusieurs user stories ; PV de recette signé |
| Critère d'entrée | Build stabilisé, tests techniques verts, jeux de données prêts, maquettes validées |
| Critère de sortie | 100 % des scénarios Must exécutés, ≥ 95 % de succès, 0 défaut S1/S2 ouvert, S1 rejoués et validés |

### Jeu de données

- 50 clients fictifs, dont 5 homonymes.
- 120 tickets répartis sur les quatre canaux.
- 3 contrats par client.
- 10 articles de connaissance.
- 2 API simulées (facturation et réseau) avec mode dégradé.

## 2. Scénarios

| ID | Scénario | Résultat attendu | Priorité |
|---|---|---|---|
| UAT-01 | Email avec pièce jointe à la boîte de réclamation | Ticket créé, référence unique, accusé < 5 min, pièce consultable | Must |
| UAT-02 | Recherche client par téléphone puis création en agence | Fiche < 2 s, ticket rattaché au bon contrat, aucun doublon | Must |
| UAT-03 | Deux tickets même client / même motif à 24 h d'intervalle | Alerte doublon, fusion proposée, historique des deux conservé | Must |
| UAT-04 | Coupure de l'API facturation puis ouverture de la vue 360 | Blocs disponibles, bandeau « donnée indisponible », ticket créable | Must |
| UAT-05 | Impact élevé + urgence moyenne, puis surcharge de priorité | P1 calculée, surcharge avec motif, actions auditées | Must |
| UAT-06 | Ticket réseau à Casablanca, puis désactivation de la règle | Routage vers la file Réseau Casablanca, sinon file de repli | Must |
| UAT-07 | Progression à 80 % puis 100 % du SLA | Alerte à 80 %, escalade à 100 %, calcul en heures ouvrées | Must |
| UAT-08 | Ticket en « attente client » pendant 24 h | Chrono suspendu, reprise au retour en « en cours » | Must |
| UAT-09 | Réaffectation sans motif, puis avec motif | Blocage sans motif, notification < 2 min, SLA inchangé, trace | Must |
| UAT-10 | Recherche « facture double », lien article, vote, obsolescence | Article < 1 s, lié et versionné, vote enregistré, obsolète non liable | Must |
| UAT-11 | Clôture, CSAT, réouverture à J+3 puis tentative à J+8 | Enquête < 5 min, rouvert à J+3, nouveau ticket à J+8 | Should |
| UAT-12 | Filtre dashboard par équipe et canal, puis export | 6 KPI corrects, drill-down cohérent, export conforme | Must |
| UAT-13 | Pareto, tendance 13 semaines, création d'une action | Top 10 avec % cumulé, tendance, action liée avec responsable | Should |
| UAT-14 | Droits Agent / Superviseur / Admin et journal | Accès refusés conformes, actions sensibles journalisées | Must |

Le fichier [`../data/uat.csv`](../data/uat.csv) contient la version exploitable, avec le statut « À exécuter ».

## 3. Gestion des anomalies

| Sévérité | Définition | Délai de correction |
|---|---|---|
| **S1 — Bloquant** | Impossible de créer ou traiter un ticket ; pas de contournement | Immédiat, avant poursuite de la recette |
| **S2 — Majeur** | Fonction majeure dégradée ; contournement lourd | Avant mise en production |
| **S3 — Mineur** | Gêne d'usage sans impact métier | Release suivante |
| **S4 — Cosmétique** | Libellé, alignement, couleur | Backlog design |

**Rituel :** point de recette quotidien de 15 minutes (ouvert / corrigé / à rejouer), tableau de suivi partagé, décision go/no-go en fin de semaine 2.

## 4. Ce que la UAT ne couvre pas

- La performance et la montée en charge → tests techniques dédiés.
- La sécurité et les intrusions → audit sécurité.
- La conformité juridique → validation DPO et juriste.
- L'acceptation finale du client → recette métier signée par le sponsor.

## 5. Statut

| Élément | Statut |
|---|---|
| Scénarios rédigés | Oui — 14 scénarios |
| Jeu de données défini | Oui — hypothèse |
| Scénarios exécutés | **Non** — projet non déployé |
| PV de recette | **Non** — aucun résultat revendiqué |

---

*Cas d'étude académique — NovaTel est fictif. Les scénarios décrivent une recette prévue, pas des résultats obtenus.*
