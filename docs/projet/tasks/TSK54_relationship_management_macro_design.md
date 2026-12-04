# TSK54 — Macro-conception du nouveau mécanisme de gestion des relations

- **Statut** : Doing (04-12-2026) ; dépend de #TSK53 (Done 04-12-2026).
- **Origine** : point 6 de TSK39 (séance 14) + TSK53. Les tests utilisateur de l'implémentation TSK53 (états `kind` initial/evolution/final) montrent qu'une **re-conception beaucoup plus profonde** du mécanisme de gestion des relations est nécessaire.
- **Mode de la séance** : **analyse exclusivement — livrables uniquement documentaires** (notes de conception dans `docs/conception/`, mises à jour des specs `docs/specification/` FR/EN). **Aucun code modifié dans cette tâche.**

## Cadrage

TSK53 a posé un état (`kind`) sur la relation (bloc, paire), dérivé dans le parcours de référence, avec cellule vide après le `final`. En testant, ce mécanisme s'avère insuffisant / inadapté : la gestion des relations (évolution au fil du récit, début et fin, relations réelles vs supposées — ex. Océane–Lucas, Chloé–Lucas, Léane–Maxime) nécessite de repenser le mécanisme **de bout en bout**, pas d'ajouter un champ.

## Questions ouvertes à explorer (macro-conception)

1. **Modélisation** : relation plate (bloc, paire, typ, kind) vs agrégat « relation » avec liste d'événements/états ordonnés ? Temporalité portée par le rang du bloc d'ancrage (actuel) ou par une horloge/dates explicites ? Granularité par parcours (un initial par parcours, acté TSK53) ou globale ?
2. **Sémantique métier** : que signifient « réel » vs « supposé », « début » et « fin » d'une relation ? Faut-il un type d'état ou un type de relation dédié ? L'historique est-il une donnée stockée ou dérivée ?
3. **Représentation** : matrice agent×agent (actuelle, RG069/RG070) adaptée ou non ? Faut-il une vue dédiée (timeline des relations, graphe temporel) ? Impact sur le panneau latéral « Block Sequence ».
4. **Lecture** : Preview / export HTML — rendu par bloc d'ancrage (actuel) suffisant, ou section dédiée par paire ?
5. **Cohérence avec le reste du modèle** : participations (agent dans un bloc), transitions, parcours (rang, actif/défaut, filtre RG047) — quelles interactions ?
6. **Migration** : que deviennent les projets existants (relations sans `kind`, `active_journey_id` dans les vieux fichiers) ?
7. **Périmètre MVP vs post-MVP** : que garde-t-on pour le MVP ?

## Livrables (documentaires uniquement)

- Notes de macro-conception dans `docs/conception/` (FR/EN) : options étudiées, décision actée, schéma du modèle retenu.
- **Document initialisé pour cette tâche** : `docs/conception/06_relationships_macro_design-FR.md` / `-EN.md` — revue exhaustive des références à « Relationships » dans `docs/conception/` et `docs/specification/`.
- Specs révisées `docs/specification/` (FR/EN) : `02_business_rules`, `03_features`, `04_interface`, `05_menu`, `07_data_model` selon la décision.
- Mise à jour de cette fiche (décisions actées, plan d'implémentation pressenti).
- Kanban : TSK54 → Review après livraison des documents, puis tâches d'implémentation dédiées si feu vert.

## Journal

- 2026-12-04 : créée en To do puis passée en **Doing** (dépendance #TSK53 Done le même jour) — mode analyse exclusivement, livrables documentaires. Constats de départ : TSK53 (états `kind`) livrée et pushée (`231f4fe`), mais tests utilisateur insuffisants → re-conception deeper nécessaire.

- 2026-12-04 : **revue documentaire faite** — `docs/conception/06_relationships_macro_design-FR/EN.md` initialisé avec la liste exhaustive des références à « Relationships » dans `docs/conception/` + `docs/specification/`.

- 2026-12-04 : **premier retour TSC sur la vision macro consigné** dans `docs/conception/06_relationships_macro_design-FR/EN.md` — vision jugée globalement cohérente (alignement blocs/parcours, réutilisation de `BaseGraphicsWorkspace` TSK47, RG044, RG068) ; 8 difficultés à anticiper listées (double graphe + ancrage croisé, modèle à refondre, migration, preview/export, filtres, unicité, chantier lourd) + 4 questions ouvertes.
