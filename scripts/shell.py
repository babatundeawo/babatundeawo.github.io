"""The parts every page shares: head, header, footer and small helpers."""
import json
from html import escape
from pathlib import Path

CONTENT = Path(__file__).resolve().parent / "content"
SITE = "https://babatundeawo.github.io/"
NAME = "Babatunde Ayoola Awoyemi"
EMAIL = "babatundeawoyemi91@gmail.com"
RESUME_PDF = "assets/files/Babatunde-Awoyemi-Resume.pdf"
THEME_SCRIPT = "(function(){var d=document.documentElement;d.className=d.className.replace('no-js','js');var t=null;try{t=localStorage.getItem('ba-theme');}catch(e){}if(t!=='light'&&t!=='dark'){t=window.matchMedia&&matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light';}d.setAttribute('data-theme',t);})();"

NAV = [
    ("index.html", "Home"),
    ("about.html", "About"),
    ("expertise.html", "Expertise"),
    ("experience.html", "Experience"),
    ("research.html", "Research"),
    ("projects.html", "Projects"),
    ("gallery.html", "Gallery"),
    ("resources.html", "Resources"),
]

SOCIAL = [
    ("https://github.com/babatundeawo", "GitHub", "i-github"),
    ("https://www.linkedin.com/in/ba-awoyemi/", "LinkedIn", "i-linkedin"),
    ("https://x.com/ba_awoyemi", "X / Twitter", "i-x"),
    ("https://web.facebook.com/ba.awoyemi", "Facebook", "i-facebook"),
    ("https://www.instagram.com/ba_awoyemi/", "Instagram", "i-instagram"),
    ("https://www.threads.net/@ba_awoyemi", "Threads", "i-threads"),
]


def e(text):
    return escape(text, quote=True)


def url(name):
    return SITE if name == "index.html" else SITE + name


def icon(name, extra=""):
    return f'<svg class="icon{extra}" aria-hidden="true" focusable="false"><use href="#{name}"/></svg>'


def ext(href, label, cls="link-pill", mark="i-arrow-up-right"):
    """A link that opens another site in a new tab."""
    return (f'<a class="{cls}" href="{e(href)}" target="_blank" rel="noopener noreferrer">{label} '
            f'{icon(mark)}<span class="sr-only"> (opens in new tab)</span></a>')


def go(href, label, cls="btn btn--primary"):
    return f'<a class="{cls}" href="{href}">{label} {icon("i-arrow-right", " icon-next")}</a>'


def head(eyebrow, title, lede="", h="h2", ident=""):
    i = f' id="{ident}"' if ident else ""
    p = f'\n          <p class="section__lede">{lede}</p>' if lede else ""
    return f'''<div class="section__head reveal">
          <p class="eyebrow">{eyebrow}</p>
          <{h}{i}>{title}</{h}>{p}
        </div>'''


def section(body, sunken=False, ident="", cls=""):
    c = "section" + (" section--sunken" if sunken else "") + (f" {cls}" if cls else "")
    i = f' id="{ident}"' if ident else ""
    return f'''    <section{i} class="{c}">
      <div class="container">
        {body}
      </div>
    </section>
'''


def page_hero(eyebrow, title, lede, crumbs=None, after=""):
    trail = ""
    if crumbs:
        items = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in crumbs)
        trail = f'<nav aria-label="Breadcrumb"><ol class="crumbs">{items}<li aria-current="page">{eyebrow}</li></ol></nav>\n        '
    return f'''    <section class="page-hero">
      <div class="hero__bg" aria-hidden="true"></div>
      <div class="container">
        {trail}<p class="eyebrow hero__enter">{eyebrow}</p>
        <h1 class="hero__enter">{title}</h1>
        <p class="section__lede hero__enter">{lede}</p>{after}
      </div>
    </section>
'''


def cta(title="Have a project, idea or opportunity in mind?",
        text="I'm interested in meaningful collaborations, research opportunities, educational initiatives and technology projects that create practical value."):
    return section(f'''<div class="cta reveal">
          <div><h2>{title}</h2><p>{text}</p></div>
          <div class="cta__actions">{go("contact.html", "Get in touch", "btn btn--light")}</div>
        </div>''', cls="cta-section")


def social():
    links = "".join(
        f'<a href="{h}" target="_blank" rel="noopener noreferrer" aria-label="{n} (opens in new tab)">{icon(i, " icon--brand")}</a>'
        for h, n, i in SOCIAL)
    return f'<div class="social">{links}<a href="mailto:{EMAIL}" aria-label="Email">{icon("i-mail")}</a></div>'


def logo_mark(pre):
    return f'<img class="logo__mark" src="{pre}assets/icons/avatar.webp" width="40" height="40" alt="">'


def header(name, pre):
    def cur(href):
        flag = href == name or (href == "projects.html" and name.startswith("project-"))
        return ' aria-current="page"' if flag else ""
    links = "".join(f'<li><a class="nav__link" href="{pre}{h}"{cur(h)}>{t}</a></li>\n          ' for h, t in NAV)
    links += f'<li class="nav__resume-item"><a class="nav__link" href="{pre}resume.html"{cur("resume.html")}>Resume</a></li>\n          '
    links += f'<li class="nav__cta"><a class="nav__link nav__link--contact" href="{pre}contact.html"{cur("contact.html")}>Contact</a></li>'
    return f'''  <header class="site-header">
    <div class="container nav">
      <a class="logo" href="{pre}index.html" aria-label="Babatunde Awoyemi, home">
        {logo_mark(pre)}
        <span class="logo__full">Babatunde Awoyemi</span><span class="logo__short" aria-hidden="true">B. Awoyemi</span>
      </a>
      <nav aria-label="Primary">
        <ul class="nav__list" id="primary-nav">
          {links}
        </ul>
      </nav>
      <div class="nav__tools">
        <a class="btn btn--ghost btn--small nav__resume" href="{pre}resume.html"{cur("resume.html")}>Resume</a>
        <button class="icon-btn theme-toggle" type="button" data-theme-toggle aria-label="Switch to dark theme">{icon("i-moon", " icon-moon")}{icon("i-sun", " icon-sun")}</button>
        <button class="icon-btn nav-toggle" type="button" data-menu-toggle aria-expanded="false" aria-controls="primary-nav" aria-label="Open menu">{icon("i-menu", " icon-open")}{icon("i-close", " icon-close")}</button>
      </div>
    </div>
  </header>'''


def footer(pre):
    def group(title, items):
        links = "".join(f'<li><a href="{pre}{h}">{t}</a></li>' for h, t in items)
        return f'<div><p class="footer__title">{title}</p><ul>{links}</ul></div>'
    pages = NAV[1:] + [("credentials.html", "Credentials"), ("resume.html", "Resume"), ("contact.html", "Contact")]
    about = [p for p in pages if p[0] in ("about.html", "expertise.html", "experience.html", "research.html", "credentials.html")]
    work = [p for p in pages if p not in about]
    nav = group("Profile", about) + group("Work", work)
    return f'''  <footer class="site-footer">
    <div class="container">
      <div class="footer__grid">
        <div class="footer__about">
          <a class="logo" href="{pre}index.html" aria-label="Babatunde Awoyemi, home">{logo_mark(pre)}<span>Babatunde Awoyemi</span></a>
          <p>Atmospheric physicist, STEM educator and technology consultant in Ibadan, Nigeria.</p>
          <p><a class="footer__mail" href="mailto:{EMAIL}">{EMAIL}</a></p>
        </div>
        <nav class="footer__nav" aria-label="Footer">{nav}</nav>
        <div class="footer__connect">
          <p class="footer__title">Connect</p>
          {social()}
        </div>
      </div>
      <div class="footer__bottom">
        <p>&copy; <span data-year>2026</span> {NAME}</p>
        <div class="footer__actions">
          <button class="link-btn" type="button" data-share hidden>{icon("i-share")} Share this page</button>
          <button class="link-btn" type="button" data-install hidden>{icon("i-download")} Install app</button>
        </div>
      </div>
    </div>
  </footer>'''


PERSON = {
    "@type": "Person", "@id": SITE + "#person", "name": NAME, "url": SITE,
    "image": SITE + "assets/images/portrait-office-864.jpg",
    "jobTitle": ["Atmospheric Physicist", "STEM Educator", "Technology Consultant"],
    "address": {"@type": "PostalAddress", "addressLocality": "Ibadan", "addressRegion": "Oyo State", "addressCountry": "NG"},
    "alumniOf": {"@type": "CollegeOrUniversity", "name": "University of Ibadan"},
    "knowsAbout": ["Atmospheric physics", "Solar irradiance modelling", "Remote sensing", "STEM education",
                   "Curriculum development", "Web development", "Technology consultancy"],
    "sameAs": [s[0] for s in SOCIAL],
}


def page(name, title, desc, main, crumb=None, root=False, noindex=False, main_class="", ld=None):
    pre = "/" if root else ""
    form = "'self' https://api.web3forms.com" if name == "contact.html" else "'none'"
    csp = ("default-src 'self'; script-src 'self' 'sha256-34yN/0HLWdiUbCt1qwoA4f6y437marJyNK51BWop+4I='; style-src 'self'; "
           "img-src 'self' data:; font-src 'self'; connect-src 'self'; manifest-src 'self'; worker-src 'self'; frame-src 'none'; "
           f"base-uri 'self'; form-action {form}; object-src 'none'; upgrade-insecure-requests")
    graph = [{"@type": "WebSite", "@id": SITE + "#website", "url": SITE, "name": NAME, "inLanguage": "en",
              "publisher": {"@id": SITE + "#person"}}, PERSON]
    if name != "index.html" and not root:
        trail = [("index.html", "Home")] + (crumb or []) + [(name, title.split(" | ")[0])]
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": t, "item": url(h)} for i, (h, t) in enumerate(trail)]})
    if ld:
        graph.append(ld)
    structured = "" if root else (
        '  <script type="application/ld+json">' +
        json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("<", "\\u003c") +
        "</script>\n")
    seo = '  <meta name="robots" content="noindex">\n' if (root or noindex) else f'''  <link rel="canonical" href="{url(name)}">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="{NAME}">
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(desc)}">
  <meta property="og:url" content="{url(name)}">
  <meta property="og:image" content="{SITE}assets/images/og-image.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{NAME}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:creator" content="@ba_awoyemi">
  <meta name="twitter:image" content="{SITE}assets/images/og-image.png">
'''
    sprite = (CONTENT / "sprite.svg").read_text(encoding="utf-8").strip()
    cls = f' class="{main_class}"' if main_class else ""
    return f'''<!DOCTYPE html>
<html lang="en" class="no-js">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(title)}</title>
  <meta name="description" content="{e(desc)}">
  <meta http-equiv="Content-Security-Policy" content="{csp}">
  <meta name="referrer" content="strict-origin-when-cross-origin">
  <meta name="color-scheme" content="light dark">
  <meta name="theme-color" media="(prefers-color-scheme: light)" content="#ffffff">
  <meta name="theme-color" media="(prefers-color-scheme: dark)" content="#07110f">
  <meta name="author" content="{NAME}">
{seo}  <link rel="icon" href="{pre}favicon.ico" sizes="48x48">
  <link rel="icon" href="{pre}assets/icons/favicon.svg" type="image/svg+xml">
  <link rel="apple-touch-icon" href="{pre}assets/icons/apple-touch-icon.png">
  <link rel="manifest" href="{pre}manifest.webmanifest">
  <meta name="application-name" content="B. Awoyemi">
  <meta name="mobile-web-app-capable" content="yes">
  <meta name="apple-mobile-web-app-capable" content="yes">
  <meta name="apple-mobile-web-app-title" content="B. Awoyemi">
  <meta name="apple-mobile-web-app-status-bar-style" content="default">
  <link rel="preload" href="{pre}assets/fonts/fraunces-latin-600.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="preload" href="{pre}assets/fonts/inter-latin-regular.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="{pre}css/style.css">
  <script>{THEME_SCRIPT}</script>
{structured}</head>
<body>
  <!-- Generated by scripts/generate.py. Icons: Lucide (ISC), Simple Icons (CC0), Font Awesome Free (CC BY 4.0) -->
  {sprite}
  <a class="skip-link" href="#main">Skip to main content</a>
  <div class="progress" aria-hidden="true"></div>
  <div class="floaters" aria-hidden="true"><span></span><span></span><span></span><span></span><span></span></div>

{header(name, pre)}

  <main id="main"{cls}>
{main}  </main>

{footer(pre)}

  <button class="to-top" type="button" data-to-top aria-label="Back to top">{icon("i-chevron-up")}</button>
  <div class="toast" data-toast role="status" aria-live="polite">{icon("i-check")}<span data-toast-text></span></div>

  <script src="{pre}js/main.js" defer></script>
  <script src="{pre}js/pwa.js" defer></script>
</body>
</html>
'''
