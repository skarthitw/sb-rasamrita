# Śrīmad-Bhāgavatam Rasāmṛta

**Relish · Research · Explore · Remember · Share**

A public-oriented, scripture-first Śrīmad-Bhāgavatam discovery platform. Built using [Astro](https://astro.build/) with Markdown/JSON content and GitHub Pages deployment.

## What is included in the first pilot

- Devotional homepage with five experience pathways
- All twelve cantos in the explorer (chapters are marked *planned* until researched)
- Chapter study prototype for ŚB 1.7, with exact Vedabase links and source-vs-analysis labels
- Personality explorer and thematic connections
- Browser-based quiz and remembrance tools
- Client-side search of the researched pilot entries
- Research standards, source-linked knowledge entities, and GitHub Actions checks

**Editorial status:** prototype. Sample summaries and interpretations are editorial explanations, not quotations from Śrīla Prabhupāda. No BBT painting or copyrighted scripture text has been reproduced.

## Run locally

Requires Node.js 22+.

```bash
npm install
npm run dev
npm run check
npm run build
```

## Deploy on GitHub Pages

1. The repository must be eligible for GitHub Pages on your account. For a publicly accessible free-hosted site, change visibility to **Public** (Settings → General → Danger Zone). Review the repository before doing so.
2. Settings → Pages → Build and deployment → Source: **GitHub Actions**.
3. Push to `main` and inspect the **Deploy Astro site to GitHub Pages** workflow.
4. Once deployment succeeds, visit [https://skarthitw.github.io/sb-rasamrita/](https://skarthitw.github.io/sb-rasamrita/).

The configured base path is `/sb-rasamrita/`. If migrating to a custom domain, update `astro.config.mjs` and the base path before deploying.

## Content schema

`src/data/library.ts` holds the typed content entities. Every published scriptural claim must link to a valid source; study notes should distinguish directly grounded facts from editorial insights. Unreviewed entries remain labeled as pilots. Study progress is stored only in the visitor's browser.

## Project priorities

1. **Relish** — evocative original narration, devotional mood.
2. **Research** — verse-level traceability, careful source classification.
3. **Explore** — thematic and personality connections.
4. **Remember** — quizzes and recall.
5. **Share** — stable links to individual studies.

## Copyright and editorial care

Link to Vedabase for source translations and purports rather than copying copyrighted text. Obtain permission before publishing BBT paintings or extensive quotations. Do not attribute AI-generated reflections to Śrīla Prabhupāda. Provide an editorial correction mechanism before public launch.
