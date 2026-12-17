# Śrīmad-Bhāgavatam Rasāmṛta

**Relish · Research · Explore · Remember · Share**

A scripture-first interactive Śrīmad-Bhāgavatam discovery platform, built with Astro for GitHub Pages.

## First pilot delivered

- Editorial devotional homepage and five experience modes
- Twelve-canto explorer with research statuses
- Golden Chapter pilot: ŚB 1.7, with six interactive study modes
- Searchable personality, theme and discovery entries
- A clickable introductory knowledge graph
- Four-question source-linked remembrance quiz
- Research standards and GitHub Pages deployment workflow

**Research status:** The chapter articles and quiz are pilot materials. They are not a fully verified verse-by-verse study. Primary scripture is linked to Vedabase. Editorial interpretation is explicitly distinguished from authoritative quotations. No copyrighted BBT artwork is included.

## Local development

Requires Node.js 22 or newer.

```bash
npm install
npm run dev
npm run check
npm run build
```

## Publish to GitHub Pages

1. Review this repository before making it public.
2. For free public GitHub Pages hosting, make the repository **Public** in Settings → General → Danger Zone (if appropriate for your account and project).
3. Open Settings → Pages and select **GitHub Actions** under Build and deployment.
4. Review the `Deploy Astro site to GitHub Pages` workflow in the Actions tab.
5. Once deployment succeeds, the project site is expected at **https://skarthitw.github.io/sb-rasamrita/**.

A private repository may require a paid plan for Pages. If publishing is blocked, check repository visibility and GitHub Pages eligibility. The repository currently configures the base path `/sb-rasamrita/`.

## Structure

- `src/pages/` — public routes and interactive experiences
- `src/data/library.ts` — initial content entities and source references
- `src/layouts/Base.astro` — shared site navigation and layout
- `public/styles.css` — visual system
- `docs/research-policy.md` — editorial standards
- `.github/workflows/deploy.yml` — automatic static deployment

## Editorial commitments

Every factual scriptural claim requires a source. Quotes must be exact and verifiable. Do not publish BBT illustrations or large portions of Vedabase translations and purports without the necessary permissions. Full chapter validation must occur before labeling studies as authoritative.

## Next steps

1. Confirm a successful Astro build and GitHub Pages publication.
2. Deepen ŚB 1.7 with carefully audited purports and verse-level research.
3. Add a visual personality page and richer cross-canto explorer.
4. Establish a review and correction process for public contributions.
