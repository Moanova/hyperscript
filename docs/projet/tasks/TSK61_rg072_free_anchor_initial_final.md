# TSK61 — Révision RG072 : ancrage libre des états `initial` et `final`

- **Statut** : To do (créée le 30-12-2026) ; dépend de #TSK56 (Review), #TSK59 (Review).
- **Origine** : évolution demandée par TSC (séance retours de tests, 30-12-2026) — une nouvelle relation peut se créer à **n'importe quelle étape d'un parcours**, pas seulement au bloc Start.

## Décision actée (TSC, 30-12-2026)

- **Ancrage libre pour `initial` et `final`**, comme pour `evolution`/`pivot`/`condition` : tout bloc narratif convient. RG072 est révisée en ce sens.
- **Sémantique actée** : `initial`/`final` deviennent de simples types d'état ; ils ne signifient plus « ancré au bloc Début/Fin ». Cette sémantique (initial→Start, justifiée en conception 06 par RG068 « le Start appartient à tous les parcours » et par la dérivation du rang) **risque de ne pas être comprise par un utilisateur non technique** — d'où la révision.

## Analyse (30-12-2026)

**Mécanismes non impactés** (ils ne lisent que le bloc d'ancrage, jamais le type de l'état) :
- RG075 : appartenance aux parcours dérivée du bloc d'ancrage (`RelationshipService.states_of_journey`) ;
- RG074 : contrôle de cycle par parcours via les blocs d'ancrage (`would_create_cycle`) ;
- filtres parcours/agent (FN029/FN039/RG048/RG077), navigation croisée FN032, restitution Preview/export FN033/FN013 (états restitués sous leur bloc d'ancrage, FN033) — aucun changement de code.

**Conséquences sémantiques actées** :
- Dans la séquence d'états d'un parcours (ordonnée par le rang `sequence_order` du bloc d'ancrage), un état `initial` ancré en milieu de parcours y apparaît à cette position, et non plus en tête ; la chaîne d'une relation perd son début « canonique » ancré au Start.
- Sous filtre de parcours, un état dont le bloc d'ancrage est hors filtre reste omis/estompé (comportement déjà prévu) — la chaîne peut paraître incomplète en vue filtrée, comme pour les autres types.

**Point ouvert à trancher au passage en Doing** : début de chaîne non garanti — rien n'empêche aujourd'hui une transition entrante sur un état `initial`. Recommandation : ajouter une règle « pas de transition entrante sur un état `initial` » (à valider TSC) pour préserver un début de chaîne lisible.

## Périmètre

- **Code** : `RelationshipService.check_anchor_for_type` (`src/core/services/relationship_service.py:124`) — supprimer les branches `initial`/`final` (l'ancrage devient libre pour tous les types) ; `get_start_block` devient du code mort si plus référencé → à retirer. Les use cases `create_relationship_state_usecase.py:39` / `update_relationship_state_usecase.py:46` appellent déjà `check_anchor_for_type` : inchangés.
- **Tests** : `tests/test_relations/test_relationship_service.py:137-147` (assertions RG072 à réécrire : initial/final libres) et `tests/test_relations/test_relationship_usecases.py` (tests rg072) ; ajouter un test « initial ancré à un bloc quelconque accepté ».
- **Specs FR/EN** : RG072 (`02_business_rules`), SU011 (`01_user_stories`), FN034 (`03_features`), `docs/conception/06_relationships_macro_design` (justifications initial→Start : lignes 147, 152, 266, 268 — à réviser), matrices `docs/projet/implementation-FR/EN.md`, `04_interface` si le badge/dialogue mentionne la contrainte.

## Journal

- 2026-12-30 : **créée en To do** — décision et analyse enregistrées ; point ouvert (transition entrante sur `initial`) à trancher en Doing.
