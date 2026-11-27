---
name: docs-link-check
description: Crawl a documentation site and list internal links that are broken, meaning they end in a 404, including links that redirect to a 404. Optionally also finds links to #anchors that don't exist. Use when the user asks to check, audit or find broken links, dead links or 404s in documentation.
---

# Docs link check

Finds internal broken links in a docs site with [check_links.py](check_links.py) (Python 3, standard library only).

## Steps

1. **Get the start URL** from the user, e.g. `https://docs.example.com/docs`. Ask if they didn't give one. Only links on the same host are checked; external links are ignored.
2. **Agree on the scope.** The full docs can take a while, because the script waits between requests (0.5 s by default, or longer if the site's `robots.txt` sets a `Crawl-delay`). If the user didn't say, run the full crawl, and tell them up front it may take several minutes. For a quick check, use `--max-pages 20`.
3. **Run the script in the background** from this skill's folder, saving the CSV in the user's current working folder:

   ```bash
   python3 -I ~/.claude/skills/docs-link-check/check_links.py <START_URL> --max-pages 1000 --csv broken-links-<YYYY-MM-DD>.csv
   ```

   Options:
   - `--check-anchors`: also report links to `#sections` missing on the target page.
   - `--prefix /apidocs/`: crawl a different section of the site (default: the start URL's path, e.g. `/docs/`). Links outside the prefix are still checked, just not crawled.
   - By default the script also loads every page listed in the site's sitemap (`/sitemap.xml`, `/sitemap_index.xml` or the `Sitemap:` lines in `robots.txt`). This matters for docs sites whose sidebar menu is loaded by JavaScript: following links alone misses most pages. `--no-sitemap` turns this off.
   - `--delay S`: seconds between requests. Be polite: never go below what the site's `robots.txt` asks for.

4. **Report the results** from the script's output:
   - One summary line: pages crawled, URLs checked, broken links found.
   - A table of broken links grouped by **broken target**, with the full URL of each page it appears on, the exact sentence where the link sits (link text in **bold**), the issue (`404` or `missing anchor`), and the redirect chain when there is one ("redirects to a 404" is the most useful thing to point out).
   - Request errors (timeouts, connection errors) listed separately. They are not 404s and may just be temporary.
   - If the crawl stopped at `--max-pages`, say how many pages were left unchecked.
   - The path of the CSV file, for sharing with the docs team.
5. If nothing is broken, say so plainly with the counts.

## Limits to mention when relevant

- Only links present in the page HTML are found. Links added by JavaScript after the page loads are missed.
- "Soft 404s" (an error page that returns status 200) aren't detected.
- A link that worked on an earlier run can break later; the CSV is dated for that reason.
