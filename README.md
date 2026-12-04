# Engineering Portfolio — Abolfazl Foroughi

A professional engineering portfolio and technical blog for a Network Engineer specializing in Linux networking, SDN, network virtualization, and network automation.

## Tech Stack

- **Jekyll 4.x** — static site generator
- **Rouge** — build-time syntax highlighting (no client-side Prism.js)
- **Vanilla JavaScript** — no frameworks, no jQuery
- **CSS Custom Properties** — base design system (`assets/css/main.css`) and editorial portfolio layer (`assets/css/portfolio.css`)
- **GitHub Pages** — automatic deployment on push to `main`

## Local Development

```bash
# Install Ruby 3.2+ if not already installed
# Then install dependencies and serve locally:
bundle install
bundle exec jekyll serve --livereload

# Open http://localhost:4000 in your browser
```

## Production Build

```bash
JEKYLL_ENV=production bundle exec jekyll build
# Output is generated in _site/
```

## Deployment

Push to the `main` branch. GitHub Actions automatically builds and deploys to GitHub Pages at:

```
https://aboalfazlforooghi2004.github.io/
```

The deployment workflow is defined in `.github/workflows/pages.yml`.

## Publishing a New Blog Article

1. Create a new file in `_posts/` with the naming convention:
   ```
   _posts/YYYY-MM-DD-article-title.md
   ```

2. Add YAML frontmatter:
   ```yaml
   ---
   layout: post
   title: "Article Title (60 chars max)"
   date: YYYY-MM-DD
   category: "Linux Networking"
   tags: ["Linux", "VRF", "Networking"]
   excerpt: "Brief summary for cards and SEO (155 chars max)"
   reading_time: 12
   featured: true
   toc: true
   ---
   ```

3. Write article content in Markdown below the frontmatter.

4. Categories: `Linux Networking`, `Network Engineering`, `SDN & Network Virtualization`, `Network Automation`, `Routing & Switching`, `Infrastructure`, `Open Source`

## Updating Projects

The home page links to the live public GitHub repository list, so new repositories require no site edit. Curated project cards remain editorial selections.

1. Edit `_data/projects.yml` for curated public work and case studies. Confirm repository visibility before publishing a link; omit links to private projects.
2. Create or update case study pages under `projects/` when there is a detailed write-up.
3. Label experimental, simulated and measured results accurately.

## Project Structure

```
├── _config.yml          # Jekyll configuration
├── Gemfile               # Ruby dependencies
├── index.md              # Homepage
├── _layouts/             # Page templates
│   ├── default.html      # Base template (SEO, header, footer)
│   ├── home.html         # Homepage layout
│   ├── page.html         # Standard content page
│   ├── blog.html         # Blog landing
│   └── post.html         # Individual article
├── _includes/            # Reusable components
│   ├── header.html
│   ├── nav.html          # Navigation with active page detection
│   ├── footer.html
│   ├── project-card.html
│   ├── article-card.html
│   └── toc.html          # Table of contents
├── _data/
│   └── projects.yml     # Project data (SDN Platform, NetWatch, Labs)
├── _posts/              # Blog articles (Markdown + frontmatter)
├── assets/
│   ├── css/main.css     # Design system (Graphite & Copper)
│   ├── js/main.js       # Navigation, scroll reveal, copy-to-clipboard
│   └── images/          # Profile images
├── projects/            # Case study pages
├── blog/                # Blog landing page
├── open-source/         # Open source contributions page
├── about/               # About page
├── robots.txt
└── .github/workflows/
    └── pages.yml         # GitHub Actions deployment
```

## Design System

- **Background:** Graphite (#0f0f0f / #1a1a1a / #242424)
- **Accent:** Copper (#e67e22)
- **Text:** #f5f5f5 / #b8b8b8 / #8c8c8c (WCAG AA compliant)
- **Typography:** System sans-serif + JetBrains Mono for code
- **Spacing:** 8px base unit
- **Animations:** Restrained, prefers-reduced-motion respected

## Interface behavior

- The design follows the operating-system light/dark preference by default. A manual theme choice is saved locally in the browser.
- Projects support client-side text and type filtering; the blog supports search when posts exist. All content remains accessible without JavaScript.
- Case studies and articles use heading-based navigation and preserve existing permalinks. No external frontend dependency was added.
- Public GitHub repository lists stay linked rather than copied. Curated project entries remain manual.

## Automatic public GitHub activity

The Pages workflow refreshes data on main pushes, manual dispatch, and every six hours (GitHub may delay scheduled runs). The standard-library Python script in `_scripts/sync_github.py` uses anonymous GitHub API calls; it never reads private repositories or uses a personal token. Public repositories (including labeled forks and archives) and authored public pull requests are rendered as static HTML. Pull requests are split by upstream/own repository and state. Search is limited to the latest 1,000 PR matches by GitHub. Failed or incomplete API requests fail the build, leaving the previously deployed site online. Local builds can run `python3 _scripts/sync_github.py` first; without a snapshot the GitHub links remain usable.

Run `python3 -m unittest discover -s _scripts -v` before changing the sync logic. Generated data is build-local and not committed.

## Personal SEO

English and Persian profile pages have reciprocal hreflang links, canonical URLs, WebSite and ProfilePage/Person JSON-LD, and a visible Persian name. Submit `https://aboalfazlforooghi2004.github.io/sitemap.xml` in Google Search Console after verifying ownership of the URL-prefix property. Request indexing for the homepage and /fa/. Keep GitHub and LinkedIn profile website links pointed at this site. No ranking or indexing guarantee is implied.

## Search and AI discovery

Public crawlers are allowed in robots.txt; no training-policy change is implied. llms.txt is an optional directory of public sources, not a Google or ChatGPT indexing requirement. Sitemap validation removes verification/key files from the search sitemap without removing the files themselves. After deployment, IndexNow is notified of changed, added or removed sitemap URLs. A GitHub Actions cache retains the last accepted manifest; repeated scheduled builds with unchanged content do not need submissions. An IndexNow failure is non-blocking and the next run retries relative to the last saved successful manifest. HTTP 200/202 indicates receipt, not indexing. Google and ChatGPT are not assumed to accept IndexNow directly.

For visibility, check Search Console and Bing Webmaster Tools (AI Performance if available). ChatGPT referral links can include utm_source=chatgpt.com. GitHub Pages does not expose visitor logs to this repository; visitor analytics require an explicitly configured provider and appropriate privacy/consent setup. Cloudflare Web Analytics is enabled in the shared layout for production builds only, using the site-specific public beacon token. Reports are available in the Cloudflare dashboard; blocked scripts and missing referrers can limit coverage. This measures visits, not AI citations. Publish original technical notes with links to source code, actual measurements or clearly labeled models and limitations. No crawler access setting guarantees a citation.

Portraits: the optional local asset package contains the approved generated portraits. The existing images stay in use until the binary assets are committed; never switch references to absent files.

## Telegram technical notes

The public channel is https://t.me/Foroughi_Abolfazl. The existing private telegram-auto-admin repository handles selection and export of successfully published queue entries. The site does not poll Telegram or require a Telegram bot token. Selected posts are committed to _posts with their original date, language and Telegram source link. The normal Pages build and IndexNow workflow then handle publication. The exporter requires a narrowly scoped destination GitHub token configured in the bot repository; see its setup documentation. Only explicit #blog opt-in or individually approved message IDs are imported. No drafts or unpublished queue entries are transferred. Imported text is preserved rather than rewritten by AI.
