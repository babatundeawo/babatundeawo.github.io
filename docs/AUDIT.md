# Audit, 31 December 2026

## Product
A static personal portfolio for collaborators, schools and students. Main journeys: read the profile, browse and filter projects, open a case study or live project, view credentials and resume, send a message.

```mermaid
flowchart LR
  D[scripts/ + data/projects.json] -->|generate.py| H[HTML pages]
  H -->|build.mjs, check-site.mjs| P[GitHub Pages]
  P --> V[Visitor browser]
  V -->|contact form only| F[FormSubmit]
```

Trust boundary: the site has no server, database or sign-in of its own. The only visitor data leaves through the contact form to FormSubmit.

Map: `scripts/pages.py` (content), `scripts/shell.py` (layout), `js/main.js` (interaction), `js/pwa.js` and `sw.js` (offline), `.github/workflows/` (checks and deployment).

## Worth keeping
No runtime dependencies, self-hosted fonts, a Content-Security-Policy, a build check, read-only default workflow permissions, CodeQL and Dependabot.

## Brief observations
| Observation | Result |
| --- | --- |
| 46 projects across six accounts | Confirmed |
| 56 repositories | Confirmed for the repositories visible to this review: 46 listed, 2 profile/portfolio, 5 organisation profile, 1 private, 2 quiz copies left off by the owner's choice |
| Case studies | Six already existed |

## Findings
No Critical or High findings in what was checked.

| Level | Finding (evidence) | Effect | Status |
| --- | --- | --- | --- |
| Medium | Long button widened the page to 346px at 320px (`index.html`, `.btn`) | Sideways scrolling on small phones | Fixed |
| Medium | Sideways lists not keyboard focusable (`js/main.js`) | Keyboard users could not scroll them | Fixed |
| Low | Heading level skipped on `resources.html` | Harder screen reader navigation | Fixed |
| Low | Old live addresses for three projects in `data/projects.json` | Inconsistent data | Fixed |
| Low | README and `CUSTOMIZING.md` described an older site | Misleading maintenance steps | Fixed |
| Low | Lighthouse mobile performance on the home page below the 0.95 target (0.75 on the previous deploy, 0.85 on one pull request run) | Slower first view on phones | Open; single runs vary |

## Reviews
- Security and privacy: resume text holds no phone or street address; no image in `assets/` carries camera, date or GPS tags. Email is public on purpose. Gallery permission was confirmed by the owner on 29 December 2026.
- Accessibility: axe-core (WCAG A/AA and best practice) on 20 pages, at 320px and 1280px, light and dark: no violations after the fixes.
- SEO: every indexable page has a title, description, canonical link and one `h1`. 404, offline and thank-you pages have no canonical link.
- Content, UI: labels added for featured, experiment and learning exercise projects.
- Reliability: all 41 live project addresses answered 200 on 31 December 2026.
- Maintainability, deployment, cost: unchanged architecture; GitHub Pages; no paid services.
- Data integrity: no stored visitor data.

## Not checked
Signed-in areas and the code of other projects, database rules, the contents of certificate images, the accuracy of biography and credential claims, a manual screen reader test, 200% zoom, slow or offline networks, repository settings, the contact form end to end.
