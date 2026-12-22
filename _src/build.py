"""Build the static site into /public. Run from anywhere: python3 _src/build.py"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "public")

from common import page, DOMAIN, BRAND, LAST_REVIEWED_ISO  # noqa: E402
import pages_home  # noqa: E402
import pages_support  # noqa: E402
import assets  # noqa: E402
import pages_services  # noqa: E402
import services_a  # noqa: E402
import services_b  # noqa: E402
import pages_locations  # noqa: E402
import locations_data  # noqa: E402
import pages_blog  # noqa: E402
import posts_a  # noqa: E402
import posts_b  # noqa: E402
import posts_c  # noqa: E402


def write(rel, content, mode="w"):
    path = os.path.join(OUT, rel.lstrip("/"))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, mode, **({} if "b" in mode else {"encoding": "utf-8"})) as f:
        f.write(content)


def out_path(url):
    if url.endswith(".html"):
        return url
    return url.rstrip("/") + "/index.html" if url != "/" else "/index.html"


def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    built = []

    home = dict(url=pages_home.URL, title=pages_home.TITLE, description=pages_home.DESC,
                h_body=pages_home.body(), schema_nodes=pages_home.schema(), trail=None)
    svc_pages = [pages_services.render(p) for p in services_a.PAGES + services_b.PAGES]
    loc_pages = [pages_locations.render(p) for p in locations_data.PAGES] + [pages_locations.hub(locations_data.PAGES)]
    for d in svc_pages + loc_pages:
        d["h_body"] = pages_blog.autolink(d["h_body"])
    posts = posts_a.POSTS + posts_b.POSTS + posts_c.POSTS
    all_posts = {p["slug"]: p for p in posts}
    post_pages = [pages_blog.render_post(p, all_posts) for p in posts]
    for d in post_pages:
        jpg, webp = d.pop("_img")
        slug = d["url"].strip("/").split("/")[-1]
        write(f"blog/img/{slug}.jpg", jpg, "wb")
        write(f"blog/img/{slug}.webp", webp, "wb")
        print(f"  post {d['url']}: {d.pop('_wc')} words")
    blog_pages = post_pages + [pages_blog.hub(posts), pages_blog.glossary()]
    for d in [home] + svc_pages + loc_pages + blog_pages + [fn() for fn in pages_support.ALL]:
        write(out_path(d["url"]), page(**d))
        if d.get("robots", "index,follow").startswith("index"):
            built.append(d["url"])

    # sitemap: only pages that exist
    prio = {"/": "1.0", "/services/": "0.8"}
    prio.update({d["url"]: "0.9" for d in svc_pages})
    prio.update({d["url"]: "0.8" for d in loc_pages})
    prio.update({d["url"]: "0.7" for d in post_pages})
    prio.update({"/blog/": "0.8", "/glossary/": "0.6", "/locations/": "0.8"})
    urls = "".join(
        f"<url><loc>{DOMAIN}{u}</loc><lastmod>{LAST_REVIEWED_ISO}</lastmod><priority>{prio.get(u, '0.3')}</priority></url>"
        for u in built)
    write("sitemap.xml", f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")
    assets.write_all(write)
    print(f"Built {len(built)} indexable pages + 404 into {OUT}")


if __name__ == "__main__":
    main()
