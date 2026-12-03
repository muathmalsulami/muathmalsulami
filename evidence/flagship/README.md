# Flagship profile review

[Open the candidate](../../README.md) · [Visual comparison with V4 and the approved portfolio](comparison.jpg)

| GitHub-rendered article | Light | Dark |
| --- | --- | --- |
| Desktop, 1440 px | [Full capture](1440-light.png) | [Full capture](1440-dark.png) |
| Mobile, 390 px | [Full capture](390-light.png) | [Full capture](390-dark.png) |

**Motion previews** · [Signature](hero.gif) · [Capabilities](capabilities.gif) · [Numoo](numoo.gif) · [NCM](ncm.gif) · [Bilingual portfolio](portfolio.gif) · [Journey](journey.gif) · [Sign-off](closing.gif). These repeating review clips sample the authored desktop SVG timelines. Each published SVG plays a finite sequence. Standalone SVG files can be reopened to replay them.

## Reference and implementation

The published portfolio matched revision [81302e3](https://github.com/muathmalsulami/muathmalsulami.github.io/tree/81302e38e481afbfa6136a5ba26382f1f180f0a5) for index.html, the three CSS files, both application scripts and the sampled pixel portrait, comparing downloaded bytes after line-ending normalization. The reference pairs an illustrated personal figure with a plum stage, peach handwriting, sharp editorial name typography, and warm paper. The hero keeps V4’s ink path and mountain mark. The Arabic name uses the website’s Arabic letterforms with a directional reveal. The English ink path is the handwritten signature available in V4.

The three project images tell different stories: a round trip via Flask, separate metric and log paths into Grafana, and real Arabic-dark and English-light crops from the public site. The portfolio screenshots illustrate only that project. The two other cases use conceptual diagrams. The readme leads with the role, education, and links as native text.

Run from the repository root with Python 3:

    python studio/identity.py
    python studio/generate-skills.py
    python studio/projects.py
    python studio/verify.py

Name contours eliminate repeat downloads of full fonts. The source font licenses, portrait input, original ink, emblem and reusable logo vectors are in [studio](../../studio). The profile uses the owner's supplied portrait and site captures under the redesign brief. The font files carry the SIL Open Font License. See [mark provenance and notices](../../studio/skill-marks/SOURCES.md) for third-party artwork.

## Verification and limits

The [render matrix](matrix.json) covers all eight requested viewport widths in both operating-system color schemes. Every README article fit its container, all seven images decoded and the native disclosure opened with Enter. The image-blocked case retained the native introduction, project copy, links, credentials and disclosure. The scoped automated accessibility scan on the 390 px light rendering reported zero violations with images available and blocked. These checks do not establish assistive-technology usability for every reader.

GitHub served the branch README through its native repository file renderer. The complete article captures omit sticky GitHub chrome. The live account Overview continues to display V4. The signed-out native renderer followed OS preferences; attempts to select a conflicting explicit site theme did not persist, as [the recorded probe](theme-conflicts.json) shows. Account appearance settings were outside the authorized scope. All compositions contain their own background and ink. See the [native loading probe](loading.json) for image selection and resting behavior; there is no scroll-trigger or replay control in the README.

Public portfolio, repository, Pathy verification and project destinations returned HTTP 200. LinkedIn restricted unauthenticated verification. The case notes establish the owner's contribution, with no public model results or operational logs. The public repository inventory did not establish an independently published AI project with shareable artifacts; competition submissions and private work are omitted.

## Independent critique

A second assistant reviewed the native screenshots, V4, the website and animated frames. Review findings led to an explicit Flask return node, uncropped motion captures, more room around the mobile signature and a shorter mobile capabilities section. The scores describe design judgment. No recruiters participated.

| Criterion | Weight | Score | Evidence and remaining tradeoff |
| --- | ---: | ---: | --- |
| Visual beauty | 15% | 92 | Plum portrait stage and paper monitoring plate; native prose is visually simpler. |
| Recruiter first impression | 15% | 93 | Role, training, honors and links appear before the skills section. |
| Identity and originality | 10% | 95 | Actual portrait illustration, bilingual name, mountain mark and approved ink path. |
| Portfolio alignment | 10% | 97 | Side-by-side comparison shows shared character, display type and palette. |
| Motion | 15% | 93 | Ink draw, API return and dual signal paths communicate different actions; arrival timing varies. |
| Capabilities | 10% | 92 | Eleven recognizable marks link to concrete work; the mobile NCM row is dense. |
| Projects and evidence | 10% | 90 | Accurate role boundaries and genuine portfolio imagery; first two cases rely on personal notes. |
| Professional clarity | 5% | 96 | Honors, co-op and Specialist membership have distinct labels. |
| Mobile and accessibility | 5% | 90 | Dedicated mobile layouts, still sources and native fallback; small illustration details at 320 px. |
| GitHub-native engineering | 5% | 96 | Native rendering, reproducible assets and CI. Explicit-account-theme conflict is unverified. |

Weighted result: **93.2/100**. Target range: 95–97.

## Proposed account changes for owner approval

- Pin the current public portfolio repository first. The pinned Pathy repository still describes itself as the portfolio, and can be repositioned as the historical learning project if its contents support that description.
- Suggested account bio: “CS & AI graduate from Umm Al-Qura University. I build Python APIs for model integration and explore service behavior through metrics and logs.”
- The current website field already points to the approved home URL. Consider adding bilingual, portfolio and accessibility topics to the public website repository after approval. Its public description currently says “Personal website of Muath Alsulami”.
- Retain the current VR portrait as a recognizable link to the portfolio. Keep private work private until its evidence and publication permissions are established.
