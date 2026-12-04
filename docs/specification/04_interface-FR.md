# Hyperscript ::: Spécification de l'interface utilisateur

## Version du document
- **Version** : 1.0
- **Date** : 09-11-2026
- **Statut** : initial. L'application est unilingue pour l'instant (anglais).


---

## Architecture générale de l'interface

### Disposition
- **Type** : disposition verticale principale (QVBoxLayout) :
  - **Haut** : barre de menus (QMenuBar).
  - **Centre** : barre d'onglets, puis espace de travail (pages empilées : message d'accueil / vues du projet).
  - **Bas** : barre d'informations, pleine largeur, 30 px.
- **Barres latérales** : non prévues en MVP — à définir en phase de conception. *À valider.*
- **Barre de zoom** : aucune en MVP (zoom post-MVP ; entrées « Display › Zoom » grisées).

### Thème et style
- **Thème sombre conservé** (charte graphique 98 issue de planoscript) : toutes les couleurs, dimensions et polices sont lues dans `config.json` via un module de thème centralisé — **aucune valeur en dur dans le code UI**.
- Palette (valeurs par défaut de `config.json`) :
  - arrière-plans : `bg_primary` `#1E1E1E`, `bg_surface` `#2D2D2D` ; bordures `border_color` `#383838` ;
  - textes : `text_primary` `#FFFFFF`, `text_secondary` `#CCCCCC` ; survol de menu `menu_hover_bg` `#383838` ;
  - connexions : `connection_color` `#CCCCCC`, survol `connection_hover_color` `#E5C07B` (sable fixe) ; badges : `badge_bg_color` `#E5C07B`, `badge_border_color` `#F0F0F0`, `badge_text_color` `#1E1E1E` ; erreur `error_color` `#D19A66`.
  - accents (lien de la page d'accueil, survol des barres de défilement, soulignement de l'onglet actif) : `block_scene_color` `#E5C07B` (sable) ;
- Police : Segoe UI ; tailles en config (`menu_font_size_px` 12, `node_font_size_px` 13, `node_label_font_size_px` 9, `node_title_font_size_px` 14).
- Nœud (bloc) : 80×40 px (`node_default_width`/`node_default_height`), coins arrondis 6 px.
- Grille : pas mineur 20 px / majeur 80 px (`grid_minor_size`/`grid_major_size`), couleurs `#333333`/`#4A4A4A`, toujours visible, redessinée uniquement sur la zone visible.
- Vue « Agents » : points à la place de la grille, purement décoratifs — espacement `agents_view_dot_spacing_px`, rayon `agents_view_dot_radius_px`, couleur `agents_view_dot_color` ; **grille de cellules invisible** pour le positionnement des cartes à la libération du déplacement (`agents_view_cell_width`×`agents_view_cell_height`, ancrée sur l'origine de la scène) ; cartes agent `agents_view_card_width`×`agents_view_card_height` (plus grandes que les blocs 80×40, sans ports) — acté séance 04 (TSK19b), cellule invisible séance 05 (TSK21).
- **Couleurs par type de bloc narratif** (couleur de bordure du nœud) : Début `#D19A66` (or), Scène `#E5C07B` (sable), Pivot `#E06666` (rouge), Condition `#E06666` (rouge), Fin `#E5C07B` (sable) — acté séance 04 d'après les retours de tests visuels TSC (TSK16) ; Pivot et Condition partagent volontairement le même rouge, le type affiché dans le nœud les distingue.
- Vue « Relationships » : largeur du panneau latéral droit `relationships_view_panel_width_px` ; couleur par **type d'état** de relation `state_type_colors` (indexée sur la liste `state_types` de configuration) ; libellés « tous » des deux zones de filtres du panneau = `journey_list_all_label` / `agent_list_all_label`.


---

## Composants de l'interface

### 1. Barre de menus de la fenêtre d'application
- **Type** : QMenuBar native, en haut de la fenêtre, style sombre (thème).
- **Contenu et raccourcis** : spécifiés dans `docs/specification/05_menu-FR.yaml` (version EN : `05_menu-EN.yaml`). Les entrées non implémentées restent des stubs (grisées).
- **Comportement** : les menus sont désactivés lorsqu'aucun projet n'est ouvert (sauf « About ») ; « Save » est désactivé si le projet n'est pas modifié.

### 2. Barre de titre de la fenêtre
- Barre de titre native du système d'exploitation.
- Format dynamique : `Hyperscript : {libellé_projet} ({chemin_fichier})` si le projet est enregistré, `Hyperscript : {libellé_projet}` sinon ; message d'accueil (« start your new project ») quand aucun projet n'est ouvert.
- **Dimensions** : géométrie initiale `setGeometry(100, 100, 1280, 720)` (`window_width`/`window_height`, façon planoscript) ; **aucun minimum fixe** — la fenêtre est librement redimensionnable en réduction (TSK34, séance 10), le minimum effectif étant piloté par les vues.

### 3. Barre d'onglets (centre)
- Hauteur 40 px, style sombre. Onglets nommés en anglais, sans numérotation (application unilingue anglais, comme les entrées de menu) :
  - **Agents** — espace dédié aux agents, points d'ancrage + cartes (voir section 5, re-conçu séance 04), **actif par défaut** (ordre d'affichage inversé séance 09 TSK28 : Agents avant Journeys ; vue active par défaut passée à « Agents » séance 10, TSK30) ;
  - **Journeys** — vue principale, graphe des blocs et transitions ;
  - **Relationships** — vue graphe des états de relation et de leurs transitions (voir section 6) ;
  - **Preview** — aperçu de lecture in-app (voir section 7 ; renommée depuis « Export », TSK37 séance 11).
- La barre n'est visible que si un projet est ouvert. Les vues sont activées par la barre d'onglets ; les entrées « Project › View » du menu basculent aussi vers la vue cible (onglet + page) — TSK39 séance 12 (1.1).
- **Périmètre MVP** : au minimum les onglets « Journeys » et « Preview » ; « Agents » et « Relationships » selon le périmètre des vues à acter. *À valider.*
- Style des onglets : survol `#e0e0e0`-sombre équivalent (thème), onglet sélectionné en gras avec bordure inférieure visible de 2 px en `block_scene_color` (sable `#E5C07B`).

### 4. Espace de travail — vue « Journeys »
- **Type** : QGraphicsView. Graphe des blocs narratifs et de leurs transitions.
- **Panneau latéral droit** (TSK33, séance 10) : même widget partagé que la vue « Relationships » (`FiltersSidePanel`, largeur `side_panel_width_px`) — zones de filtres **Journey Filter** et **Agent Filter** (renommées TSK40 séance 12), miroirs du menu « Display » (choisir un parcours dans le panneau **l'active** FN026 et active le filtre FN029, comme « Display > Journey », TSK30 4.1) ; la zone sous les filtres reste vide dans toutes les vues portant sur la carte narrative. Les panneaux des deux vues sont synchronisés entre eux et avec le menu Display à chaque changement de filtre et à chaque CRUD de parcours/agent. **Redimensionnable et repliable** (TSK35, séance 10, revu séance 11) : drag du handle = redimensionnement avec **plancher dur** `side_panel_min_width_px` (le panneau ne passe jamais à 0 au drag), clic sur le chevron du handle = repli/dépli **en conservant le handle** (sinon Qt le masque aussi et le panneau est perdu pour la session) ; la largeur courante est partagée entre les deux vues pendant la session mais **non persistée** : chaque création/ouverture de projet repart à la largeur standard `side_panel_width_px` ; l'état replié est de session (RG047).
- **Grille** : toujours visible (20/80 px) ; les blocs s'alignent sur la grille à la création et à la libération des déplacements (position libre pendant le déplacement, TSK24).
- **Position par défaut à la création de la carte** : le bloc Début est placé au bord gauche de la scène plus un pas majeur de grille (80 px), centré verticalement dans un pas majeur de grille (acté séance 04, TSK16) ; sans layout sauvegardé, les autres blocs sont placés en colonne sous le bloc Début. **Création d'un bloc par l'utilisateur** (menu ou menu contextuel) : au premier emplacement libre de la **zone visible courante** (balayage ligne par ligne depuis le coin haut gauche de la zone visible, RG050), aligné sur la grille (RG046) — révisé séance 12 (TSK39 3.3) ; repli au premier emplacement libre à droite du bloc Début (TSK16 option B) si la zone visible est pleine.
- **Défilement** : barres horizontale et verticale toujours visibles ; survol/actif du curseur en `block_scene_color` (sable) ; défilement automatique lorsque la souris est à moins de 50 px d'un bord ; scène initiale 4000×4000 px, étendue dynamiquement lorsque les blocs la dépassent.
- **Sélection et édition** : sélection unique (pas de sélection multiple) ; contour de sélection en tirets dans la couleur du type du bloc (`node_selection_dash_pattern`, ex. `[4.0, 4.0]` — tirets raccourcis, acté séance 04, TSK16) ; déplacement des blocs par glisser-déposer ; hit-testing des éléments graphiques par zone élargie (`shape()`) ; infobulles immédiates au survol (libellé + note des blocs, note des transitions).
- **Bloc narratif** : rectangle 80×40 px ; bordure colorée selon le type (code couleur ci-dessus) ; ports actifs entrant à gauche et sortant à droite (8 px), **sauf bloc Début (pas de port entrant) et bloc Fin (pas de port sortant), dont le port est masqué** (acté 11-11-2026, TSK14 ; la contrainte métier est déjà couverte par RG025/RG028) ; **type affiché** dans le nœud, **libellé et note en infobulle au survol** ; badge avec le nombre de participations (agents présents dans le bloc) : coin inférieur droit du nœud (2/3 du badge à l'intérieur du contour, 1/3 dehors), diamètre 16 px (`journeys_view_badge_diameter_px`), remplissage fixe `badge_bg_color`, bordure `badge_border_color`, texte `badge_text_color` ; masqué si 0 participation, « 9+ » au-delà de 9 ; ligne « Agents: … » ajoutée à l'infobulle.
- **Transition** : flèche dirigée, 2 px (couleur `connection_color`), suit les déplacements des blocs, non déplaçable en tant que telle ; survol en trait plein `connection_hover_color` (sable fixe, acté séance 04, TSK16) ; note affichée en infobulle au survol ; création par tracé temporaire du port sortant du bloc source jusqu'au port entrant du bloc cible ; la création part obligatoirement du port sortant de la source et se termine sur le port entrant de la cible (un clic à proximité du bord d'un bloc dépourvu du port requis est traité comme hors port, TSK14).
- **Filtre de parcours** : s'applique aux **vues portant sur la carte narrative** (pas à la vue « Agents ») ; désactivé par défaut à l'ouverture d'un projet ; non persisté entre les sessions. Sous filtre actif, seuls les blocs du parcours actif, les transitions dont les deux blocs y appartiennent, et les participations dont le bloc y appartient, les **états de relation dont le bloc d'ancrage y appartient** et les **transitions entre états dont les blocs d'ancrage des deux états y appartiennent** restent à pleine opacité ; les autres éléments sont estompés (opacité 0.25) et non interactifs.
- **Filtre agent** (FN039/RG063, **dual selon la vue**) : « Display › Agent » (liste cochable, « All agents » en tête, cochée = filtre désactivé par défaut à l'ouverture) ; dans la vue « Journeys », filtre sur les blocs auxquels l'agent participe (transitions dont les deux blocs sont visibles, participations dont le bloc est visible) ; dans la vue « Relationships », directement sur les **agents associés aux états de relation** (états auxquels l'agent participe, transitions entre états conservés) ; avec le filtre de parcours actif, **intersection** (RG064) ; non persisté ; ne s'applique pas à la vue « Agents » (RG048).
- **Menus contextuels** : alignés **dynamiquement** sur le menu applicatif (mêmes actions et gestionnaires) selon la vue active et les objets graphiques sélectionnés ; le clic droit sélectionne l'élément sous le curseur avant d'ouvrir le menu, de sorte que les actions s'appliquent à l'élément cliqué ; sur la grille vide, les entrées de création portent les libellés « New Block » (sous-menu des types) et « New Transition » (acté séance 04, TSK16).

### 5. Vue « Agents » — re-conçue séance 04 (SU009, TSK19b)
- Espace de travail dédié aux agents (niveau projet), distinct du graphe des blocs : fond `bg_primary` **identique à la vue « Journeys »**, mais habillé de **points d'ancrage à la place d'une grille** (espacement/rayon/couleur en config, dessinés sur la zone visible uniquement) (RG065).
- Chaque agent du projet est représenté par une **carte** (`agents_view_card_width`×`agents_view_card_height`, plus grande qu'un bloc 80×40, **sans ports**) affichant libellé et type ; contour de la carte en `block_scene_color` (sable, retour TSC séance 04) ; note en infobulle au survol (RG054) ; **aucun badge de comptage** sur la carte — les participations et relations sont traitées dans d'autres vues (RG066).
- Les cartes sont déplaçables librement **en 2D** pendant le déplacement (aucun couloir, aucun snap en cours de drag) ; **à la libération**, la carte se positionne sur la cellule la plus proche de la grille de cellules invisible (`agents_view_cell_width`×`agents_view_cell_height`, ancrée sur l'origine de la scène ; si la cellule cible est occupée, cellule libre la plus proche) ; la cellule de dépôt doit appartenir à la boîte englobante des autres cartes élargie d'une cellule (sinon cellule libre la plus proche dans cette zone ; carte unique = libre) (RG065, TSK23). À la **création** d'un agent, la carte est placée sur la **première cellule libre en balayage ligne par ligne depuis le coin haut gauche** de la grille invisible, **décalée d'une marge égale à l'écart entre deux cartes** (cellule − carte = 40 px en x et y, calculée depuis la config — révision séance 10 TSK30, remplacée séance 10 TSK31 pour la marge, remplace TSK22) ; l'espace de travail n'est **extensible que vers la droite et vers le bas** (la scène est ancrée sur (0, 0), ses bords gauche/haut ne descendent jamais sous 0 — idem pour les déplacements de cartes, bornés par la scène). Sélection unique (RG049) ; hit-testing par `shape()` élargie (RG053) ; infobulles immédiates (RG054).
- Menu contextuel aligné sur le menu applicatif (RG055) : Edit.../Copy/Delete.../Add Participation pour une carte agent.
- Les filtres (parcours, agent) ne s'appliquent pas à cette vue (RG048/RG063).
- Positions des cartes persistées **au niveau projet** dans les métadonnées graphiques (fichier layout projet, distinct des layouts par carte — structure conforme au modèle métier : les agents appartiennent au projet, RG067), restaurées à la réouverture ; aucune valeur métier.

### 6. Vue « Relationships » (SU012 / FN036)
- **Type** : espace de travail graphique (QGraphicsView) présentant les **états de relation** sous forme de **cartes reliées par des transitions d'état** — même apparence et mêmes mécanismes que la vue « Journeys » (blocs reliés par des transitions) — avec un **panneau latéral à droite** (widget partagé `FiltersSidePanel`, largeur `side_panel_width_px`, RG059) contenant les deux zones de filtres « Journey Filter » et « Agent Filter », miroirs du menu « Display ».
- **Carte d'état** : mêmes dimensions qu'un bloc (80×40 `node_default_width/height`), bordure colorée selon le **type d'état** (`state_type_colors`, indexé sur `state_types`), libellé et type affichés, note en infobulle au survol (RG054) ; **badge = bloc d'ancrage** de l'état (même style de badge que la vue « Journeys », coin inférieur droit) ; les agents participant à l'état ne sont pas des badges — ils sont consultés et modifiés via le dialogue Edit de l'état.
- **Transition d'état** : flèche dirigée entre deux cartes d'état (mêmes règles de rendu que les transitions de blocs : 2 px `connection_color`, suit les déplacements des cartes, non déplaçable en tant que telle, note en infobulle au survol).
- **Grille, défilement, positionnement** : identiques à la vue « Journeys » (grille 20/80 px toujours visible, alignement sur la grille à la libération du déplacement, barres de défilement horizontale et verticale toujours visibles, scène initiale 4000×4000 px extensible vers la droite et le bas, création d'une carte au premier emplacement libre de la zone visible courante).
- **Filtres appliqués à la vue** : filtre de parcours (RG048) — les états dont le bloc d'ancrage est hors filtre sont estompés (opacité de configuration) et non interactifs, ainsi que les transitions entre états dont les deux blocs d'ancrage sont hors filtre ; filtre agent (RG063, dual) — agit directement sur les agents associés aux états de relation : seuls les états auxquels l'agent participe et les transitions entre états conservés restent pleinement visibles, les autres états sont estompés et non interactifs.
- **Sélection et menus** : sélection unique (RG049) ; clic droit sur une carte d'état → menu contextuel aligné sur le menu applicatif (`Project › Relations` : Nouvelle.../Éditer.../Supprimer... d'un état, sous-menu Transitions pour les transitions d'état, RG055) + « Voir dans la vue Journeys » (FN032 : bascule vers « Journeys » avec le focus sur le bloc d'ancrage de l'état, état visuel temporaire RG056) ; clic droit sur la grille vide → entrées de création (« New State », sous-menu « New Transition »).
- **Périmètre MVP** : la vue « Relationships » ainsi définie fait partie du MVP.
### 7. Vue « Preview » (aperçu de lecture in-app)
- Espace de travail « Preview » (renommée depuis « Export », TSK37 séance 11) : aperçu de lecture de la carte narrative courante, **en lecture seule** — liens hypertexte internes au document = ancres à scroll passif uniquement, aucune interaction sur le contenu.
- Régénéré à chaque bascule sur l'onglet « Preview », **et** après chaque modification du modèle lorsque la vue est déjà active ; jamais en arrière-plan.
- La vue héberge le **panneau latéral de filtres** (même widget `FiltersSidePanel` que la vue « Journeys », sans liste de blocs), miroirs du menu « Display » et des autres vues.
- Rendu **dynamique selon les filtres actifs** (Journey et/ou Agent — RG048/RG063/RG064 ; RG047 inchangé : désactivés à l'ouverture, de session, non persistés, ne marquent rien modifié) : filtre de parcours actif → parcours actif seul (« Tous les parcours » → tous les parcours) ; filtre agent → blocs auxquels l'agent participe, transitions dont les deux blocs sont visibles, **états de relation auxquels l'agent participe** ; les éléments hors filtre sont **omis du rendu**.
- Sections restituées (ancres internes b→g, d→e) : a) projet (`lb`) ; b) liste des agents `lb (typ)` (liens vers g) ; c) carte (`lb`) ; d) liste des parcours (liens vers e) ; e) parcours : séquence des blocs depuis Start dans l'ordre de la séquence de lecture (RG044), chaque bloc avec `lb`, `typ`, `content` (note en infobulle au survol), **les agents participants sous le contenu, ligne préfixée « Participations: »** (TSK39 4.1, libellé TSK41 séance 12), transitions rendues en ligne, puis **les états de relation ancrés à ce bloc, chaque ligne préfixée « Relationships: »** (type d'état, libellé, agents y participant, `content`, note en infobulle) — restitution des **états ancrés au bloc**, sans section finale séparée ; les branches non jointes au Start sont restituées marquées après le flux ; f) orphelins : blocs sans aucune transition entrante ni sortante ; g) agents du projet `lb (typ)` (TSK39 4.4), `content`, note en infobulle ; plus de champs de condition (retirés du modèle, TSK39 3.2/4.3). Libellé en titre, contenu en corps de texte (libellé seul si vide).
- Fait partie du **MVP minimal**. Conception : `docs/conception/05_preview-FR.md` (TSK37, séance 11).
- La visualisation de l'aperçu et l'application des filtres ne marquent ni la carte ni le projet comme modifiés.

### 8. Barre d'informations (bas)
- Pleine largeur, hauteur 30 px, style sombre (arrière-plan de surface, bordure supérieure).
- Affiche un message contextuel selon l'objet sélectionné (bloc, transition, participation, relation, agent) ; vide si rien n'est sélectionné. Les messages de la barre d'info ne marquent pas le projet comme modifié.

### 9. Message d'accueil
- Affiché dans le centre tant qu'aucun projet n'est ouvert (la barre d'onglets est masquée).
- Texte centré, padding 40 px, thème sombre : titre + paragraphe avec un lien « créer un nouveau projet » en `block_scene_color` (sable) déclenchant la création d'un projet.


---

## Zoom
- Hors MVP : les entrées « Display › Zoom » (In/Out/Reset, Ctrl+= / Ctrl+- / Ctrl+0) restent grisées ; aucune barre de zoom. Le zoom sera ajouté après le MVP (à définir en phase de conception).


---

## Points ouverts à valider en phase de conception
1. Formes/icônes des 5 types de blocs narratifs et des transitions — code couleur acté séance 04 d'après les retours de tests visuels (TSK16, voir « Thème et style »).
2. Badges : nombre de participations en vue « Journeys » — acté séance 03 (voir section 4) ; compteurs de transitions entrantes/sortantes en vue « Agents » (à re-concevoir).
3. Maquette de la vue « Relationships » (voir section 6).
4. Contenu de la vue « Agents » (re-conception).
5. Barres latérales (intégration ou non).
6. Zoom (post-MVP).
7. Périmètre MVP des vues au-delà du minimum « Journeys » + « Preview ».
