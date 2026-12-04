# Nuvio Ultimate FR

Collection Nuvio en français avec des visuels animés cohérents.

## Catégories personnalisées
- Actuellement au cinéma
- Films récents
- Séries récentes
- Populaires
- Les mieux notés
- Films et séries français
- Marvel — Ordre chronologique

Les images sont générées dans `assets/`, et le fichier importable dans `Nuvio-Ultimate-FR.json`.

## Actuellement au cinéma

Dans Nuvio, ajoutez [le manifeste Catalogue FR](https://nuvio-assets.xnzxflix.workers.dev/manifest.json) via **Paramètres → Contenu et découverte → Addons**, puis importez [la collection à jour](https://raw.githubusercontent.com/quentinhlxx/Nuvio-Ultimate-FR/main/Nuvio-Ultimate-FR.json). La catégorie affiche le catalogue « En ce moment » de Catalogue FR, alimenté par les films en cours de diffusion en France selon TMDB. Aucune clé personnelle n'est nécessaire pour cette catégorie.

## Publication
Le dépôt doit être **public** pour que les URLs `raw.githubusercontent.com` soient accessibles à Nuvio.
Les ressources sont générées par GitHub Actions à partir de `scripts/generate_assets.py`. 
