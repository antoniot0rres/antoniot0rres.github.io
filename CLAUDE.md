# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

A single-page personal site: a full-screen photograph with a WebGL depth-parallax effect, a name and a small menu. All HTML, CSS, JavaScript and shaders live in `index.html`, which loads the images next to it. There are no dependencies or package manager, and fonts come from Google Fonts.

GitHub Pages builds the root of `main` with Jekyll. `_config.yml` keeps `CLAUDE.md` and `README.md` off the published site; other files are published unless listed there under `exclude` (Jekyll already skips names starting with `.` or `_`).

## Development

There is no build, lint or test step. To check a change, serve the repo root over HTTP (command under "Decisões do projeto") and open http://localhost:8000. Opening `index.html` from disk does not work, because the browser refuses `file://` images as WebGL textures.

The renderer has separate paths, so check each one a change can reach:

- desktop pointer, including the idle drift
- touch screen in portrait (browser device emulation)
- `prefers-reduced-motion: reduce`
- the static fallback, used without WebGL or when the shaders fail to build

## Architecture

- **`CONFIG`** (top of the script) is the editing surface: photo, depth map, alt text, About text, menu links and effect tuning. The script fills the About paragraph, the links and the canvas `aria-label` from it, overwriting the `aria-label` written in the markup. The page title, meta description and `<h1>` name are in the markup only.
- **Photo and depth map are a pair.** Both are sampled with the same UV, so they need identical framing and aspect ratio; the depth map can be smaller (now 1200x669 against 2400x1339). White is near, black is far, and only the red channel is read. A new photo needs a new depth map (the repo has no tool to generate one), a new `imageAlt`, and possibly a different `focus`. The static fallback shows the photo alone.
- **Shader.** The fragment shader cover-fits the photo, then walks 44 depth layers from near to far and keeps the first hit, so near objects cover what is behind them. `uOffset` is the eased eye position; `uPan` is non-zero only in panorama mode.
- **Coupled constants.** `zoom = 1 + strength * 1.35` hides the picture edges, and the panorama limit `maxPan` subtracts `strength * 0.65`. After changing `strength` or the offset maths, check the edges.
- **Textures** are not power-of-two, so under WebGL 1 they must keep `CLAMP_TO_EDGE` wrapping and no mipmaps.
- **Input modes**, re-evaluated every frame:
  - Default: the pointer position sets the eye position. It recentres when the pointer leaves or the window loses focus, and drifts after 3.5 s idle (`idleDrift`).
  - Panorama (coarse pointer and portrait): the photo fills the height, a finger drag slides along it with inertia, a slow sweep starts after 5 s idle, `#scrub` shows the position, and the eye position follows the pan.
  - Reduced motion halves `strength` and disables the drift and the sweep.
- **Menu icons** are CSS masks filled with the `--icon` colour, so only their alpha matters. Each link's `size` is hand-tuned so the marks look equally heavy.
- `[hidden] { display: none !important; }` is needed because component rules such as `#about { display: grid }` would otherwise override `hidden`.

## Decisões do projeto

- Site pessoal "António Torres", publicado em GitHub Pages (org antoniot0rres) no domínio https://antoniotorres.eu, definido no ficheiro `CNAME`; antoniot0rres.github.io redireciona para lá. O DNS está no INWX. Nunca trabalhar diretamente em main: fazer as alterações num branch, testar localmente (comando no fim desta secção), abrir um PR e só depois fazer merge. O merge (ou qualquer push para main) é que publica.
- Efeito: parallax de profundidade estilo "drag" sobre uma foto. No desktop é controlado pelo rato; em telemóvel ao alto, por toque. Sem tracking por câmara. Forte mas não exagerado; a imagem tem o máximo destaque; tudo discreto e simples.
- Rejeitado: reescrita com camadas planas rígidas (linhas partidas) e mapa de profundidade achatado. Os fios da planta pendurada movem-se com o plano da frente.
- Menu: "About" é o único item de texto. Os links são logos pequenos e cinzentos, por esta ordem: LinkedIn (linkedin.com/in/antoniot0rres), Instagram (instagram.com/antoniot0rres), errocrasso.cc, allroutes.app.
- A foto tem de poder ser trocada facilmente.
- O texto do About é escrito por mim: nunca o inventes.
- O repo é público: nada de segredos, dados pessoais ou ficheiros que eu não queira publicar.
- Testar localmente com: `py -m http.server 8000`
