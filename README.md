# AI for Me (Course Website)

This repository contains the source files for the course **AI for Me**, a university-level introduction to Artificial Intelligence for a general audience.  
The site hosts lecture slides, videos, homework problems, and reference materials for students.


## 📚 Overview

- **Course:** CSC145 – AI for Me
- **Framework:** [MkDocs Material](https://squidfunk.github.io/mkdocs-material/) – **version 9.6.16**  
- **Styling:** Custom color scheme and icons via `extra.css` 
- **Content Organization:** Sections → chapters → episodes (see *How the Content Is Organized* below)


## 🚀 Deployment
To host the server locally:
```bash
mkdocs server
```

To build to site for deployment:
```bash
mkdocs build --clean
```

To build to site for deployment to GitHub Pages:
```bash
mkdocs gh-deploy --force
```

To deploy site using just docker
```bash
docker build -t ai_for_me ./nginx
docker run -d --name AIForMe -p 80:80 -p 443:443 ai_for_me
```
Note: You must build the site first and then you can deploy. Docker needs to be running and this command needs to be run from the AIForMe directory (top level of this project)

To bring site down:
```bash
docker stop AIForMe
```

TODO: Create steps for installing SSL certificate so it can be deployed on HTTPS

To deploy site using docker compose (This is the recommended way):
```bash
docker compose up --build -d
```
Note: You **do not** need to build the site first if build times get to be to long you can switch to the pervious deployment. Docker needs to be running and this command needs to be run from the AIForMe directory (top level of this project)

To bring site down (docker compose):
```bash
docker compose down
```

## 🗂 How the Content Is Organized

The course has four **sections**. Each section has numbered **chapters**, and each chapter has numbered **episodes** (one key idea each).

| Unit | Lives in | Has |
| --- | --- | --- |
| Chapter | `docs/chapters/<chapter-slug>/index.md` | Overview, episode table (automatic), chapter slides, class activities, homework |
| Episode | `docs/chapters/<chapter-slug>/<episode-slug>.md` | Summary, slides, recording, references, homework list (automatic) |

Numbering is done by `hooks/course.py` when the site builds, so nothing has to be renumbered by hand:

* **Homework** is numbered across the whole course in chapter order (Chapter 0 has Questions 1–9, Chapter 1 continues at 10, and so on). Adding a question to an early chapter shifts the numbers after it.
* **Class activities** are numbered per chapter (Activity 3.1, 3.2, …).
* **References** are labeled `chapter.episode.reference`, so `2.2.3` is the third reference of Episode 2.2.
* Every episode page lists the homework tied to it, every chapter page gets a table of its episodes, and `homework.md` (the **All Homework** page) is generated with every question.

URLs use words, not numbers (`/chapters/history-of-ai/early-computing/`), so links keep working when chapters are renumbered. The numbers come from each page's front matter and the order of `nav` in `mkdocs.yml`.

## ➕ Adding Content

### A new episode

1. Create `docs/chapters/<chapter-slug>/<episode-slug>.md`:

   ```markdown
   ---
   episode: "3.12"
   title: "My New Episode"
   ---

   # 3.12 My New Episode

   ## Summary

   A short summary. Cite a reference on this page with [@2], or any episode's reference with [@2.2.3].

   ??? slides "Slides"
       <iframe src="https://docs.google.com/file/d/FILE_ID/preview" ...></iframe>
       [Download the slides (PPTX)](slides/3.12.pptx)

   ??? recording "Recording"
       Coming soon.

   ???+ references "References"
       - [First reference](https://example.com)
       - [Second reference](https://example.com)

   <!-- episode-homework -->
   ```

   Keep the episode number **in quotes**: without them, `3.10` is read as `3.1`.

2. Add it to `nav` in `mkdocs.yml` under its chapter, in order.

Planned episodes can add `status: planned` to the front matter; the navigation then marks them with an icon.

### A homework question

Add it under `## Homework` on the chapter page. Write the title only; the number is added automatically. Questions are numbered in the order they appear on the page, so keep them in episode order.

```markdown
??? homework "Logical OR with a Single Perceptron"
    episode: 3.3
    type: Calculation / Analysis

    **Background:** ...

    **Instructions:** ...
```

* `episode` can list more than one episode: `episode: 5.1, 5.2`.
* `type` is one of **Experiment**, **Opinion**, **Research**, or **Calculation / Analysis**.

### A class activity

Add it under `## Class Activities` on the chapter page. `episode` is optional.

```markdown
??? activity "Run a Turing Test"
    episode: 1.5

    Instructions for the activity ...
```

### A new chapter

Create `docs/chapters/<chapter-slug>/index.md` with `chapter: <number>` and `title:` in the front matter, copy the section headings from an existing chapter (keep the `<!-- episode-list -->` line), and add the chapter to `nav` in `mkdocs.yml`.
The homepage course map and the section pages (`docs/sections/*/index.md`) list chapters automatically through `<!-- chapter-links: 7-20 -->` and `<!-- chapter-cards: 7-20 -->` markers; widen the range if a section gains a chapter. A chapter with no episodes yet can be a single line in `nav` so the sidebar doesn't show an empty expand arrow.

### Slides, recordings and images

* Put an episode's slides in `docs/chapters/<chapter-slug>/slides/` and link them from the episode's `??? slides` block.
* Full lecture decks from before the restructure are in `docs/assets/slides/legacy/` and are linked from each chapter's **Chapter Slides** section until they are split by episode.
* Videos are not stored in the repo; embed the YouTube or Google Drive player in the `??? recording` block.

### Checking a build

Run `mkdocs build --strict`. The hook warns about questions tied to episodes that don't exist, unknown homework types, unquoted episode numbers, and citations that point nowhere.

## 🗂 Repo Structure

```
docs/
  index.md                 # Homepage
  assets/
    images/                # Site-wide images
    slides/legacy/         # Full lecture decks from the old site
  chapters/
    history-of-ai/
      index.md             # Chapter page: overview, slides, activities, homework
      early-computing.md   # Episode pages
      ...
  appendix/
  styles/extra.css         # Custom styling
hooks/course.py            # Numbering and cross-linking (runs during the build)
archive/old-episodes/      # The old one-page-per-lecture files, kept for reference (not built)
mkdocs.yml                 # MkDocs configuration and navigation
```


## 📜 License

### Course Content
Unless otherwise noted, all course materials (lecture notes, homework probelems, diagrams, and written content) are licensed under:

Creative Commons Attribution–NonCommercial–ShareAlike 4.0 International (CC BY-NC-SA 4.0)

© 2025 Collin Connors, Collin Connors, Huseyin Kocak, University of Miami

### Source Code and Configuration
All source code, configuration files, and build scripts are licensed under the MIT License.

## Version Notes
  - python 3.12.7
  - mkdocs 1.6.1
  - mkdocs-materials 9.6.16
  - nginx mianline-alpine:3.22