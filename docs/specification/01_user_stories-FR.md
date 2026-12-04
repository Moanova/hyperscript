# Hyperscript ::: Scenarii d'utilisation

## Document Version
- **Version** : 1.0
- **Date** : 09-11-2026
- **Statut** : initial.


---

## SU001 : Gérer un projet narratif
- **Description** : En tant qu'auteur, je peux créer, ouvrir, enregistrer, renommer et fermer un projet narratif afin de regrouper, retrouver et poursuivre le travail sur ma carte narrative.
- **Complément** :
    - Un projet est un document local contenant les métadonnées du projet, les agents et la ou les cartes narratives.
    - Un seul projet peut être ouvert dans l'application à tout moment.
    - Un projet nouvellement créé est un projet non enregistré : il existe en mémoire mais n'est associé à aucun fichier tant que l'utilisateur ne l'a pas sauvegardé.
    - Chaque projet possède un identifiant stable, un nom, une date de création et une date de dernière modification.
    - Le chemin du fichier est un état de l'application ; il ne constitue pas une donnée métier portable du projet.
    - Un nouveau projet est nommé « Nouveau projet » et contient une carte narrative nommée « Carte narrative principale ».
- **Critères d'acceptation** :
    - L'utilisateur peut créer un projet depuis le menu, un raccourci clavier ou le message d'accueil.
    - L'utilisateur peut ouvrir un fichier projet valide depuis le système de fichiers ; en cas de fichier invalide, incompatible ou illisible, l'application affiche une erreur claire et conserve le projet ouvert inchangé.
    - L'utilisateur peut enregistrer un projet non enregistré en choisissant un nom et un emplacement ; enregistrer les modifications d'un projet déjà associé à un fichier sans nouvelle boîte de dialogue ; enregistrer une copie sous un autre nom ou un autre emplacement (la copie devient le projet courant).
    - L'utilisateur peut fermer un projet ; si le projet est modifié lors d'une fermeture, d'une ouverture, d'une création ou d'une sortie, l'application propose « Enregistrer », « Ne pas enregistrer », « Annuler ».
    - Un projet enregistré est ajouté à la liste des projets récents, qui respecte la limite configurée et retire les fichiers qui n'existent plus.
- **Périmètre MVP** :
    - Chaque projet ne contient qu'une seule carte narrative.
    - Pas de migration des projets planoscript existants.


## SU002 : Gérer une carte narrative
- **Description** : En tant qu'auteur, je peux nommer et modifier le contenu de la carte narrative de mon projet afin de définir mon récit.
- **Complément** :
    - Une carte narrative appartient à un et un seul projet ; elle possède un identifiant stable, un nom, une date de création et une date de dernière modification.
    - Un projet contient toujours au moins une carte narrative.
    - Une carte est considérée comme modifiée lorsque l'utilisateur ajoute, modifie ou supprime un bloc, une transition, une participation ou une relation, ou modifie la position d'un bloc dans l'espace de travail.
    - La modification de la position des barres de défilement ne constitue pas une modification de la carte.
- **Critères d'acceptation** :
    - L'utilisateur peut renommer la carte en éditant directement son libellé ou via une boîte de dialogue.
    - Toute modification met à jour la date de dernière modification de la carte et celle du projet.
- **Périmètre MVP** :
    - Une seule carte narrative par projet : la création, la duplication, la suppression, la navigation entre cartes et l'import/échange de carte entre projets ne sont pas disponibles. Seuls le renommage et la modification du contenu sont fonctionnels (l'import « Files › Import Map... » reste grisée, post-MVP ; l'export de lecture HTML se fait via « Files › Export Project... », TSK42 séance 12 ; l'aperçu in-app, vue « Preview » (SU010), fait partie du MVP minimal).


## SU003 : Gérer un bloc narratif
- **Description** : En tant qu'auteur, je peux créer, nommer, déplacer, modifier ou supprimer un bloc narratif afin de définir le contenu des enchaînements de mon récit.
- **Complément** :
    - Le bloc narratif est l'unité de récit de la carte narrative. Son type — Début, Scène, Pivot, Condition ou Fin — est choisi à la création et immuable ensuite ; chaque type a un rendu visuel spécifique.
    - Chaque bloc possède un identifiant unique au sein de la carte, un libellé (non soumis à unicité), une note et un contenu narratif.
    - Chaque bloc dispose de deux ports, entrant et sortant, destinés à la création des transitions.
    - Chaque bloc est déplaçable dans l'espace de travail mais non redimensionnable ; il s'aligne automatiquement sur la grille à la création et à la libération des déplacements ; sa position est conservée entre les sessions.
    - À la création d'une carte narrative, un bloc Début unique est créé automatiquement.
    - Un bloc Fin ne peut pas recevoir de transition sortante.
    - Un bloc Pivot ne reçoit de transitions entrantes que de blocs Début ou Scène et n'en émet que vers des blocs Condition ; plusieurs blocs Condition issus d'un même Pivot équivalent à un OU.
    - Un bloc Condition ne reçoit de transitions entrantes que de blocs Pivot et n'en émet que vers des blocs Scène ou Fin ; il porte une condition structurée : nature (choix / artefact / compétence / flag), référence éventuelle vers un agent Artefact, libellé. Deux blocs Condition issus d'un même Pivot équivalent à un OU (chaîner des blocs Condition, Condition → Condition, n'est pas autorisé).
    - Rattachement aux parcours : ce sont les blocs qui sont rattachés aux parcours. Aucun bloc orphelin : tout bloc appartient à au moins un parcours ; tout bloc nouvellement créé est rattaché au parcours actif si le filtre de parcours est activé, au parcours par défaut sinon ; un bloc ne peut pas être retiré de son dernier parcours.
    - La suppression d'un bloc entraîne la suppression en cascade de ses transitions, participations, relations ancrées et rattachements aux parcours.
- **Critères d'acceptation** :
    - L'utilisateur peut créer un bloc depuis le menu général ou le menu contextuel, en choisissant son type ; le bloc est rattaché au parcours actif si le filtre de parcours est activé, au parcours par défaut sinon, et positionné sur la grille à l'emplacement désigné.
    - L'utilisateur peut dupliquer un bloc (copie avec nom distinctif et nouvel identifiant, rattachée au parcours actif si le filtre de parcours est activé, au parcours par défaut sinon).
    - L'utilisateur peut modifier les attributs éditables d'un bloc via un dialogue d'édition.
    - L'utilisateur peut supprimer un bloc avec confirmation ; la suppression s'effectue en cascade selon le complément.
    - L'utilisateur peut déplacer un bloc par glisser-déposer (souris, stylet ou tactile) avec alignement sur la grille à la libération du déplacement.
    - Toute création, duplication, modification, déplacement ou suppression de bloc marque la carte, donc le projet, comme modifiés.
- **Périmètre MVP** :
    - Pas de barre d'outils : les actions ne sont gérées que par menu.


## SU004 : Gérer une transition entre blocs
- **Description** : En tant qu'auteur, je peux créer, annoter, modifier ou supprimer une transition entre deux blocs afin de définir les enchaînements de mon récit.
- **Complément** :
    - Une transition est dirigée d'un bloc source vers un bloc cible ; le chaînage est contraint par la matrice des types de blocs : Début → Scène ou Pivot ; Scène → Scène, Pivot ou Fin ; Pivot → Condition ; Condition → Scène ou Fin ; Fin → aucune. Les cycles restent autorisés (par ex. Scène → Pivot → Condition → la même Scène).
    - Il ne peut exister qu'une seule transition par paire ordonnée de blocs.
    - Une transition porte une note textuelle, affichée en infobulle au survol. Elle ne porte pas de condition : la condition structurée est portée par le bloc Condition.
    - Appartenance aux parcours dérivée : une transition appartient à un parcours si et seulement si ses deux blocs y appartiennent.
    - La suppression d'une transition ne supprime aucun rattachement de parcours (l'appartenance aux parcours est dérivée des blocs, RG041) ; elle est indépendante de la suppression des blocs, hormis la cascade définie en SU003.
- **Critères d'acceptation** :
    - L'utilisateur peut initier la création d'une transition depuis le menu « Project » ou le menu contextuel : sélection du bloc source, tracé temporaire suivant le curseur jusqu'au clic sur le port du bloc cible.
    - L'application empêche la création d'une transition en double entre deux blocs déjà reliés, ainsi que toute transition entre deux types de blocs dont l'enchaînement n'est pas autorisé.
    - L'utilisateur peut annoter une transition par du texte libre via un dialogue d'édition.
    - L'utilisateur peut supprimer une transition avec confirmation préalable.
    - Toute création, modification ou suppression de transition marque la carte, donc le projet, comme modifiés.
- **Périmètre MVP** :
    - Pas de barre d'outils : actions par menu uniquement.


## SU005 : Gérer un parcours
- **Description** : En tant qu'auteur, je peux créer, nommer, décrire, dupliquer, activer, définir comme parcours par défaut ou supprimer un parcours afin de définir les fils alternatifs de mon récit.
- **Complément** :
    - Un parcours appartient à une carte narrative ; il possède un identifiant unique au sein de la carte, ainsi qu'un libellé et une note éditables.
    - Chaque carte contient toujours au moins un parcours ; à la création de la carte, un parcours initial est créé, activé et nommé par défaut.
    - Les blocs sont rattachés aux parcours ; un bloc peut appartenir à plusieurs parcours. L'appartenance d'une transition à un parcours est dérivée de ses deux blocs ; celle d'une participation ou d'une relation est dérivée de son bloc d'ancrage.
    - À la création d'un nouveau parcours, celui-ci n'est pas activé : le parcours actif reste inchangé (si le filtre de parcours est désactivé, tous les parcours sont actifs).
    - Tout bloc nouvellement créé est rattaché au parcours actif si le filtre de parcours est activé, au parcours par défaut sinon.
    - La suppression du dernier parcours d'une carte est impossible ; l'application affiche un message explicatif.
    - La séquence de lecture d'un parcours est calculée en profondeur depuis le bloc Début (elle sert à l'aperçu et à l'export).
- **Critères d'acceptation** :
    - L'utilisateur peut créer un parcours depuis le menu « Project » ; le parcours actif reste inchangé.
    - L'utilisateur peut renommer un parcours et modifier sa note via un dialogue d'édition.
    - L'utilisateur peut dupliquer un parcours (nom distinctif, nouvel identifiant ; les rattachements des blocs du parcours source sont copiés).
    - L'utilisateur peut activer un parcours en le sélectionnant dans la liste des parcours ou depuis le menu « Project ».
    - L'utilisateur peut désigner à tout moment le parcours par défaut depuis le menu « Project › Journeys › Set as Default... » ; il n'en existe qu'un seul, et la désignation remplace le parcours par défaut courant.
    - L'utilisateur peut supprimer un parcours avec confirmation préalable, sauf s'il s'agit du dernier ; si le parcours supprimé était celui par défaut, le plus ancien parcours restant le devient.
    - L'utilisateur peut modifier les parcours auxquels un bloc est rattaché, sans pouvoir le retirer de son dernier parcours.
    - Toute opération sur un parcours marque la carte, donc le projet, comme modifiés.
- **Périmètre MVP** :
    - Pas de contrôle de cohérence des parcours (impasses, branches non terminées, Pivot à une seule branche, Fin non atteinte) : fonctionnalité hors MVP.
    - Pas de barre d'outils : actions par menu uniquement.


## SU006 : Visualiser la carte narrative (vue « Parcours »)
- **Description** : En tant qu'auteur, je peux visualiser et naviguer dans l'espace de travail de la carte narrative — la vue « Parcours », graphe des blocs et de leurs transitions — afin de consulter, structurer et valider mon récit.
- **Complément** :
    - L'espace de travail est virtuellement illimité ; la navigation s'effectue au moyen de barres de défilement horizontal et vertical ; la grille d'alignement est toujours visible et active.
    - Un filtre de parcours permet d'afficher soit tous les parcours, soit un parcours sélectionné ; la visibilité suit l'appartenance dérivée (blocs du parcours, transitions dont les deux blocs appartiennent au parcours, participations et relations dont le bloc d'ancrage appartient au parcours). Un filtre agent (Display › Agent, FN039) permet de n'afficher que les blocs auxquels un agent participe ; les deux filtres actifs simultanément s'appliquent par intersection (RG064). Aucun filtre ne s'applique à la vue « Agents » (agents de niveau projet).
    - La position des barres de défilement ne constitue pas une donnée métier et n'est pas conservée entre les sessions.
    - Le zoom est à définir durant la phase de conception.
- **Critères d'acceptation** :
    - L'application s'adapte à la taille de la fenêtre sans perte de fonctionnalité (taille minimale 1280×720).
    - L'utilisateur peut naviguer dans l'espace de travail au moyen des barres de défilement ; l'application reste stable sur un espace de 10 000×10 000 pixels et réactive (sans latence perceptible) pour une carte contenant jusqu'à 100 blocs.
    - Si le filtre de parcours est activé, l'utilisateur peut basculer d'un parcours à l'autre via la liste des parcours ou le menu « Project » ; l'affichage se met à jour instantanément.
    - Les blocs et transitions affichés sont rendus selon leurs coordonnées et leur représentation graphique conservées.
    - Les déplacements de barres de défilement ne marquent pas la carte comme modifiée.
- **Périmètre MVP** :
    - Pas de barres d'outils.
    - Périmètre des vues non acté au-delà du minimum : vue « Parcours » et vue « Preview » (SU010).
    - L'application cible exclusivement les PC sous Windows.
    - Le zoom est à définir en phase de conception.


## SU007 : Exporter la carte narrative
- **Description** : En tant qu'auteur, je peux exporter ma carte narrative sous la forme d'un document autonome en HTML, lisible dans un navigateur standard, afin de valider mon récit et de le partager avec mon équipe.
- **Complément** :
    - L'export de lecture est un document autonome : aucun serveur, aucune connexion Internet, aucune dépendance externe.
    - Il génère un dossier nommé d'après le projet, contenant `index.html` (liens hypertexte vers chaque page de parcours et vers la page des agents) et l'ensemble des pages nécessaires à la navigation hypertexte : une page par parcours (`journey-<id>.html`), une page des agents (`agents.html`) et une feuille de style partagée (`style.css`, référencée en relatif — document autonome hors-ligne) (révisé séance 12, TSK42).
    - L'ordre de déroulement est la séquence de lecture du parcours (calculée depuis le bloc Début), indépendant des positions graphiques.
    - Restitution par bloc : libellé en titre de paragraphe et contenu en corps de texte (libellé seul si le contenu est vide) ; les transitions sont rendues en ligne ; **les agents participants sous le contenu, ligne préfixée « Participations: »** ; **les relations entre agents listées sous leur bloc d'ancrage, chaque ligne préfixée « Relationships: »** (TSK39 4.1/4.2, libellés TSK41 séance 12).
    - Chaque page de déroulement propose un lien de retour vers le sommaire.
    - L'opération d'export ne marque ni la carte ni le projet comme modifiés.
- **Critères d'acceptation** :
    - L'utilisateur peut lancer l'export depuis le menu « Files » (« Files › Export Project... », TSK42 séance 12).
    - Le document généré s'affiche correctement dans les navigateurs standards (Chrome, Firefox, Edge) sans connexion Internet.
    - Une page intermédiaire liste les parcours de la carte ; le clic sur un parcours affiche le déroulement linéaire complet de sa séquence.
- **Périmètre MVP** :
    - L'export de lecture HTML est réalisé via l'entrée « Files › Export Project... » (TSK42, séance 12) ; les entrées « Files › Export Map... » et « Files › Import Map... » restent grisées jusqu'à nouvel ordre.
    - L'import de carte (SU002) et l'échange JSON de cartes/agents entre projets restent **hors périmètre (post-MVP)**.


## SU008 : Gérer les participations agent-bloc
- **Description** : En tant qu'auteur, je peux associer un agent à un ou plusieurs blocs, et réciproquement associer un bloc à un ou plusieurs agents, afin de définir qui intervient à chaque étape de mon récit.
- **Complément** :
    - Un agent est un élément du projet, de type Personnage ou Artefact. Un bloc appartient à une carte narrative. La participation relie un agent à un bloc.
    - La participation est non orientée ; il ne peut en exister qu'une seule par couple (agent, bloc).
    - Appartenance aux parcours dérivée : une participation appartient à un parcours si et seulement si son bloc y appartient.
    - Deux points d'entrée persistants : le menu contextuel d'un bloc dans la vue « Journeys » (« Add Participation ») et l'entrée « Project › Agents › Add Participation » (libellé normalisé séance 12, TSK39 1.3), ainsi que la liste « Agents » du dialogue d'édition du bloc (TSK39 3.1) — cocher associe, décocher dissocie ; les deux points d'entrée modifient la même donnée et se répercutent immédiatement l'un sur l'autre.
    - Les agents participants d'un bloc sont représentés par des badges affichés sur le bloc dans la vue « Parcours ».
    - La suppression d'un agent ou d'un bloc entraîne la suppression en cascade de ses participations.
- **Critères d'acceptation** :
    - L'utilisateur peut associer un agent à un bloc depuis le menu contextuel du bloc dans la vue « Parcours », ou depuis la vue agents ; il peut dissocier depuis l'un ou l'autre point d'entrée.
    - L'utilisateur peut créer un nouvel agent depuis le dialogue d'association et l'associer immédiatement au bloc courant.
    - L'application empêche la création d'une participation en double entre un agent et un bloc.
    - Les participations modifiées depuis une vue sont immédiatement visibles dans l'autre.
    - Tout agent participant à au moins un bloc est visible sous forme de badge sur ce bloc dans la vue « Parcours ».
    - Toute association, dissociation ou création d'agent marque la carte, donc le projet, comme modifiés.
- **Périmètre MVP** :
    - Les participations font partie du MVP.
    - La note portée par une participation n'est pas éditable dans le MVP.


## SU009 : Gérer la vue « Agents » — re-conçue séance 04
- **Description** : En tant qu'auteur, je peux visualiser les agents du projet dans un second espace de travail dédié, sous forme de cartes déplaçables librement (position forcée sur une cellule d'une grille invisible à la libération du déplacement), afin de gérer les agents indépendamment du graphe des blocs.
- **Statut** : acté séance 04 (TSK19b).
- **Complément** :
    - Les agents étant de niveau projet, la vue « Agents » est décorrélée des participations aux blocs ; les filtres (parcours, agent) ne s'y appliquent pas (RG048/RG063).
    - Fond sombre identique à la vue « Journeys », mais habillé de points d'ancrage à la place d'une grille (RG065) ; chaque agent est une carte plus grande qu'un bloc, sans ports, affichant libellé et type, note en infobulle au survol (RG066) ; aucun badge de comptage sur la carte — les participations et relations sont traitées dans d'autres vues.
    - Sélection unique ; menu contextuel aligné sur le menu applicatif (édition, copie, suppression, association à un bloc).
    - Les positions des cartes sont persistées au niveau projet dans les métadonnées graphiques, sans valeur métier (RG067).


## SU010 : Visualiser l'aperçu de lecture (vue « Preview »)
- **Description** : En tant qu'auteur, je peux visualiser dans l'application un aperçu de lecture de ma carte narrative (vue « Preview »), afin de valider mon récit avant de le partager.
- **Statut** : conception actée (TSK37, séance 11) — voir `docs/conception/05_preview-FR.md`.
- **Comportement** :
    - La vue « Preview » (renommée depuis « Export » : vue, menu View, objets et scripts du code) fait partie du périmètre MVP minimal.
    - Aperçu en lecture seule ; liens hypertexte internes au document (ancres à scroll passif uniquement, aucun effet sur l'état de l'application) ; régénéré à chaque bascule sur la vue **et** après chaque modification du modèle si la vue est déjà active ; jamais en arrière-plan.
    - Rendu dynamique selon les filtres actifs (Journey et/ou Agent — RG048/RG063/RG064 ; RG047 inchangé : désactivés à l'ouverture, non persistés, ne marquent rien modifié) ; le panneau latéral de filtres fait partie de la vue (même version que la vue « Journeys »).
    - Sections restituées : a) projet (`lb`) ; b) liste des agents, liens vers g) ; c) carte (`lb`) ; d) liste des parcours, liens vers e) ; e) parcours : séquence des blocs depuis Start (ordre RG044), chaque bloc avec `lb`, `typ`, `content`, note en infobulle, puis sous chaque bloc les relations qui y sont ancrées (lb agents 1 et 2, `typ`, `content`, note en infobulle) — l'« état des relations » est ainsi restitué sous chaque bloc d'ancrage, sans section finale séparée ; f) orphelins : blocs sans aucune transition entrante ni sortante ; g) agents du projet (`lb`, `typ`, `content`, note en infobulle).
    - Parcours incomplets : après le flux depuis Start, les branches non jointes au Start sont restituées marquées (aucun bloc du parcours n'est omis — repli RG044).
    - La visualisation de l'aperçu et l'application des filtres ne marquent ni la carte ni le projet comme modifiés.
    - L'export sur fichier (SU007/FN013, « Files › Export Map... ») reste hors MVP et grisé ; la coexistence « Preview » (vue in-app) / « Export Map » (fichier, post-MVP) est assumée.


## SU011 : Gérer un état de relation
- **Description** : En tant qu'auteur, je peux créer, annoter, modifier ou supprimer un **état de relation** — maillon d'une relation entre agents — défini par un libellé, un type d'état, une note, un contenu, un bloc d'ancrage et les agents y participant, afin de suivre l'évolution des relations au fil du récit.
- **Complément** :
    - Une relation entre agents est la **chaîne de ses états** ; elle peut impliquer **plusieurs agents** — les agents participant à un état sont choisis à la création et modifiables à l'édition.
    - Le **type d'état** est lu dans la liste des types d'état définie en configuration : initial, evolution, pivot, condition, final.
    - L'état est **obligatoirement ancré à un unique bloc narratif** ; selon le type d'état (règles de gestion) : l'état initial est ancré au bloc Début de la carte, l'état final au bloc Fin du parcours concerné ; l'ancrage des autres types d'état sera décidé ultérieurement.
    - L'appartenance aux parcours est **dérivée** : un état appartient à un parcours si et seulement si son bloc d'ancrage y appartient.
    - La suppression d'un agent entraîne la suppression de ses participations aux états de relation ; celle d'un bloc entraîne la suppression en cascade des états qui y sont ancrés et de leurs transitions.
    - Toute création, modification ou suppression d'un état marque la carte, donc le projet, comme modifiés.
- **Critères d'acceptation** :
    - L'utilisateur peut créer un état depuis le menu « Project » ou le menu contextuel de la vue « Relationships » : choix du type d'état, du bloc d'ancrage, des agents participants, saisie du libellé, de la note et du contenu.
    - L'utilisateur peut modifier un état (type, bloc d'ancrage, agents participants, libellé, note, contenu) via un dialogue d'édition.
    - L'utilisateur peut supprimer un état avec confirmation préalable.
    - L'application applique les règles d'ancrage selon le type d'état (initial → bloc Début, final → bloc Fin du parcours).
- **Périmètre MVP** :
    - Les états de relation (modèle + liste des types d'état en configuration) font partie du MVP.
    - La vue dédiée (SU012) est initialisée séparément.


## SU013 : Gérer une transition entre états de relation
- **Description** : En tant qu'auteur, je peux créer, annoter, modifier ou supprimer une **transition entre deux états de relation**, afin de constituer l'enchaînement initial → … → final de chaque relation.
- **Complément** :
    - La transition est dirigée (état source → état cible) ; des embranchements sont possibles aux états pivot/condition, mais la **séquence d'états d'un parcours donné est linéaire et sans cycle**.
    - La suppression d'un état entraîne la suppression en cascade de ses transitions.
    - Toute création, modification ou suppression d'une transition marque la carte, donc le projet, comme modifiés.
- **Critères d'acceptation** :
    - L'utilisateur peut créer une transition depuis le menu « Project » ou le menu contextuel de la vue « Relationships » : choix de l'état source et de l'état cible, saisie d'une note.
    - L'utilisateur peut modifier une transition via un dialogue d'édition.
    - L'utilisateur peut supprimer une transition avec confirmation préalable.
    - L'application empêche la création d'un cycle dans la séquence d'états d'un parcours.
- **Périmètre MVP** : les transitions entre états de relation font partie du MVP.


## SU012 : Visualiser la vue « Relationships »
- **Description** : En tant qu'auteur, je peux visualiser dans un espace de travail dédié les états de relation de la carte narrative sous forme de cartes reliées par des transitions d'état — comme la vue « Journeys » affiche les blocs narratifs reliés par des transitions — chaque carte portant en badge son bloc d'ancrage, afin de suivre l'évolution des relations au fil du récit et des parcours.
- **Complément** :
    - La vue « Relationships » affiche une **carte par état de relation** (libellé, type lu dans la liste des types d'état définie en configuration, note) ; les **transitions entre états** relient les cartes selon l'enchaînement initial → … → final de chaque relation.
    - Chaque carte affiche en **badge le bloc d'ancrage** de l'état (indicateur d'ancrage défini ou non) ; les agents participant à l'état sont consultés et modifiés via le dialogue **Edit** de l'état.
    - Navigation croisée : depuis « Relationships », « Voir dans la vue Journeys » bascule vers « Journeys » et met le focus sur le bloc d'ancrage de l'état (FN032 ; état visuel temporaire RG056).
    - Appartenance aux parcours **dérivée** : un état est affiché si et seulement si son bloc d'ancrage appartient aux parcours visibles sous le filtre de parcours actif (RG048) ; avec « Tous les parcours », tous les états sont affichés.
    - **Filtre agent (dual selon la vue)** : dans « Relationships », il agit directement sur les **agents associés aux états** — il ne conserve que les séquences d'états contenant au moins un état associé à l'agent filtré (les transitions entre états conservés restent affichées) ; dans « Journeys », il agit sur les participations des agents aux blocs (inchangé).
    - La matrice agent × agent et le panneau latéral de séquence de blocs disparaissent.
- **Périmètre MVP** : la vue « Relationships » ainsi revue fait partie du MVP.
