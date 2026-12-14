# resume.brianchappell.com

Brian Chappell's resume as a single page, set as financial-press deal
tombstones. Built with Hugo. Every word comes from `config.toml`.

## Editing

Change `config.toml` and push to `main`. GitHub Actions builds the site,
renders US Letter and A4 PDFs from the page's print stylesheet with headless
Chrome, archives the site as a downloadable ZIP, and publishes it to Robotpricer.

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

GitHub Actions connects with the repository secret `RESUME_DEPLOY_KEY` and
checks the server against `deploy/known_hosts`. The matching public key in
`/var/lib/resumedeploy/.ssh/authorized_keys` must have the prefix
`restrict,command="/usr/local/bin/resume-publish"`. Keep the account home,
SSH configuration and installed receiver root-owned.

Install `deploy/receive.py` as `/usr/local/bin/resume-publish` (0755) and
`deploy/resume.conf` under `/etc/nginx/conf.d/` after provisioning TLS.
These server files are managed separately from the static content.
The resumedeploy user owns `/srv/resume` and its releases directory.
The receiver validates each release before switching the current symlink.
It retains five releases. For a content rollback, revert the change on main
and let Actions publish again.

## Layout

- `layouts/` Hugo templates; `layouts/partials/` one partial per section
- `assets/css/main.css` the whole design: tokens, light and dark, print
- `assets/js/theme.js` the light/dark control
- `scripts/pdf.mjs` PDF rendering
- `PRODUCT.md`, `DESIGN.md` product and design records
