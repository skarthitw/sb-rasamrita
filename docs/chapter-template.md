# Reusable chapter engine

Use `src/components/ChapterReading.astro` for new chapters, `ChapterWorkspace.astro` for section navigation, `VerseAtlas.astro` for verse links, and `VerseReading.astro` for individual study pages. Existing Golden Chapter remains unchanged.

## Required chapter data

Reference, title, description, verse count, local verse route prefix, Vedabase chapter URL, highlighted verse numbers, research status, and navigation groups. Supply only groups with actual rendered section IDs. Overview and research content are supplied through slots, allowing chapter-specific narratives, diagrams, personalities, conversations, philosophy and quizzes without generic filler.

## Publication gates

- Confirm verse count and combined passages against original source.
- Generate every local verse route before publishing its atlas.
- Provide unique passage observations and reflections; label editorial material.
- Include purport and supporting-source records only when available; distinguish exact references from work-level mentions.
- Verify all local anchors and routes, run Astro checks and build, then inspect rendered desktop and mobile pages.
- Keep source validation and artwork permissions separate from technical readiness.

Next candidate: ŚB 1.2. No chapter content or routes are published until its source data is prepared. Do not treat the template as completed scriptural research.
