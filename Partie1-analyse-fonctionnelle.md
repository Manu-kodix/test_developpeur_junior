1 - Approche global:

	* Déscription de la décomposition du problème

	Etape 1: Réception de l'image, la où je fais l'importation et verification (taille, format) et stockage dans le système
	Etape 2: Traitement de l'image, reduire la taille,les bruits ou même de convertir en couleur exploitable 
	Etape 3: Détection et calcul des couleur, la où on fait l'analyse des pixel, le regroupement des couleurs et le calcul de surface
	Etape 4: calcul d'estimation du fil et du temps et les coùt selon les données du client comme par exemple coût de la main d'oeuvre
	Etape 5: Résultats 

	* Principales briques du système
	pour résoudre ce problème il faut avoir une outils ou langage capable de faire toutes les étapes ci-déssus comme par exemple:
	langage python avec des modules nécessaire pour l'import d'image, analyse des couleurs, calculs et affichage

2 - Model de données

	* Modèle de données

	- Image_de_broderie : id, nom, largeur_image, hauteur_image, resolution, date_creation
	- Couleur : id, code_rgb, nom
	- Surface_couleur: id, image_id, couleur_id, nombre_pixel, surface
	- Information_configuration : id, image_id, longueur_fil, temps_estimer, cout_estimer

	* Champ nécessaires 

	- Image_de_broderie : 
	id: de type entier ayant comme rôle d'itentifiant unique
	nom: type chaine de caractère ayant comme rôle le nom du projet
	largeur_image: de type nombre réel pour avoir une largeur réel
	hauteur_image: de type nombre réel pour avoir une hauteur reél
	resolution: de type entier pour avoir la resolution
	date_creation: de type datetime pour avoir une date et heure d'importation de l'image

	- Couleur : 
	id: de type entier ayant comme rôle d'itentifiant unique
	code_rgb: type chaine de caractère pour le code couleur rgb
	nom: type chaine pour rôle nom du couleur

	- Surface_couleur: 
	id: de type entier ayant comme rôle d'itentifiant unique
	nombre_pixel: type entier avec rôle nombre de pixels
	surface: type nombre réel pour avoir le surface calculée

	- Information_configuration : 
	id: de type entier ayant comme rôle d'itentifiant unique
	longueur_fil: type nombre réel pour la longueur réel du fil
	temps_estimer: type nombre réel pour avoir le temps estimé
	cout_estimer: type entier pour le coût estimé

	* Relation

	Image_de_broderie possède plusieur surface_couleur
	Une couleur peut apparaitre des plusieurs images
	une image_de_broderie a une seule estimation

	* Règles métier / validation

	- Surface doit être > 0
	- Largeur et hauteur > 0
	- Couleur doit être une RGB valide
	- Calcul d'estimation peut faire si l'analyse est terminé

3 - Obstacles potentiels et risques

	* l'image pose un problème si elle est floue ou trop petite
	solution : message d'avertissement pour avertir que l'image n'est pas fiable

	* Mélange de couleur si deux couleur très proche entraine une détection de couleur different
	solution : regroupement avec seuil de tolérance ou bien appliquer des algorithme IA pour regler ça

	* Analyse de pixel lente à cause d'une grande image
	solution : redimensionner l'image
