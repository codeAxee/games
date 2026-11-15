# CodeAxee — Games & Apps

Public landing pages for CodeAxee's games and apps. Live at **https://codeaxee.github.io/games/**.

| Page | Platform | Status |
|---|---|---|
| [Block Bloom](https://codeaxee.github.io/games/block-bloom/) | Android | Live on Google Play |
| [Sky Stacker](https://codeaxee.github.io/games/sky-stacker/) | Android | Live on Google Play |
| [Hollowtongue](https://codeaxee.github.io/games/hollowtongue/) | Android | Closed testing |
| [AntapexAI](https://codeaxee.github.io/games/antapexai/) | Android · App | Coming soon to Google Play |
| [HASNA](https://codeaxee.github.io/games/hasna/) | Android · App | Closed testing |
| [Ricochet](https://codeaxee.github.io/games/ricochet/) | Web | Playable at https://codeaxee.github.io/ricochet/ |
| [Survivor Arena](https://codeaxee.github.io/games/survivor-arena/) | Android | In development |
| [Neon Heist](https://codeaxee.github.io/games/neon-heist/) | Android | In development |
| [Block Bloom Web](https://codeaxee.github.io/games/block-bloom-web/) | Web | In development |

## How the site is built
Static HTML/CSS on GitHub Pages. Every page is generated from the data in `tools/build.py`:

```
python tools/build.py          # writes index.html and <slug>/index.html for every entry
```

- To change text, status or highlights, edit the entry in `APPS` (current apps) or `MORE` (older projects) and rebuild.
- Images live in `img/<slug>/`: `icon.webp`, `feature.webp` (1024×500) and `s1.webp`, `s2.webp`… (screenshots).
  Current apps use their Play Store art. `tools/make_banners.py` draws the feature banners for Ricochet, Survivor Arena and Block Bloom Web.
- Styles: `site.css`. Fonts: Geist (OFL), in `fonts/`.
- The older `*.png`/`*.jpg` images and `shared.css` are no longer used by the pages; they are kept because other READMEs link to them.
