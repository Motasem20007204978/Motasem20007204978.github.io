# Keeping everything in sync

One fact, one source, then copy outward. Never edit a platform first.

| Order | Place | What lives there |
|---|---|---|
| 1 | Project repo README | what the project does, screenshots in `docs/` |
| 2 | CV repo (`Motasem20007204978/CV`) | YAML source, then the PDFs built from it |
| 3 | This site | `projects.html`, `services.html`, `about.html`, images in `assets/img/` |
| 4 | Profile README (`Motasem20007204978/Motasem20007204978`) | headline and links to the site |
| 5 | Platforms | Khamsat, Mostaql, Forlanso, LinkedIn, X |

## New project

- [ ] README with screenshots in the repo
- [ ] Add it to the CV YAML and rebuild the PDFs
- [ ] Add its details page in `tools/make_projects.py`, then run `make_en.py` followed by `make_projects.py`
- [ ] Add a card to `projects.html` and to the home page if it is a highlight
- [ ] Add it to the profile README if it is pinned
- [ ] Update the platform profiles that list projects

## New service or price change

- [ ] Edit the draft in the Project notes (`khamsat/`), not on Khamsat first
- [ ] Update the card in `services.html`
- [ ] Publish or edit on Khamsat, then copy the same price and days to Mostaql and Forlanso

## Rules

- Show a number or claim only if you can prove it. Draft prices are marked draft until published.
- Employer work (Dawak, Chmala, TechCare) and client work (Leads, Food Delivery) appear at architecture level only, with no client data.
- Service drafts are kept out of this public repo until they are published.

## English edition

The Arabic pages are the source. After ANY change to an Arabic page, run `python3 tools/make_en.py` and commit the regenerated `en/` folder. New Arabic text needs a pair in `EXTRA` inside `tools/make_en.py` (the script prints any Arabic left over in the English output).
- Client reviews on the home page are quoted word for word from Khamsat (`data-keep` blocks are not translated by `make_en.py`).
