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

## Décisions actées (séance 14, TSC — vision macro)

- Règles du mécanisme relations **différentes** de celles des blocs (RG068 non commune) ; sémantique anti-confusion.
- **Première tâche de re-conception** : refonte du modèle de données.
- Enchaînement des états **strictement linéaire, sans cycles** (sauf retour ultérieur acté).
- **Migration des projets existants ignorée**.
- **Preview désactivable** jusqu'à pleine opérationnalité du nouveau mécanisme.
- Types d'état **spécifiques aux entités State** (existaient dans planoscript).
- Ancrage : état **initial** → bloc **Start** (unique) ; état **final** → bloc **End** du parcours rattaché ; autres états → à trancher.
- Vue **Relationships** complètement revue (apparence = vue Journeys) ; **SU012 et FN036 à réécrire**.
- Filtre agent acté : **pas de changement sur Journeys** (participations seules, relations ignorées) ; dans la vue Relationships revue, le filtre porte sur les **agents qui participent à une séquence d'états de relations**.
- **Proposition de modèle de données v1** (remplacement de `Relationship`) consignée dans `docs/conception/06_relationships_macro_design-FR/EN.md` : `RelationshipState` + `StateAgent` + `StateJourney` + `StateTransition` (+ coquille `Relationship` optionnelle), chaîne linéaire sans cycles.
- Réponses consignées (FN039 : le filtre agent porte sur les états de relation auxquels l'agent est rattaché, plus de Block Sequence ; RG035 : unicité (bloc, paire), disparaît avec le nouveau mécanisme).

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

- 2026-12-04 : **décisions TSC actées** (règles propres, modèle d'abord, linéaire sans cycles, migration ignorée, Preview désactivable, types State, ancrage initial→Start / final→End, vue Relationships revue, SU012/FN036 à réécrire) + réponses FN039/RG035 consignées dans `docs/conception/06_relationships_macro_design-FR/EN.md`.

- 2026-12-04 : filtre agent acté (Journeys inchangé / Relationships sur les séquences d'états) ; **proposition modèle de données v1** (RelationshipState, StateAgent, StateJourney, StateTransition) avec cardinalités, consignée dans le doc 06 FR/EN.

- 2026-12-04 : **ajustements modèle v1 actés** — `Relationship` coquille supprimée (relation = chaîne dérivée) ; `Journey_node` généralisé (entity_type/entity_id) au lieu de `StateJourney` ; ancrage par règles de gestion (pas dans le modèle) ; comparatif vocabulaire state_types vs types de blocs (initial↔Start, final↔End, evolution↔Scene, pivot/condition communs) ; unicité (state, agent) = règle de gestion (une entrée StateAgent par (state, agent), sinon doublon de badge) ; linéarité : recommandation **(B) linéaire par parcours** (branchements pivot/condition possibles au niveau du graphe, séquence linéaire sans cycle par parcours) — à confirmer TSC.

- 2026-12-04 : **modèle v1.1 acté** — vocabulaire `state_types` {initial, evolution, pivot, condition, final} ; `StateAgent` supprimé (badges des états = **blocs d'ancrage**, agents lus via les participations des blocs) ; linéarité **lecture (B) actée** (linéaire par parcours, branchements pivot/condition au niveau du graphe). Résumé v1.1 dans le doc 06 FR/EN.

- 2026-12-04 : **modèle de données v2 rédigé** (`docs/specification/07_data_model-FR.json` / `-EN.json`, version `0.2.0-alpha`) — livrable tangible du modèle v1.1 : entité `Relationship` supprimée, remplacée par `Relationship_state` (id, lb, typ ∈ state_types, anchor_block_id, note, content, dates) + `State_transition` (from_state_id → to_state_id) ; propriétés `relationship_state`/`state_transition` de `Narrative_map` ; cardinalités mises à jour (ancrage Block 1 — 0..* Relationship_state, State_transition directionnel état→état) ; notes mises à jour (appartenance à un parcours dérivée via le bloc d'ancrage, enchaînement linéaire sans cycle par parcours, cascades de suppression incluant états et transitions d'état).

- 2026-12-04 : **ajustement v1.2 acté (TSC)** — `Journey_node` finalement **non généralisé** : tout état étant obligatoirement ancré (`anchor_block_id` requis), l'appartenance d'un état à un parcours est dérivée de son bloc d'ancrage (et son rang = `sequence_order` de ce bloc) ; aucun nœud d'état stocké. `07_data_model` v2 corrigé en conséquence (`block_id` restauré, cardinalité `journey_node_card` depuis `Block` seul, descriptions/notes mises à jour), doc 06 FR/EN complété (section « Ajustements v1.2 »).

- 2026-12-04 : **ajustement v1.3 acté (TSC)** — `StateAgent` **rétabli** (remise en cause du « StateAgent supprimé » de v1.1) : donnée stockée { id, state_id, agent_id, dates }, unicité (state_id, agent_id) ; agents participants à l'état édités via le dialogue **Edit** (relations multi-agents possibles) ; badge des cartes d'état = **bloc d'ancrage uniquement** (indicateur d'ancrage défini ou non) ; **filtre agent dual** : participations dans « Journeys », `state_agent` directement dans « Relationships ». Livrables mis à jour : `07_data_model` v2 FR/EN (`$defs.StateAgent`, propriété `state_agent`, cardinalité `state_agent_card`, cascades), doc 06 FR/EN (section « Ajustements v1.3 »), **SU012 réécrite** dans `01_user_stories-FR/EN.md` (vue Relationships = graphe de cartes d'états, plus de matrice ni de panneau de blocs).

- 2026-12-04 : **FN036 réécrite** (TSC) dans `03_features-FR/EN.md` selon la nouvelle SU012 (cartes d'états reliées par des transitions, badge = bloc d'ancrage, filtre agent dual, navigation croisée FN032), rédigée **sans références aux objets techniques du modèle** (vocabulaire métier uniquement) et sans la phrase sur la disparition de la matrice/panneau ; **SU012 nettoyée** sur le même principe (`state_agent`/`state_types` retirés des user stories).

- 2026-12-04 : **SU011 réécrite et SU013 créée** (TSC) dans `01_user_stories-FR/EN.md` — SU011 « Gérer un état de relation » (multi-agents via agents participants éditables, type d'état en configuration, ancrage obligatoire à un unique bloc, initial→Début / final→Fin du parcours, appartenance aux parcours dérivée, cascades) ; SU013 « Gérer une transition entre états de relation » (placée après SU011 comme SU004 après SU003 ; dirigée, embranchements pivot/condition, linéaire sans cycle par parcours). Ancrage des états non initial/final : à décider ultérieurement (texte SU011 laissé en l'état). Rédaction métier sans objets techniques. État des lieux FN033/FN034/FN037 fait (FN034 à réécrire sur le périmètre SU011/SU013, FN037 → liste des types d'état, FN033 → restitution des états ou désactivation provisoire).

- 2026-12-04 : **FN034 et FN037 réécrites** (TSC) dans `03_features-FR/EN.md` — FN034 « Gérer un état de relation » (type d'état via FN037, ancrage obligatoire à un unique bloc, initial→Début / final→Fin du parcours, agents participants éditables et uniques par état, appartenance dérivée du bloc d'ancrage, cascades) ; FN037 « Liste des types d'état de relation » (initial, evolution, pivot, condition, final). Rédaction métier sans objets techniques. Reste à faire côté features : FN040 (transitions entre états, SU013), FN033 (restitution des états dans l'aperçu ou désactivation provisoire), FN032 (bullet Journeys→Relations), menu « Project › Relations » (05_menu FR/EN).

- 2026-12-04 : **FN040 créée** (TSC) dans `03_features-FR/EN.md` après FN037 — « Gérer une transition entre états de relation » (réf. SU013) : orientée source→cible, embranchements aux états pivot/condition, linéaire sans cycle par parcours (refus de création d'un cycle), unicité de la paire ordonnée (source, cible), appartenance aux parcours dérivée des blocs d'ancrage, cascade à la suppression d'un état, marquage modifié. Une seule nouvelle FN nécessaire (les autres chantiers features sont des réécritures de FN existantes : FN033, FN032, FN039, FN029, FN013, 05_menu).

- 2026-12-04 : **FN013 mise à jour** (TSC) dans `03_features-FR/EN.md` — la ligne « Relationships: » de l'export restitue désormais les **états de relation ancrés au bloc** (type d'état, libellé, agents participants, contenu, note en infobulle), sans section d'historique dédiée et sans `typ (kind)` (TSK53) ; le reste de l'export est inchangé.

- 2026-12-04 : **FN029 mise à jour** (TSC) dans `03_features-FR/EN.md` — le filtre de parcours couvre désormais les **états de relation** (visibles ssi leur bloc d'ancrage appartient au parcours actif) et les **transitions entre états** (visibles ssi les blocs d'ancrage des deux états y appartiennent) ; description et puce d'application mises à jour, reste inchangé. - 2026-12-04 : **FN032 mise à jour** (TSC) dans `03_features-FR/EN.md` — navigation croisée adaptée à la nouvelle vue « Relationships » : « Voir dans la vue Journeys » focus sur le bloc d'ancrage de l'état ciblé ; bascule Journeys→Relationships met en évidence les états ancrés au bloc sélectionné (si dans le filtre actif) ; la référence au panneau latéral et à RG069 est supprimée. - 2026-12-04 : **FN033 mise à jour** (TSC) dans `03_features-FR/EN.md` — l'aperçu restitue les **états de relation ancrés au bloc** (ligne « Relationships: » : type d'état, libellé, agents participants, contenu, note en infobulle), comme l'export FN013 ; le filtre agent de l'aperçu porte sur les états auxquels l'agent participe ; `typ (kind)`/TSK53 supprimé. - 2026-12-04 : **FN039 mise à jour** (TSC) dans `03_features-FR/EN.md` — filtre agent **dual selon la vue** : participations dans « Journeys » ; directement sur les agents associés aux états de relation dans « Relationships » et « Preview » (états auxquels l'agent participe + transitions entre états conservés). - 2026-12-04 : **05_menu FR/EN restructuré et nettoyé** (TSC) — sous-menu « Transitions » déplacé **à l'intérieur de Projet > Blocs** (New/Éditer/Supprimer, FN020-022) ; idem sous **Projet > Relations** pour les transitions entre états de relation (FN040, SU013), les entrées Nouvelle/Éditer/Supprimer de Relations concernant les états (FN034, SU011) ; menu contextuel de la vue « Relationships » mis à jour (carte d'état, focus sur le bloc d'ancrage de l'état, FN032) ; **toutes les références aux séances et tâches (séance NN, TSKnn) supprimées** des notes et descriptions. YAML revalidés. Chantiers features de TSK54 terminés.

- 2026-12-04 : **04_interface FR/EN mis à jour** (TSC) — section 6 « Vue Relationships » réécrite en spécification courante (graphe de cartes d'états + transitions d'état, badge = bloc d'ancrage, panneau de filtres sans liste de blocs, filtres parcours/agent, menus contextuels) ; §Thème (couleurs par type d'état `state_type_colors`/`state_types`), §3, §4 (filtres, dual agent), §7 Preview et point ouvert n°3 alignés ; aucune formulation négative ni référence d'historique conservée dans les parties réécrites ; plus de références matrice/RG035/RG069/RG070 dans ce document. - 2026-12-04 : **RG071 ajoutée** (TSC) dans `02_business_rules-FR/EN.md` — définition de l'état de relation (typé via la liste des types d'état de configuration, ancré à un unique bloc obligatoire, 0..n agents participants avec unicité (état, agent), relation = chaîne d'états reliée par transitions RG073). Rédaction en spec courante : sans objet technique (`state_types`) ni référence à l'historique de conception. - 2026-12-04 : **RG072 ajoutée** (TSC) dans `02_business_rules-FR/EN.md` — ancrage selon le type d'état : initial → bloc Début (unique, RG068), final → bloc Fin du parcours concerné, autres types à préciser ultérieurement ; contraintes appliquées à la création/modification dans le dialogue d'édition.

- 2026-12-04 : **RG073 ajoutée** (TSC) dans `02_business_rules-FR/EN.md` — transition entre états dirigée (source → cible) avec note, unicité de la paire ordonnée (source, cible), cascade à la suppression d'un état (RG076).

- 2026-12-04 : **RG074 ajoutée** (TSC) dans `02_business_rules-FR/EN.md` — embranchements autorisés aux états pivot/condition au niveau du graphe, mais séquence d'états d'un parcours **linéaire et sans cycle** (création d'un cycle refusée) ; divergence entre parcours via les embranchements. Classifications EN alignées sur les intitulés existants du document.

- 2026-12-04 : **RG075 ajoutée** (TSC) dans `02_business_rules-FR/EN.md` — appartenance aux parcours **dérivée** : état de relation appartient à un parcours ssi son bloc d'ancrage y appartient ; transition entre états ssi les blocs d'ancrage des deux états y appartiennent.

- 2026-12-04 : **RG076 ajoutée** (TSC) dans `02_business_rules-FR/EN.md` — cascades de suppression (complément RG023) couvrant états de relation, transitions d'état et participations d'agents aux états ; cartes incohérentes autorisées.

- 2026-12-04 : **RG077 ajoutée et RG035/RG069/RG070 marquées supprimées** (TSC) dans `02_business_rules-FR/EN.md` — RG077 : filtre agent **dual selon la vue** (participations dans « Journeys » ; agents associés aux états de relation dans « Relationships »/« Preview ») ; RG035/RG069/RG070 : « supprimée (TSK54), numéro conservé pour la traçabilité » (convention en vigueur, à réévaluer ultérieurement) ; référence à la matrice retirée de RG067. Nouvelles règles du mécanisme terminées : RG071–RG077. - 2026-12-04 : **revue de cohérence de 02_business_rules FR/EN** (TSC) — corrections appliquées : RG041 renvoie à RG075 pour états/transitions d'état (plus de chevauchement) ; RG023 « états de relation ancrés (RG076) » (RG076 garde les cascades agent/état/transition-d'état) ; RG048 alignée sur FN029 (filtre de parcours couvre états et transitions d'état via les blocs d'ancrage) ; RG063 vidée de la sémantique de visibilité, renvoyée à RG077 (pas de redondance : RG063 = mécanismes génériques du filtre, RG077 = sémantique dual selon la vue) ; terminologie « relation » → « état de relation »/« transition d'état » dans RG019, RG020, RG022, RG033 (et non RG034), RG066. Aucune incohérence résiduelle détectée (RG028 vs RG073 distincts, RG044/RG060/RG068 OK).

Reste : matrices d'implémentation (`docs/projet/implementation-*`) et docs conception 03/05 à aligner.

Reste côté spécifications : les **nouvelles règles de gestion RG** dans `02_business_rules`.
