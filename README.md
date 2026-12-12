# Collection Komiya

Suivi de collection des cartes Pokémon françaises illustrées par Tomokazu Komiya (même principe que Mon Pokédex TCG).

- `index.html` : l'app, un seul fichier, données incluses.
- `tools/build_data.py` : relevé des cartes et prix depuis TCGdex.
- `tools/assemble.py` : reconstruit `index.html` depuis `tools/template.html`, le CSS de Mon Pokédex et le relevé.
