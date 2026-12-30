# TSK62 — Re-conception partielle de la gestion des relations (homogénéité des chaînes d'états)

- **Statut** : To do (créée le 30-12-2026) ; dépend de #TSK59 (Review). Liée thématiquement à #TSK61 (TSK61 en To do).
- **Origine** : demande TSC (séance retours de tests, 30-12-2026) — la gestion des relations pose plus de problèmes que celle des parcours et est moins intuitive.

## Vérification effectuée (30-12-2026) : aucune règle existante

À date, **aucune règle** n'empêche d'ajouter un état portant sur d'autres agents à une chaîne d'états existante :

- RG071 : unicité du couple (état, agent) **par état** ; « une relation = la chaîne de ses états » est une définition dérivée, sans entité ni contrainte d'homogénéité ;
- RG073 : unicité de la paire ordonnée (état source, état cible) uniquement ;
- RG074 : linéarité sans cycle **par parcours**, via les blocs d'ancrage uniquement ;
- Code : `RelationshipService` (`find_state_transition`, `would_create_cycle`) et les use cases `Create/Update/DeleteStateTransitionUseCase` ne lisent jamais les agents des états ; `StateAgent` n'est contraint que par (state_id, agent_id).

**Constat** : un état entre agents C–D peut aujourd'hui être relié par une transition d'état à un état entre agents A–B. La conception 06 avait posé la question « unicité à redéfinir » (ligne 164) ; la réponse actée (v1.3) n'a rien retenu en ce sens.

## Problème et piste à concevoir

L'utilisateur ne devrait pas pouvoir ajouter n'importe quel état à n'importe quelle chaîne : une chaîne d'états devrait porter sur **une seule relation** (les mêmes agents). Piste proposée par TSC : créer un **objet d'ancrage spécifique à la gestion des relations** (entité « Relation » réifiée regroupant ses états), plutôt qu'une relation purement dérivée des transitions.

## Impacts à analyser en conception (pas de code sans feu vert)

- **Modèle** (`07_data_model` FR/EN, `data_model.py`) : nouvelle entité (ex. `Relationship` avec ses agents + ses états), cardinalités, sérialisation JSON, migration des projets existants (RG016 : à trancher — la non-migration planoscript ne couvre pas hyperscript) ;
- **Règles** : RG071/RG073/RG074/RG076 à réviser (appartenance d'un état à sa relation, unicité, cascades) ; lien avec TSK61 (types initial/final) ;
- **Use cases/services** : création d'une transition d'état refuse si les deux états n'appartiennent pas à la même relation ;
- **UI** : vue « Relationships » (regroupement visuel des chaînes), dialogues FN034/FN040, navigation croisée FN032, filtres RG075/RG077, restitution Preview/export FN033/FN013 ;
- **Specs** : SU011/SU012/SU013, FN034/FN036/FN040, RG071–RG077, `04_interface` §6, conception 06, matrices `implementation`.

## Points ouverts

- Sémantique exacte d'une « relation » : paire d'agents fixe (2 agents) ou ensemble d'agents pouvant évoluer d'un état à l'autre ? Unicité (une relation par ensemble d'agents ?) ;
- Un état peut-il appartenir à plusieurs relations (partage) ?
- Migration des projets existants ou non ;
- **Nombre minimal d'agents par état** (ajouté 30-12-2026) : techniquement faisable (validation `StateDialog._validate` + `ValueError` dans `CreateRelationshipStateUseCase`), mais cela contredit RG071 « 0 à n agents » à réviser. À trancher avec la sémantique de « relation » : faut-il **au moins 2 agents à la création** d'un état, et en **édition** faut-il interdire de descendre sous 2 agents cochés (sinon un état existant perd sa sémantique de relation) ?

## Journal

- 2026-12-30 : **créée en To do** — vérification « aucune règle à date » et analyse d'impact enregistrées ; conception à mener avant toute implémentation.
- 2026-12-30 : point ouvert « nombre minimal d'agents par état (création ≥ 2 ? édition ?) » ajouté à la demande TSC — à trancher avec la sémantique de l'objet relation.
