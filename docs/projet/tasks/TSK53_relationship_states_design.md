# TSK53 — Analyse conception : états des relations (initial / évolutions / final)

- **Statut** : **Validée TSC et passée en Done 04-12-2026** ; dépend de #TSK39 (Done 04-12-2026).
- **Origine** : point 6 de la fiche TSK39 (séance 14, 04-12-2026) — la matrice « Relationships » ne permet pas de gérer l'évolution des relations (début/fin) : impossible de signaler qu'une relation réelle (Océane–Lucas) ou supposée (Chloé–Lucas, Léane–Maxime) a un début et une fin.

## Proposition TSC (séance 14)

Ajouter un **état** aux relations : `initial`, `évolution` (1, 2, 3…), `final`. À chaque scène, le **dernier état** de la relation est restitué dans la matrice de la vue « Relationships » (à partir de la scène d'ancrage) ; au-delà de la scène d'ancrage de l'état `final`, la relation n'est plus matérialisée. Option initialement évoquée : visualisation de l'historique de la relation.

## Faisabilité — constats (vérifiés dans le code)

Le modèle accueille déjà la notion d'états, sans agrégat nouveau :

- RG035 = unicité **(bloc, paire)** et non (paire) : plusieurs relations par paire existent déjà, une par bloc d'ancrage (`data_model.py:167-176`, `Relationship.block_id`).
- `RelationshipService.pair_state_at_block` (`core/services/relationship_service.py:101-114`) dérive déjà l'« état de la paire au bloc » = relation ancrée au dernier bloc de rang ≤ rang du bloc (rang minimal multi-parcours, RG069) — c'est exactement le mécanisme « dernier état restitué à la scène » de la proposition, aujourd'hui sans sémantique d'état (pas de début/fin).
- La suppression d'un bloc entraîne en cascade ses relations ancrées (`usecases/view_management/delete_block_usecase.py:26`).

Donc : un état = une `Relationship` + un champ `kind` (`initial`/`evolution`/`final`). **Faisable**, impact moyen.

## Réponses et décisions TSC (séance 14, 04-12-2026)

### 1. Ordre des états multi-parcours — exemple détaillé (un tableau par parcours)

Deux parcours partageant le bloc B11. Relation A–B : état *initial* ancré à B21, état *évolution* ancré à B11.

**Parcours J1** (ordre : B0 → B11 → B12) :

| Bloc | État de A–B ancré à ce bloc | Rang dans J1 | Rang minimal |
|---|---|---|---|
| B0 (Start) | — | 0 | 0 |
| B11 | évolution | 1 | **1** |
| B12 | — | 2 | 2 |

**Parcours J2** (ordre : B0 → B21 → B11) :

| Bloc | État de A–B ancré à ce bloc | Rang dans J2 | Rang minimal |
|---|---|---|---|
| B0 (Start) | — | 0 | 0 |
| B21 | initial | 1 | 1 |
| B11 | évolution | 2 | **1** |

**Le problème** : dans J2, B11 est au rang 2 (après l'initial B21), mais son rang *minimal* vaut 1 à cause de J1. Le calcul actuel (`pair_state_at_block`, seuil = rang minimal) mélange les deux parcours : à la scène B21 de J2 (seuil 1), B11 a aussi rang minimal 1 → ex æquo, départage par id/ordre de stockage, la matrice peut afficher l'évolution (B11) à la scène de l'initial, ou l'inverse à la scène B11. Le rang minimal écrase l'information « dans J2, B11 vient après B21 ».

**Conséquence actée** : dériver l'état courant **dans le parcours actif/filtré** (rang = `sequence_order` du parcours, RG044) — dans J2, à B11 le seuil vaudrait 2 et l'évolution serait bien retenue. Le rang minimal ne sert plus que pour ordonner la liste des blocs du panneau latéral.

### 2. Sémantique « vivante indéfiniment » — le seuil expliqué

Dans `pair_state_at_block(nm, a, b, block_id)` (`core/services/relationship_service.py:101-114`), le **seuil** = `block_min_rank(nm, block_id)` : le rang minimal du bloc sélectionné (la « scène courante » de la matrice). La fonction retourne la relation de la paire dont l'ancrage a le plus grand rang minimal ≤ seuil. Deux conséquences : (i) ce seuil est un rang minimal multi-parcours, pas le rang dans le parcours affiché (cf. point 1) ; (ii) il n'existe **aucune borne supérieure** — pour tout bloc de rang supérieur au dernier état connu, la relation reste affichée, jamais `None`. Sans marqueur `final`, RG069 n'exprime aucune fin (sémantique « vivante indéfiniment » confirmée). Avec un `final`, RG069 à réécrire : « dernier état de rang ≤ seuil **dans le parcours actif**, et aucun état si un état `final` de ce parcours est à rang < seuil ».

### 3. Règle par parcours (corrigée) — problème d'implémentation ?

**Règle actée** : pour chaque parcours, une relation a 1 et 1 seul état `initial`, 0..n états `evolution`, 0..1 état `final`. Validation à la création/modification, dans le use case (le modèle ne connaît ni les rangs ni l'appartenance aux parcours). Si le bloc d'ancrage de l'initial est supprimé, le premier état devient la première évolution restante, jusqu'à correction manuelle de l'utilisateur (cohérent avec « cartes incohérentes autorisées »).

**Pas de problème d'implémentation** : la suppression du bloc emporte la relation en cascade (`delete_block_usecase.py:26`) et l'état courant est une donnée dérivée, jamais stockée → « premier état = première évolution restante » est le comportement naturel, à documenter dans la spec révisée. Point d'attention : un bloc attaché à plusieurs parcours fait compter la relation pour chacun de ces parcours (validation par parcours d'appartenance du bloc d'ancrage).

### 4. Suppression en cascade — confirmée

La suppression d'un bloc supprime sa relation d'ancrage quel que soit son état (`delete_block_usecase.py:26`) ; l'application autorise les cartes narratives incohérentes (pas de garde-fou sur l'état final).

### Décision d'affichage actée

- (c) **Acté** : dans la matrice, la cellule (A, B) est **vide pour tous les blocs ultérieurs au bloc d'ancrage de l'état `final`** (dans le parcours actif).

## Questions ouvertes restantes

- (d) Preview / export HTML — **analysé séance 14** : constitution actuelle = les relations sont rendues **par bloc d'ancrage** (`preview_service.py:263-275`, chaque bloc liste ses relations « Relationships: A — B : typ », dans l'ordre des blocs du parcours = ordre par rang) ; pages inchangées (`index.html`, `journey-<id>.html`, `agents.html`, `style.css`). **Avec plusieurs états, aucun changement significatif de constitution** : un état = une relation (bloc, paire) + `kind`, donc le rendu par bloc affiche naturellement l'historique dans l'ordre du parcours. Deux ajouts possibles, cosmétiques : (i) afficher le `kind` à côté du type (« friend (evolution) ») ; (ii) section agrégée « historique de la relation » par paire dans la section agents (donnée dérivée : `get_pair_relationships` triée par rang du parcours de référence).
- (e) **Mode « Tous les parcours » (filtre off) — ACTÉ séance 14** : la dérivation de l'état courant dans la matrice suit la même logique que RG040 — **filtre on → parcours actif** (celui sélectionné/coché dans le filtre, FN026), **filtre off → parcours par défaut** (RG039). Précision : `active_journey_id` reste renseigné en permanence (création = défaut, `create_project_usecase.py:41` ; modifié par FN026 ; remis au défaut si l'actif est supprimé, RG039) — recroire « All journeys » ne le remet pas à zéro (`_set_journey_filter_active(False)` ne touche pas à l'attribut) ; la règle filtre off → défaut s'applique au niveau de la **dérivation** (comme RG040 pour le rattachement des blocs), sans modifier l'attribut stocké. Repli si le bloc sélectionné n'appartient pas au parcours de référence : à définir à l'implémentation (rang minimal, ou seuil = +∞).

### Rebasculement de l'actif sur « All journeys » — analyse des conséquences (séance 14, question TSC)

**Proposition TSC** : recroire « All journeys » remet `active_journey_id` sur le parcours par défaut (comportement jugé plus propre que de conserver le dernier actif filtre off).

**Conséquences sur les autres fonctionnalités — neutres** (tous les consommateurs n'utilisent l'actif que filtre on, ou retombent déjà sur le défaut) :
- RG040 `attach_new_block` (`journey_service.py:50-60`) : filtre off → défaut déjà. ✅
- FN029 filtre d'affichage, preview filtré (`main_window.py:888`), case cochée du menu (`:1038`), `_visible_relationship_ids` (`relationships_workspace.py:579`) : actif utilisé seulement si filtre on. ✅
- RG069 `pair_state_at_block` : n'utilise pas l'actif (rang minimal). ✅ — et avec ce rebasculement, la question (e) se simplifie : **dériver l'état courant toujours dans le parcours actif** (qui vaut défaut filtre off).
- RG039 (repli si l'actif est supprimé) : inchangé. ✅

**Points à gérer à l'implémentation** :
1. **Flag « modifié »** : `ActivateJourneyUseCase.execute` fait `set_modified(True)` (FN026) — un rebasculement au recoche de « All journeys » ne doit PAS marquer le projet modifié (RG047 : le filtre est un état de session) → chemin sans `set_modified` (paramètre ou use case dédié).
2. **Persistance** : `active_journey_id` est persisté (`07_data_model` FR/EN, `data_model.py:274,291`) — rebasculé, il le reste ; à la réouverture, actif = défaut avec filtre off par défaut (RG047) : cohérent.
3. **Specs** : FN026 à compléter, RG047/RG039 à ajuster.
4. **Tests** : ceux qui posent le filtre off puis lisent l'actif (`test_journeys_filters_panel_offscreen`, tests TSK39 2.4…).

### Persistance de `active_journey_id` — analyse (séance 14, question TSC)

**Constat** : aucune raison métier documentée de persister `active_journey_id` — `07_data_model` FR/EN le décrit comme « parcours actuellement actif ; null = parcours par défaut » (état courant), la conception 03 le liste parmi les champs de la carte ; c'est `_entity_to_dict` qui le sérialise par défaut avec tous les champs.

**Effet à la réouverture : aucun.** Le filtre est remis à off à chaque ouverture (RG047, `main_window.py:207,733,775`) et tous les consommateurs filtre-off retombent sur le défaut (RG040 `attach_new_block`, repli `get_active_journey()` None→défaut). L'actif persisté n'est réutilisé que si l'utilisateur active le filtre — et il choisit alors explicitement le parcours.

**Conclusion TSC** : `active_journey_id` est un état de session, pas une donnée métier — ne pas le persister (null à la sauvegarde) serait cohérent avec RG047 et avec le rebasculement sur « All journeys ». Rétrocompatible : le champ est déjà nullable, les anciens fichiers restent lisibles. À faire si acté : `07_data_model` FR/EN + conception 03 (préciser « non persisté »), RG047 à compléter, tests de sérialisation.

### Supprimer entièrement `active_journey_id` du fichier projet — conséquences (séance 14, question TSC)

Deux options :
- **A. Ne plus écrire le champ (null à la sauvegarde), champ conservé dans le dataclass** : léger, rétrocompatible (`from_dict` ignore déjà les clés inconnues, `data_model.py:52`).
- **B. Retirer le champ du schéma JSON et du dataclass** : l'état « actif » devient purement session (UI) — avec la règle actée, actif = parcours du filtre si on, défaut sinon ; le « parcours sélectionné » serait stocké côté session (ex. `MainWindow`), plus dans `NarrativeMap`.

**Conséquences de B** : migration en lecture OK (clé ignorée), mais refactor large — `data_model.py` (champ + `get_active_journey`), RG039/RG040, FN026, `main_window.py`, workspaces, panneaux, specs `07_data_model` FR/EN + conception 03, tests de sérialisation + tous les tests posant `active_journey_id`. Aucun impact fonctionnel si l'état est bien déplacé en session.

**Recommandation** : l'option A suffit — mêmes effets métiers (rien n'est plus persisté), sans toucher au modèle ni aux consommateurs. L'option B n'a d'intérêt que pour alléger le schéma, au prix d'un refactor conséquent.

**Option A actée (séance 14, TSC)** — avec la précision suivante sur l'alignement schéma/dataclass : prise strictement, l'option A conserve le champ **des deux côtés** (dataclass + `07_data_model`), la valeur étant forcée à `null` à la sauvegarde — il n'y a donc **pas de désalignement** schéma/dataclass, juste un champ documenté « état de session, non persisté ». Un désalignement n'apparaîtrait que si l'on retirait le champ du JSON sans toucher au dataclass (ou l'inverse). Bonne pratique du dépôt : le JSON projet ne contient que les données métier (les états de session/vues vont dans `user_state.json` / le fichier layout, RG047/RG060) — un champ toujours-null est acceptable s'il est documenté comme tel dans `07_data_model` ; le retirer du schéma propre ne vaudra le coup que dans un refactor dédié (option B).

**Précision (séance 14)** : parcours actif ≠ parcours par défaut. Par défaut = flag `journey.default`, un et un seul par carte (RG039/FN038 « Set as Default... »). Actif = `NarrativeMap.active_journey_id` (FN026, coché dans « Display › Journey »), avec repli sur le par défaut quand aucun n'est activé (`data_model.py:258,300-301` : « None = default journey »). Le filtre « All journeys » (FN029) ne fait que désactiver le filtrage d'affichage (`_set_journey_filter_active(False)`, purement visuel RG047) : il ne touche pas à `active_journey_id`, donc un parcours actif existe bien même filtre off.

**Inventaire des usages de `active_journey_id` (séance 14)** — l'actif ne sert pas qu'aux rangs :
1. **Rattachement des nouveaux blocs** (RG040/FN014, `journey_service.py:50-60` `attach_new_block`) : filtre actif → bloc rattaché au parcours **actif** ; filtre off → au parcours **par défaut**. Rôle métier réel.
2. **Périmètre du filtre d'affichage** quand il est on (FN029/RG048 : `visible_block_ids(nm, active.id)` — `main_window.py:810`, `journeys_workspace.py:219`, `filters_side_panel.py:175,215`, `relationships_workspace.py:579`).
3. **Preview filtré** (`main_window.py:888`) et case cochée du menu (`main_window.py:1038`).
4. Repli à la création/suppression (RG039 : `create_project_usecase.py:41`, `delete_journey_usecase.py:71-72`).

**Constat TSC** : quand le filtre est off, l'actif n'a aucun effet visible (RG040 retombe sur le par défaut) — d'où le désalignement ressenti. Conséquence pour la question (e) : la dérivation de l'état courant devrait suivre la même logique que RG040 — filtre on → parcours actif, filtre off → parcours par défaut (ou rang minimal multi-parcours).

## Impacts (si acté)

`data_model.py` (champ `kind` + migration `07_data_model` FR/EN), use cases CRUD relation (validation : un initial par parcours, 0..n finaux par parcours), `pair_state_at_block` (dérivation par parcours actif + masquage après `final`), `relationships_workspace.py` + `filters_side_panel.py` (affichage cellule/liste), `preview_service.py` + export HTML (historique par rang du parcours actif), specs RG035/RG069/RG070 + FN034/FN036 + conception, tests unitaires + offscreen.

## Questions ouvertes restantes

- (c) Au-delà de l'état `final` (dans le parcours actif) : cellule vide, ou état final affiché estompé ?
- (d) Preview / export HTML : section « historique de la relation » listant les états par rang du parcours actif ?

## Plan d'implémentation (acté séance 14, TSK53)

1. **Modèle** (`src/core/models/data_model.py`) : champ `kind` sur `Relationship` (enum `initial`/`evolution`/`final`) ; `to_dict` force `active_journey_id = None` à la sérialisation (option A : non persisté, champ conservé des deux côtés) ; `from_dict` migre `kind` absent → `initial` pour la première relation de la paire (par rang minimal), `evolution` sinon.
2. **Dérivation** (`src/core/services/relationship_service.py`) : `pair_state_at_block` dérivé dans le **parcours de référence** (actif si filtre on, défaut sinon ; repli rang minimal si le bloc sélectionné n'appartient pas au parcours de référence) ; retourne `None` si la relation courante est `final` et le bloc sélectionné strictement après son ancre (cellule vide).
3. **Use cases relation** (`create/update_relationship_usecase.py`) : paramètre `kind` + validation par parcours du bloc d'ancrage (1 `initial`, 0..n `evolution`, 0..1 `final`) à la création/modification ; cascade de suppression inchangée (cartes incohérentes autorisées).
4. **UI** : dialogue relation (`relationship_dialog.py`) : sélection du `kind` ; matrice (`relationships_workspace.py`) : libellé carte `typ (kind)`, cellule vide au-delà du `final` ; `main_window._set_journey_filter_active(False)` remet `active_journey_id` au parcours par défaut **sans** `set_modified` (use case dédié ou paramètre `mark_modified=False`).
5. **Preview / export** (`core/services/preview_service.py`) : ligne « Relationships: » affiche `typ (kind)`.
6. **Specs** : faites séance 14 — RG035/RG039/RG047/RG069/RG070, FN013/FN026/FN033/FN034/FN036, `07_data_model` FR/EN, conception 03 FR/EN.
7. **Tests** : unitaires (champ `kind` + migration, dérivation par parcours de référence + `final`, validation use case par parcours, non-persistance de `active_journey_id`, rebasculement sans `set_modified`) + offscreen (matrice `typ (kind)` + cellule vide après `final`, filtre/actif) ; `py_compile`, pyflakes `src`, suite complète `QT_QPA_PLATFORM=offscreen pytest tests/ -q`.
8. **Matrices** `docs/projet/implementation-FR/EN.md` à mettre à jour à l'implémentation ; kanban : TSK53 → Review après specs+plan, → Done après validation TSC de l'implémentation (tâches dédiées si découpage).

## Journal

- 2026-12-04 : créée en To do puis passée en **Doing** (dépendance #TSK39 passée en Done le même jour) — analyse de faisabilité de la proposition « états initial/évolution/final » consignée ci-dessus (constats file:line vérifiés dans le code).
- 2026-12-04 : **réponses TSC consignées** (ordre des états → dérivation par parcours actif ; sémantique vivante-indéfiniment confirmée ; un initial par parcours / 0..n finaux par parcours ; cascade de suppression confirmée, cartes incohérentes autorisées). Questions ouvertes restantes : (c) cellule vide ou estompée après final, (d) historique dans Preview/export.
- 2026-12-04 : **compléments TSC** — exemple multi-parcours explicité en tableau (blocs d'id uniques) ; seuil de `pair_state_at_block` explicité ; règle corrigée actée (1 initial / 0..n évolutions / 0..1 final **par parcours**, premier état = première évolution si l'initial supprimé — comportement naturel de la cascade, à documenter) ; affichage acté : cellule vide au-delà du bloc d'ancrage du `final`. Reste ouvert : (d) historique dans Preview/export.
- 2026-12-04 : **feu vert TSC — specs mises à jour** (RG035/RG039/RG047/RG069/RG070, FN013/FN026/FN033/FN034/FN036 FR+EN, `07_data_model` FR/EN : `kind` sur Relationship + `active_journey_id` non persisté, conception 03 FR/EN) puis **plan d'implémentation** ci-dessus. État affiché `typ (kind)` ; pas de section d'historique agrégée pour le MVP. Implémentation sur prochain feu vert.

- 2026-12-04 : **implémentée et passée en Review** (feu vert TSC séance 14) — modèle (`kind` + validation enum, migration `from_dict`, `active_journey_id` forcé à null dans `to_dict` et ignoré dans `from_dict`) ; `RelationshipService` (`block_rank_in_journey`, `reference_journey_id`, `pair_state_at_block` dérivé dans le parcours de référence + cellule vide après `final`, `check_kind_unicity`) ; use cases create/update (`kind` + validation par parcours) ; `ActivateJourneyUseCase(mark_modified=False)` + rebasculement dans `_set_journey_filter_active(False)` ; UI (combo « State » dans le dialogue, matrice `typ (kind)` + `pair_state_at_block` avec parcours de référence, tooltips) ; preview/export `typ (kind)` ; specs FR/EN révisées (RG035/RG039/RG047/RG069/RG070, FN013/FN026/FN033/FN034/FN036, `07_data_model`, conception 03) ; matrices `implementation-FR/EN.md`. **Vérifications** : py_compile OK, pyflakes clean sur `src/`, **125 tests passed + 9 skipped** (offscreen Qt sans libGL — à valider sur poste de dev), dont 8 nouveaux unitaires `tests/test_relations/test_tsk53_relationship_states.py`.
- 2026-12-04 : **exemple multi-parcours repris sous forme de deux tableaux** (un par parcours : bloc / état ancré / rang dans le parcours / rang minimal) — le rang minimal de B11 (1, via J1) écrase son rang dans J2 (2).
- 2026-12-04 : **question ouverte (e)** — en mode « Tous les parcours » (filtre off), la dérivation par parcours actif doit être complétée d'une règle de repli pour un bloc sélectionné hors du parcours actif (options A/B ci-dessus, non actées).

- 2026-12-04 : **validée TSC et passée en Done** — implémentation livrée et pushée (`231f4fe`), mais les tests utilisateur montrent qu'une **re-conception plus profonde** du mécanisme de gestion des relations est nécessaire → sorti en tâche dédiée **TSK54** (macro-conception, Doing).
