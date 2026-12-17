# Collection Komiya

Suivi de collection des cartes Pokémon illustrées par Tomokazu Komiya (même principe que Mon Pokédex TCG).

- `index.html` : l'app, un seul fichier, données incluses.
- `tools/build_data.py` : relevé des cartes françaises et des prix depuis TCGdex.
- `tools/extra_cards.py` : ajoute les cartes absentes de TCGdex FR (sorties hors de France, exclusivités japonaises), vérifiées sur Bulbapedia.
- `tools/assemble.py` : reconstruit `index.html` depuis `tools/template.html`, le CSS de Mon Pokédex et `tools/komiya.json`.
