# Epistecnica Documentation

> One hub for the project's corpora — **notes**, **courses**, **documents** — under one guide-first entry page.

The project's philosophia guides — *Artium Epistemicarum et Operis* and
*Artium Technicarum et Operis* — are the canonical schema owners. Epistecnica
foregrounds them, hosts the local **EES** atlas (Epistemic Element
Set) as their local companion, and serves the written corpora: notes, courses,
and documents, each a catalog + viewer over a local markdown corpus with a
generated JSON index.

The ontology graphs (**Epistemica**, **Tecnica**) no longer live here: they
moved to the external **Autoregia Personal Knowledge System**
(`http://localhost:8088/pks/`). The hub links to it from its index, and adds a
**autoregia index** (`http://localhost:8088/pks/`) — the master index the
corpus belongs to.

## Layout

```
Epistecnica/
├── src/app/index.html    # The hub — guide-first entry page (served at /)
├── src/app/docs.html     # Site documentation (served at /docs)
├── bin/serve.py          # Combined server: hub + /corpus/notes + /corpus/courses + /corpus/documents + /glossarium/ + /qa/
├── bin/envutil.py        # .env loader
├── spec/                 # General spec + shared design system
├── docs/                 # Documentation hub (README mirrors this file)
├── src/corpus/notes             # Notes corpus + catalog/viewer (served at /corpus/notes)
├── src/corpus/courses           # Courses corpus + catalog/views (served at /corpus/courses)
├── src/corpus/documents         # Documents corpus + catalog/viewer (served at /corpus/documents)
├── src/glossarium/       # Lexical corpus + catalog/term view (served at /glossarium/)
└── src/qa/               # Q/A log + catalog/entry view (served at /qa/)
```

## Architecture in one paragraph

One stdlib Python server (`bin/serve.py`) serves everything. There is no
database behind it: the browser only talks to this server, and the
notes-catalog pins live in the browser (`localStorage`). The old `/{ds}/api/*`
graph endpoints, their `layout` docs, and the offline layout/seed scripts left
with the subprojects.

## Surfaces

| URL | What |
|-----|------|
| `/` | Hub: a flat link index over the corpora and the reference surfaces |
| `/docs` | Site documentation (this content, rendered) |
| `/corpus/notes` | Notes: searchable catalog (`index.html`), markdown viewer (`view.html?p=<corpus>/<path>`, section deep link `&toc-item=<slug>`), corpus (`data/**.md`) |
| `/corpus/notes/epistemica/ees.html` | The EES atlas (local companion to the guide) |
| `/corpus/notes/epistemica/validation/atlas/pvalue.html` | The P-Value Atlas: playground over the null laws — pick, parameterize, move `t_obs`, read the live tails and Monte Carlo calibration |
| `/corpus/notes/epistemica/playground/index.html` | The playground index: one card per interactive notebook, grouped under *Estimation & statistics* (approximation, PCA, burstiness, central tendency, standard deviation) and *Geometry* (rotation, trigonometric, hyperbolic); the book icon opens the corpus note, `▶ play` runs the notebook |
| `/corpus/notes/social/representation/technical-scientific-facet-temporal-representation.html` | Temporal facet representation: select China (c. 2070 BCE–2026), the United States (1600–2026) or Japan (1600–2026) and a technical/scientific/joint facet; the view derives the periods, actors and actor lineage from the two stores’ time-tagged entities |
| `/corpus/courses` | Courses catalog, course view (`course.html?c=`), lecture view (`lecture.html?l=`) |
| `/corpus/documents` | Documents catalog (`index.html`) + viewer (`document.html?d=`) |
| `/epistemica/`, `/tecnica/` | **302** → `/corpus/notes/epistemica/ees.html` (graphs moved to the Autoregia PKS) |
| `/glossarium/` | Lexical corpus: catalog, term view (`?t=<slug>`), lookup index and select-a-word popup |
| `/qa/` | Q/A log: catalog and entry viewer (`?id=<qa-id>`) |
| `/api/health` | Liveness probe for the service |

## Data backend

None — every surface is static file serving, and the notes-catalog pins are
browser-local (`localStorage`), so the deployment needs no database. `.env`
(gitignored; copy `.env.example`) only carries repo-local configuration (the
deploy port).

## Run

```sh
cp .env.example .env        # optional: repo-local config
make run                    # dev server on http://localhost:8010 (no docker)
python3 bin/serve.py        # same server directly, port 8000
```

`make check` runs the verification battery (py_compile all servers + index
builders).

## External index

The master index lives in **Autoregia**, the Personal Knowledge System; the
lexical corpus and the Q/A log are served locally:

- Autoregia / PKS — `http://localhost:8088/pks/`
- Glossarium — `/glossarium/` (local)
- Q/A log — `/qa/` (local)

## Deployment

CI (`.github/workflows/deploy.yml`) builds one combined image on every push to
`main` and pushes it to GHCR as `ghcr.io/dbremont/epistecnica:latest`.

On the server:

```sh
make deploy-server       # production: pull the GHCR image, run it
make deploy-epistecnica  # dev/testing: docker build this repo, run the local image
                         # (deploy-local is an alias)
```

Both targets run the same container (`make help` lists all targets):

- One container (`epistecnica`), `--network host`, port **8000** by default
  (`make deploy-server EPISTECNICA_PORT=<port>` to override; `.env`'s
  `EPISTECNICA_PORT` also applies).
- The repo's `.env` is mounted read-only at `/srv/.env`.
- This replaces the two former deployments (`ghcr.io/dbremont/tecnica` on :8000
  and `ghcr.io/dbremont/epistemica` on :8010). Retire those containers on the
  server; the old repositories remain on GitHub untouched as archives.
- Don't run `make deploy-server` before CI publishes: compare
  `docker manifest inspect -v ghcr.io/dbremont/epistecnica:latest` digests
  before/after. `gh` CLI is not installed on the server; use the public GitHub
  API or registry digests.

## Notes

The written corpus lives in `src/corpus/notes` — plain markdown, kebab-case
filenames (convention in `src/corpus/README-notes.md`). Rebuild the search index after
any corpus edit:

```sh
make notes-index
```

Browse at `/corpus/notes` (catalog: search + section facets) and
`/view.html?p=notes/technica/pto/zsh.md` (viewer, rendered on the fly). Markdown
files are **notes**; self-contained hand-authored HTML pages are **live notes**
— indexed and searchable, linked directly and co-located with their companion
note (e.g. `/corpus/notes/technica/cto/lib/concurrent-map.html`). Live notes use
the same viewer frame and philosophia shell as regular notes (recipe in
`docs/live-note-chrome.md` §7–§8).

Every viewer builds its sidebar table of contents from the `h2`/`h3` headings
and gives each one a stable slug id (`#sec-<slug>`). Picking a section writes
`toc-item=<slug>` into the URL, so a section can be linked or copied directly:
`/view.html?p=notes/epistemica/ees.md&toc-item=formulation` (a plain
`#sec-formulation` hash opens the same section). The parameter works the same
way in the course, lecture, and document viewers.

## Specs & docs

- [`spec/spec.md`](spec/spec.md) — general spec: scope, system architecture, contracts, roadmap.
- [`spec/design.md`](spec/design.md) — the shared design system (tokens, typography, layout, motion).
- `AGENTS.md` — operating notes for coding agents.

## References

- [Philosophia Artium Technicarum et Operis](https://www.notion.so/Philosophia-Artium-Technicarum-et-Operis-355c0f5171ec808b82f8d7a85e8134cd?source=copy_link)
- [Modelling Modelling](https://www.notion.so/Framework-334c0f5171ec803e8cfbe7f0bc02c575?source=copy_link)
- [Affirmation Space](https://www.notion.so/Affirmation-Space-336c0f5171ec80928f75ddbde09d7121?source=copy_link)
- [Algorithms](https://github.com/dbremont/algorithms)
