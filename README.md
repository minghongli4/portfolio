# Ming-Hong Li — Portfolio

Recruiter-focused portfolio with ten case studies, original project imagery, responsive layouts, and accessible navigation. Static HTML/CSS/JavaScript; no package installation required.

## Where is the main file?

**`public/index.html` is the website homepage.** Firebase serves the `public` directory. The root `index.html` only redirects to it for local browsing; edit or regenerate the public files.

## Preview

Run `python3 -m http.server 8080 --directory public`, then open http://localhost:8080.

## Edit

- Project copy, order, metadata, and images: `content/projects.json`
- Homepage copy and shared page templates: `scripts/build.py`
- Visual design and responsive layouts: `public/styles.css`
- Project filters: `public/site.js`
- Original images: `public/assets/`

After content/template edits, run `python3 scripts/build.py`. Commit both source content and generated HTML. CSS changes require no build.

## Validate

Run `python3 scripts/check.py` to check local links, fragments, images, and page metadata.

## Hosting

Existing Firebase configuration is retained. The deploy directory is `public`; no application build is required. Deploy with the Firebase CLI when ready: `firebase deploy --only hosting`. Pushing to GitHub stores the website source; it does not by itself publish changes to minghongli.com.

## Content notes

The project narratives are based on the previous website. No additional performance metrics, employers, or testimonials have been invented. Lapse's copied aviation metadata was removed. Face Incognito was reconstructed from the existing homepage description and local images. A LinkedIn link is omitted until the correct profile URL is available. The existing Google Docs résumé URL is retained.
