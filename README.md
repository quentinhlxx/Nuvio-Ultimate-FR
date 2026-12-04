# Nuvio Ultimate FR

Collection Nuvio en français avec des visuels animés cohérents.

## Catégories personnalisées
- Actuellement au cinéma
- Films récents
- Séries récentes
- Populaires
- Les mieux notés
- Films et séries français
- Marvel — Ordre narratif

Les images sont générées dans `assets/`, et le fichier importable dans `Nuvio-Ultimate-FR.json`.

## Actuellement au cinéma

Dans Nuvio, ajoutez [le manifeste Catalogue FR](https://nuvio-assets.xnzxflix.workers.dev/manifest.json) via **Paramètres → Contenu et découverte → Addons**, puis importez [la collection à jour](https://raw.githubusercontent.com/quentinhlxx/Nuvio-Ultimate-FR/main/Nuvio-Ultimate-FR.json). La catégorie affiche le catalogue « En ce moment » de Catalogue FR, alimenté par les films en cours de diffusion en France selon TMDB. Aucune clé personnelle n'est nécessaire pour cette catégorie.

## Marvel — Ordre narratif

Installez [l’addon Marvel](https://raw.githubusercontent.com/quentinhlxx/Nuvio-Ultimate-FR/main/addon/manifest.json) dans Nuvio, puis réimportez la collection. Les 45 titres d’origine suivent l’ordre de visionnage de la [chronologie Marvel](https://www.marvel.com/articles/movies/mcu-timeline-order-disney-plus). *Spider-Man: Brand New Day* est placé à la fin du dossier selon la [description de Sony](https://ceema.sonypictures.com/mena/movies/spider-man-brand-new-day), qui situe le film quatre ans après *No Way Home*. Les dates de sortie des fiches de Catalogue FR restent disponibles dans le catalogue. La commande `python scripts/update_marvel_catalog.py` actualise ces fiches dans l’ordre défini par le script.

## Publication
Le dépôt doit être **public** pour que les URLs `raw.githubusercontent.com` soient accessibles à Nuvio.
Les ressources sont générées par GitHub Actions à partir de `scripts/generate_assets.py`. 
