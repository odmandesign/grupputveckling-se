# grupputveckling.se

Statisk hemsida på GitHub Pages. Allt som pushas till `main` går live.
Formulären skickas via Web3Forms.

## Innehåll
- `index.html`: startsidan. All text ligger direkt i HTML:en, så att sökmotorer och AI-tjänster kan läsa den utan JavaScript. Lägg inte text i skript.
- `tools/sidor.py`: texten på undersidorna.
- `tools/bygg.py`: kör `python3 tools/bygg.py` efter ändringar i någon av dem. Det bygger undersidorna, strukturerad data, `sitemap.xml` och `llms.txt`.

`PUBLICERA_SIDOR` i `tools/bygg.py` styr om undersidorna är publicerade eller bara i testläge (noindex).
