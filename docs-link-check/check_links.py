#!/usr/bin/env python3
"""Crawl a documentation site and report internal links that end in a 404.

Standard library only. Usage:
    python3 check_links.py START_URL [--max-pages N] [--delay S] [--sitemap]
                           [--csv FILE] [--check-anchors] [--prefix PATH]

Only links on the same host as START_URL are checked. Pages are crawled when
their path starts with --prefix (default: the path of START_URL's folder).
Redirects are followed, and the full chain is reported for broken links.
"""

import argparse
import csv
import re
import sys
import time
import urllib.error
import urllib.request
import urllib.robotparser
import xml.etree.ElementTree as ET
from collections import deque
from html.parser import HTMLParser
from urllib.parse import quote, urldefrag, urljoin, urlparse

USER_AGENT = "docs-link-check/1.0 (+python-urllib)"
SKIP_SCHEMES = ("mailto:", "tel:", "javascript:", "data:")


BLOCK_TAGS = {"p", "li", "td", "th", "h1", "h2", "h3", "h4", "h5", "h6",
              "dt", "dd", "figcaption", "blockquote", "caption", "summary"}


def squash(text):
    return re.sub(r"\s+", " ", text).strip()


def sentence_with(block_text, link_text, limit=300):
    """Return the sentence of block_text that contains link_text."""
    if not link_text or link_text not in block_text:
        return block_text[:limit]
    sentences = re.split(r"(?<=[.!?])\s+", block_text)
    # Match the link text as a whole phrase, so "Android WebView" doesn't match "Android WebViews".
    whole = re.compile(r"(?<!\w)" + re.escape(link_text) + r"(?!\w)")
    for test in (whole.search, lambda s: link_text in s):
        for s in sentences:
            if test(s):
                return s if len(s) <= limit else s[:limit] + "…"
    return block_text[:limit]


class PageParser(HTMLParser):
    """Collects links (href, link text, surrounding sentence) and element ids (for anchor checks)."""

    def __init__(self):
        super().__init__()
        self.links = []        # dicts: href, text, sentence
        self.anchors = set()
        self.blocks = [{"tag": None, "text": [], "links": []}]  # stack of open text blocks
        self.open_link = None  # link dict while inside <a>

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        for key in ("id", "name") if tag == "a" else ("id",):
            if attrs.get(key):
                self.anchors.add(attrs[key])
        if tag in BLOCK_TAGS:
            self.blocks.append({"tag": tag, "text": [], "links": []})
        if tag in ("a", "area") and attrs.get("href"):
            link = {"href": attrs["href"].strip(), "text": [], "sentence": ""}
            if tag == "area":
                link["text"].append(attrs.get("alt", ""))
            self.links.append(link)
            self.blocks[-1]["links"].append(link)
            if tag == "a":
                self.open_link = link
        if tag == "img" and self.open_link is not None and attrs.get("alt"):
            self.open_link["text"].append(f"[image: {attrs['alt']}]")

    def handle_endtag(self, tag):
        if tag == "a":
            self.open_link = None
        if tag in BLOCK_TAGS and len(self.blocks) > 1 and any(b["tag"] == tag for b in self.blocks[1:]):
            while True:
                block = self.blocks.pop()
                self._close(block)
                if block["tag"] == tag:
                    break

    def handle_data(self, data):
        self.blocks[-1]["text"].append(data)
        if self.open_link is not None:
            self.open_link["text"].append(data)

    def _close(self, block):
        text = squash("".join(block["text"]))
        for link in block["links"]:
            link["text"] = squash("".join(link["text"])) if isinstance(link["text"], list) else link["text"]
            link["sentence"] = sentence_with(text, link["text"])
        self.blocks[-1]["text"].append(" " + text + " ")

    def close(self):
        super().close()
        while len(self.blocks) > 1:
            self._close(self.blocks.pop())
        root = self.blocks[0]
        text = squash("".join(root["text"]))
        for link in root["links"]:
            link["text"] = squash("".join(link["text"])) if isinstance(link["text"], list) else link["text"]
            link["sentence"] = link["text"]  # not inside a paragraph/list item: link text is the best context


class ChainRecorder(urllib.request.HTTPRedirectHandler):
    """Remembers every redirect hop."""

    def __init__(self):
        self.chain = []

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        self.chain.append((code, req.full_url))
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def fetch(url, timeout=20):
    """Return (final_status, final_url, chain, content_type, body_bytes_or_None)."""
    # Percent-encode non-ASCII characters (e.g. "registraduría"); leave existing escapes alone.
    url = quote(url, safe=":/?#[]@!$&'()*+,;=%~")
    recorder = ChainRecorder()
    opener = urllib.request.build_opener(recorder)
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    try:
        with opener.open(req, timeout=timeout) as resp:
            ctype = resp.headers.get("Content-Type", "")
            body = resp.read() if "html" in ctype else None
            return resp.status, resp.geturl(), recorder.chain, ctype, body
    except urllib.error.HTTPError as e:
        return e.code, e.geturl() or url, recorder.chain, "", None
    except Exception as e:  # network error, timeout, TLS...
        return f"error: {e.__class__.__name__}: {e}", url, recorder.chain, "", None


def normalise(url):
    url, _ = urldefrag(url)
    p = urlparse(url)
    return p._replace(path=p.path or "/").geturl()


def sitemap_urls(start, host, robots=None):
    base = f"{urlparse(start).scheme}://{host}"
    todo = [f"{base}/sitemap.xml", f"{base}/sitemap_index.xml"]
    if robots is not None:
        todo += list(robots.site_maps() or [])
    seen, found = set(), []
    while todo:
        sm = todo.pop()
        if sm in seen:
            continue
        seen.add(sm)
        try:
            req = urllib.request.Request(sm, headers={"User-Agent": USER_AGENT})
            data = urllib.request.urlopen(req, timeout=20).read()
            tree = ET.fromstring(data)
        except Exception:
            continue
        for loc in tree.iter():
            if loc.tag.endswith("loc") and loc.text:
                u = loc.text.strip()
                (todo if u.endswith(".xml") else found).append(u)
    return found


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("start_url")
    ap.add_argument("--max-pages", type=int, default=500)
    ap.add_argument("--delay", type=float, default=0.5, help="seconds between requests")
    ap.add_argument("--no-sitemap", action="store_true",
                    help="don't seed pages from the site's sitemap (sitemap.xml, sitemap_index.xml, robots.txt)")
    ap.add_argument("--prefix", help="only crawl pages whose path starts with this")
    ap.add_argument("--csv", help="write broken links to this CSV file")
    ap.add_argument("--check-anchors", action="store_true", help="also report #anchors missing on the target page")
    args = ap.parse_args()

    start = normalise(args.start_url)
    host = urlparse(start).netloc
    start_path = urlparse(start).path
    prefix = args.prefix or (start_path if start_path.endswith("/") else start_path + "/")

    robots = urllib.robotparser.RobotFileParser(f"{urlparse(start).scheme}://{host}/robots.txt")
    try:
        robots.read()
    except Exception:
        robots = None
    if robots is not None:
        crawl_delay = robots.crawl_delay(USER_AGENT)
        if crawl_delay and float(crawl_delay) > args.delay:
            args.delay = float(crawl_delay)

    def allowed(u):
        return robots is None or robots.can_fetch(USER_AGENT, u)

    def crawlable(u):
        p = urlparse(u)
        return p.netloc == host and p.path.startswith(prefix)

    queue = deque([start])
    if not args.no_sitemap:
        seeded = [normalise(u) for u in sitemap_urls(start, host, robots)]
        seeded = [u for u in dict.fromkeys(seeded) if crawlable(u) and u != start]
        queue.extend(seeded)
        print(f"Sitemap: {len(seeded)} pages added to the crawl", file=sys.stderr)

    results = {}      # url -> (status, final_url, chain)
    anchors = {}      # url -> set of ids on that page
    referrers = {}    # link url -> list of (source page, raw href, link text, sentence)
    anchor_refs = []  # (source, raw href, target url, fragment)
    queued = set(queue)
    pages_crawled = 0
    skipped_robots = 0

    def check(url):
        if url not in results:
            if not allowed(url):
                results[url] = ("skipped (robots.txt)", url, [])
                return results[url], None
            time.sleep(args.delay)
            status, final, chain, ctype, body = fetch(url)
            results[url] = (status, final, chain)
            return results[url], body
        return results[url], None

    while queue and pages_crawled < args.max_pages:
        page = queue.popleft()
        (status, final, _), body = check(page)
        if body is None or urlparse(final).netloc != host:
            continue
        pages_crawled += 1
        parser = PageParser()
        try:
            parser.feed(body.decode("utf-8", errors="replace"))
            parser.close()
        except Exception:
            continue
        anchors[page] = parser.anchors
        for link in parser.links:
            href = link["href"]
            if href.startswith(SKIP_SCHEMES) or href.startswith("#") and not args.check_anchors:
                continue
            absolute = urljoin(final, href)
            if urlparse(absolute).scheme not in ("http", "https") or urlparse(absolute).netloc != host:
                continue
            target = normalise(absolute)
            frag = urldefrag(absolute)[1]
            referrers.setdefault(target, []).append((page, href, link["text"], link["sentence"]))
            if frag and args.check_anchors:
                anchor_refs.append((page, href, target, frag, link["text"], link["sentence"]))
            if target not in queued:
                queued.add(target)
                if crawlable(target):
                    queue.append(target)
                else:
                    check(target)  # internal but outside prefix: check, don't crawl

        print(f"[{pages_crawled}] {page}", file=sys.stderr)

    # Links found but never fetched (queue cut off by --max-pages): check them now.
    for target in referrers:
        check(target)

    broken = []
    for target, (status, final, chain) in results.items():
        if status == 404 and target in referrers:
            hops = " -> ".join(f"{u} ({c})" for c, u in chain) + (f" -> {final} (404)" if chain else "")
            for source, href, text, sentence in referrers[target]:
                broken.append({"source_page": source, "link": href, "link_text": text, "sentence": sentence,
                               "resolved_url": target,
                               "final_status": 404, "redirect_chain": hops, "issue": "404"})
        elif isinstance(status, str) and status.startswith("skipped"):
            skipped_robots += 1

    if args.check_anchors:
        for source, href, target, frag, text, sentence in anchor_refs:
            if target in anchors and frag not in anchors[target]:
                broken.append({"source_page": source, "link": href, "link_text": text, "sentence": sentence,
                               "resolved_url": target,
                               "final_status": results[target][0], "redirect_chain": "",
                               "issue": f"missing anchor #{frag}"})

    errors = [(u, s) for u, (s, _, _) in results.items()
              if isinstance(s, str) and s.startswith("error")]

    print(f"\nPages crawled: {pages_crawled} | Internal URLs checked: {len(results)} | "
          f"Broken links: {len(broken)} | Request errors: {len(errors)} | Skipped by robots.txt: {skipped_robots}")
    if queue:
        print(f"Stopped at --max-pages={args.max_pages}; {len(queue)} pages were not crawled.")
    for b in broken:
        print(f"\nON PAGE:  {b['source_page']}\nLINK:     {b['link']}\nTEXT:     {b['link_text']}\n"
              f"SENTENCE: {b['sentence']}\nISSUE:    {b['issue']}")
        if b["redirect_chain"]:
            print(f"REDIRECTS: {b['redirect_chain']}")
    for u, s in errors:
        print(f"\nREQUEST ERROR: {u}: {s}")

    if args.csv:
        with open(args.csv, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["source_page", "link_text", "sentence", "link", "resolved_url", "final_status", "redirect_chain", "issue"])
            w.writeheader()
            w.writerows(broken)
        print(f"\nCSV written to {args.csv}")


if __name__ == "__main__":
    main()
