# Aleksander Kiudorf — Analytics Portfolio

A clean, responsive academic and professional portfolio built for GitHub Pages.

The site requires **no npm, packages, build process, or paid hosting**. It is a set of static HTML, CSS, JavaScript, and SVG files.

## What is included

- `index.html`: homepage, with introduction and graduate-project carousel; the **next card peeks into view**, navigation arrows, swipe and horizontal scrolling, and current-position counter.
- `graduate.html`: all published graduate projects in a grid.
- `undergraduate.html`: separate undergraduate archive (shows an intentional empty state until verified projects are added).
- `project.html?slug=...`: reusable detailed project page that loads verified summaries from one content file.
- `assets/js/content.js`: **edit here** to update biography, contact URLs, project descriptions, repository URLs, and add projects.
- `assets/css/styles.css`: design system and responsive styling.
- `assets/img/*.svg`: original abstract graphics that are used only as design accents, not as actual model results.

## Preview locally

Open a terminal in this folder and run:

```sh
python3 -m http.server 8000
```

Then visit `http://localhost:8000/` in your browser. Stop the server with Ctrl+C.

## Personalize before public launch

1. Open `assets/js/content.js` and confirm the text for both published graduate projects. Only include projects you want made public.
2. Fill `email`, `linkedin` and `github` with real, verified contact details. They are currently blank, so no invented or broken links will appear. The contact section currently displays a small setup message until configured.
3. Insert public GitHub repository links into each object's `repository` field, if desired. The source-code button stays hidden until a valid HTTPS link is entered.
4. Add the **five actual undergraduate machine-learning projects** using the commented instructions in `content.js`. They are deliberately **not fabricated**. New undergraduate cards automatically appear on the archive page.
5. Replace abstract illustrations with actual plots/screenshots if you own them and have the right to publish them. Update each project's `image` and `imageAlt` fields.
6. Double-check coursework and employment confidentiality, and remove secrets/private datasets. Do not publish unpublished L'Oréal client material or private healthcare research.
7. Ensure all project claims are accurate and you have permission to share notebooks or coursework files. Recheck formatting on mobile.
8. For best social previews, export `assets/img/social-preview.svg` to a 1200×630 PNG, then replace the `og:image` tag with the published absolute URL in each HTML file.

### Adding new projects

Edit the `projects` array in `assets/js/content.js`. Copy an existing project object and provide a new, unique `slug` and its verified content. Use `level: 'graduate'` for the carousel and graduate grid, or `level: 'undergraduate'` for the undergraduate grid. Set `featured: false` to hide a project from the public site while drafting. After editing, refresh your local browser.

### GitHub Pages publication

1. Create a GitHub repository named **`YOUR-GITHUB-USERNAME.github.io`** (substitute your actual username exactly). Choose **Public** if you use GitHub Free.
2. Upload **the contents of this folder** to the top level of the repository, not the outer folder itself. The root must contain `index.html`.
3. Commit these files to the `main` branch.
4. Open your repository's **Settings → Pages → Build and deployment**. Set **Source: Deploy from a branch**, **Branch: main**, **Folder: /(root)**, then **Save**.
5. After GitHub publishes it, your website will be at **`https://YOUR-GITHUB-USERNAME.github.io/`**. Check the URL in **Settings → Pages → Visit site**.
6. Future updates: edit the content locally, commit, and push to `main`; GitHub Pages republishes automatically.

Official references:
- https://docs.github.com/en/pages/quickstart
- https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site

### LinkedIn and resume

**LinkedIn:** View profile → edit introduction → add a website link (if available in your UI), and/or use **Featured → Add a link** to feature the portfolio. Suggested title: `Analytics & Machine Learning Portfolio`.

**Resume:** Put the final URL near the top with GitHub and LinkedIn, for example:

`Portfolio: your-github-username.github.io`

Use the actual live URL only after opening it and verifying all pages, links, and project details work.

## Current publication status

The site code and design are deployable. **It is not yet fully publication-ready as a personal portfolio**, because the real contact/social URLs, underlying repositories, and your five undergraduate project details have not been supplied. Please complete the checklist above before adding the URL to your resume or LinkedIn.
