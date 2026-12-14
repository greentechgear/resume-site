# resume.brianchappell.com

Brian Chappell's resume as a single page, set as financial-press deal
tombstones. Built with Hugo. Every word comes from `config.toml`.

## Editing

Change `config.toml` and push to `main`. GitHub Actions builds the site,
renders US Letter and A4 PDFs from the page's print stylesheet with headless
Chrome, and packages the static site as a downloadable ZIP.

- Any section can be hidden with `enable = false`.
- An experience entry with an `outcome` is a completed transaction and is set
  as one of the large gold tombstones at the top. Everything else is listed as
  a current venture.
- `url` on an entry links the company name.

## Local preview

```sh
hugo server            # http://localhost:1313
npm install            # once, for PDF rendering
hugo --minify && npm run pdf   # writes public/resume.letter.pdf and resume.a4.pdf
```

`npm run pdf` uses an installed Chrome; set `CHROME_PATH` if it is not found.

## Deploy setup

Download the `resume-brianchappell` artifact from the successful main-branch
run. In cPanel File Manager, upload the ZIP to the separate document root for
`resume.brianchappell.com` and extract it there. Check that `index.html` and
both PDFs are directly in that directory. Remove the uploaded ZIP after
extraction. Keep the main WordPress document root separate.

Publishing currently requires that upload. The server only serves static
files and needs no Hugo, Node, or database.

## Layout

- `layouts/` Hugo templates; `layouts/partials/` one partial per section
- `assets/css/main.css` the whole design: tokens, light and dark, print
- `assets/js/theme.js` the light/dark control
- `scripts/pdf.mjs` PDF rendering
- `PRODUCT.md`, `DESIGN.md` product and design records
