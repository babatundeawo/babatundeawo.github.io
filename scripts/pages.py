"""The words and layout of each page. Run scripts/generate.py after editing."""
import json
from pathlib import Path

from shell import (CONTENT, EMAIL, RESUME_PDF, SITE, cta, e, ext, go, head, icon,
                   page_hero, section, social)

ROOT = Path(__file__).resolve().parent.parent
TESCOM = "https://oyostate.gov.ng/category/oyo-state-post-primary-schools-teaching-service-commission-tescom/"


def load(name):
    return json.loads((CONTENT / name).read_text(encoding="utf-8"))


# ---------------------------------------------------------------- shared data
AREAS = [
    ("atmosphere", "Atmospheric physics and climate research",
     "Radiative transfer, solar irradiance estimation and the behaviour of the atmosphere over tropical West Africa.",
     ["Radiative transfer", "Remote sensing", "MODIS data", "Model validation"], "research.html", "Read about the research"),
    ("energy", "Renewable energy data",
     "Turning satellite and ground measurements into estimates that help with solar and wind planning where stations are few.",
     ["Solar irradiance", "Wind statistics (Weibull)", "Python", "MATLAB and Ferret"], "research.html#studies", "See the studies"),
    ("stem", "STEM education",
     "Physics, Mathematics, Basic Science, ICT, coding and robotics, taught through demonstrations and problems learners can touch.",
     ["Physics", "Mathematics", "Scratch and Python", "micro:bit robotics"], "experience.html", "Where I teach"),
    ("curriculum", "Curriculum and teacher development",
     "Course design, digital pedagogy and assessment, and practical guidance for teachers on using AI responsibly.",
     ["Curriculum design", "Digital pedagogy", "Assessment", "Responsible AI"], "resources.html", "Open the resources"),
    ("platforms", "Websites and digital platforms",
     "School websites, record systems, results tools and learning portals that keep working on ordinary phones and weak networks.",
     ["HTML, CSS, JavaScript", "TypeScript and React", "Firebase", "WordPress"], "projects.html", "Browse the projects"),
    ("consulting", "Technology consultancy and leadership",
     "Helping schools and organisations choose, build and adopt tools, and leading the teams and programmes around them.",
     ["School development", "Programme management", "Mentoring", "Training"], "experience.html#consultancy", "See the consultancy work"),
]

# Newest start date first.
CURRENT = [
    ('Feb 2026 — Present', 'Volunteer', 'Programs Associate', 'STEM for Development', 'https://stemfordevelopment.org/', 'Strategic Programs Unit', ['Support strategic programme work with a distributed, international team.']),
    ('Nov 2026', 'Training', 'Trainer, Digital Pedagogy Training', 'Expand, Integrate and Strengthen Systems (EISS) Project', None, 'Teacher capacity building', ['Trained about 70 participants in digital pedagogy.']),
    ('2026 — Present', 'Volunteer', 'Youth Teacher', 'RCCG Kingdom Diplomats', 'https://rccgkingdomdiplomats.github.io/', 'Ibadan', ["Teach the Workers-in-Training, Believers' and Baptismal classes."]),
    ('Jan 2025 — Present', 'Employment', 'STEM Teacher', 'Oyo State Post-Primary Schools Teaching Service Commission (TESCOM)', 'https://oyostate.gov.ng/category/oyo-state-post-primary-schools-teaching-service-commission-tescom/', 'Oyo State', ['Teach Physics, Mathematics, Basic Science and ICT.', 'Use experiments, visual demonstrations and problem-based learning.', 'Run extracurricular coding and robotics; students have earned awards in regional STEM competitions.']),
    ('Jan 2022 — Present', 'Consultancy', 'Lead Consultant', 'Techbase Consultant Services', 'https://techbasengr.com.ng/', 'Ibadan', ['Lead STEM, coding, robotics and technology consultancy for schools and individuals.', 'Design curricula in Python, Scratch, web development, robotics and physical computing.', 'Build school websites, records systems and learning platforms.']),
    ('Jan 2022 — Present', 'Consultancy', 'Lead Consultant and STEM Educator', 'Knowledge Base International Schools', 'https://kbischools.com.ng/', 'Ibadan', ['Lead an integrated Mathematics, Physics and ICT curriculum.', 'Guide school leadership and teachers on technology-enabled learning, school development and student welfare.', 'Contributed to a 15% increase in enrolment in the first year.']),
]

EARLIER = [
    ('2017 — 2018', 'Research', 'Research Assistant', 'University of Ibadan', None, 'Atmospheric physics', ['Estimated all-sky direct solar irradiance from MODIS satellite data at 11 sites in Nigeria.']),
    ('2017 — 2022', 'Employment', 'Head of Training and Programs', 'Techbridge Consulting Limited', None, 'Lagos', ['Led robotics, coding and digital-skills programmes and managed the team.', 'Developed curricula; contributed to 80% customer growth.']),
    ('2016 — 2019', 'National programme', 'Physics and ICT Instructor', 'Federal Government NTeach Programme', None, 'Ibadan', ['Taught secondary Physics and ICT using visual learning strategies.']),
    ('2015 — 2016', 'Employment', 'Data Analyst', 'International Institute of Tropical Agriculture (IITA)', 'https://iita.org/', 'Socio-Economics Unit, Ibadan', ['Analysed farmer survey and climate-resilience data for West African countries with SPSS.']),
    ('2014 — 2015', 'National service', 'Teacher and Fellowship President', 'National Youth Service Corps', None, 'Akwa Ibom State', ['Taught Physics and ICT with visual aids.', "Served as President of the Redeemed Christian Corpers' Fellowship, Ikot Ekpene."]),
]

# The six projects with their own case study page.
CASES = [
    dict(slug="techbase", name="Techbase STEM Academy", kind="Company platform · Techbase Consultant Services",
         role="Lead Consultant: design, content and development",
         line="A company website with a free coding and robotics academy of 472 lessons across eight courses.",
         problem="Young people and adults who want to learn coding or robotics need a clear path, and schools need one place to see what Techbase offers.",
         built="A company website with a free learning portal: eight courses, 472 lessons and projects, accounts, saved progress and search.",
         features=["Courses in HTML, CSS, JavaScript, Python, Scratch, micro:bit robotics and Android",
                   "Free accounts with progress saved across devices", "Search across lessons",
                   "Lesson pages built from source files by a Python pipeline"],
         easier="Learners can start at home, continue on another device and reread pages they have opened while offline.",
         tech=["HTML", "CSS", "JavaScript", "Python"], live="https://techbasengr.com.ng/",
         code="https://github.com/techbaseng/techbaseng.github.io",
         phone="techbase", phone_alt="Techbase Academy home on a phone",
         shot_alt="Techbase Academy learning portal listing its courses"),
    dict(slug="kbi", name="Knowledge Base International Schools", kind="Client work · School website and portal",
         role="Lead Consultant: website and portal",
         line="A school website with admissions, documents and a portal for registers, score sheets and report cards.",
         problem="Families need admission details, fees information and forms, and staff need to keep attendance and results without repeating the same paperwork.",
         built="A school website with admission and contact forms, a documents library, and the KBI Portal for registers, score sheets and report cards.",
         features=["Admissions and contact forms", "Documents families can read and download",
                   "Attendance registers and score sheets", "Report cards produced from the same records"],
         easier="Parents can read documents before visiting and apply from a phone. Records are entered once and reused in reports.",
         tech=["HTML", "CSS", "JavaScript", "Firebase"], live="https://kbischools.com.ng/",
         code="https://github.com/kbischool/kbischool.github.io",
         phone="kbi", phone_alt="KBI Schools home on a phone", app="kbi-app",
         app_alt="KBI Portal overview on a phone, showing totals for the term",
         shot_alt="Knowledge Base International Schools home page"),
    dict(slug="termbook", name="Termbook", kind="Product · Built by Techbase",
         role="Design and development",
         line="Free attendance registers, score sheets and report cards for Nigerian secondary schools.",
         problem="Paper registers and hand-calculated scores take teachers many hours at term end and make mistakes easy.",
         built="Free daily registers, score sheets and report cards, with separate access for administrators, teachers and parents.",
         features=["Morning and afternoon attendance", "Totals, grades and positions worked out automatically",
                   "Score import from a spreadsheet", "Installs on a phone and keeps working offline"],
         easier="Teachers stop adding up scores by hand, and the register still works when the network drops.",
         tech=["JavaScript", "Firebase", "PWA"], live="https://termbook.github.io/",
         code="https://github.com/termbook/termbook.github.io",
         phone="termbook", phone_alt="Termbook home on a phone", app="termbook-app",
         app_alt="Termbook school overview on a phone, showing totals for the term",
         shot_alt="Termbook landing page with a sample attendance register"),
    dict(slug="raissat", name="RAISSAT Digital Food Systems", kind="Community impact project · FUTA, Akure",
         role="Design and development",
         line="Registration, assessments, certificates and a toolkit directory for a digital agriculture training programme.",
         problem="A training programme needs to register participants, measure what they learned, issue certificates and report its impact.",
         built="Registration, pre and post assessments, certificates, a searchable directory of digital tools and an administrator dashboard.",
         features=["Participant registration and dashboard", "Pre- and post-training assessments",
                   "Certificates", "Searchable toolkit directory with contributions", "Administrator reporting and export"],
         easier="Organisers can compare before and after results and export records instead of collating forms by hand.",
         tech=["TypeScript", "React", "Firebase"], live="https://agrictool.raissat.org/",
         code="https://github.com/agrictool/agrictool.github.io",
         phone="raissat", phone_alt="RAISSAT platform home on a phone", app="raissat-app",
         app_alt="RAISSAT participant dashboard on a phone, showing three phases complete",
         shot_alt="RAISSAT Digital Food Systems home page"),
    dict(slug="kingdom-diplomats", name="Kingdom Diplomats Church Platform", kind="Volunteer work · Community platform",
         role="Design and development",
         line="A public church website with a portal for members and administrators.",
         problem="Membership, attendance, visitor follow-up and finance are hard to manage across paper and chat messages.",
         built="A public church website with a members' and administrators' portal and access based on each person's role.",
         features=["Online visitor registration and prayer requests", "Role-based access",
                   "Membership and attendance records", "Finance entries that need a second person's approval"],
         easier="Visitors can register online, and records that used to sit in several places have one home.",
         tech=["JavaScript", "Firebase"], live="https://rccgkingdomdiplomats.github.io/",
         code="https://github.com/rccgkingdomdiplomats/rccgkingdomdiplomats.github.io",
         phone="kingdom", phone_alt="Kingdom Diplomats church home on a phone",
         shot_alt="RCCG Kingdom Diplomats website home page"),
    dict(slug="global-warming", name="Global Warming Explorer", kind="Personal project · Climate education",
         role="Design, writing and development",
         line="A free guided course with a data explorer, climate simulator and footprint calculator.",
         problem="Climate science is often taught as facts to memorise, with little to try out.",
         built="A guided course with a data explorer, climate simulator, footprint calculator and classroom check-ins.",
         features=["Guided course and glossary", "Data explorer and simulator", "Carbon footprint calculator",
                   "Worksheets and a teacher's packet"],
         easier="Teachers get ready material, and students can explore the ideas themselves.",
         tech=["HTML", "CSS", "JavaScript"], live=SITE + "globalwarming/",
         code="https://github.com/babatundeawo/globalwarming",
         phone="warming", phone_alt="Global Warming Explorer on a phone",
         shot_alt="Global Warming Explorer home page with the Earth seen from space"),
]
SHOT_SIZE = {"kingdom-diplomats": (1200, 366)}
SHOT_FILE = {"kingdom-diplomats": "kingdom", "global-warming": "warming"}


# Technology tags come from data/projects.json so they match the directory.
_TAGS = {p["repo"]: p["tags"] for p in json.loads((ROOT / "data/projects.json").read_text(encoding="utf-8"))["projects"]}
for _case in CASES:
    _case["tech"] = _TAGS[_case["code"]]


def desktop(c, lazy=True):
    w, h = SHOT_SIZE.get(c["slug"], (1200, 554))
    f = SHOT_FILE.get(c["slug"], c["slug"])
    load_attr = ' loading="lazy" decoding="async"' if lazy else ""
    return f'<div class="shot"><img src="assets/images/projects/{f}-desktop.webp" width="{w}" height="{h}" alt="{e(c["shot_alt"])}"{load_attr}></div>'


def phone_img(f, alt):
    return f'<div class="shot shot--phone"><img src="assets/images/projects/{f}-phone.webp" width="480" height="835" alt="{e(alt)}" loading="lazy" decoding="async"></div>'


def showcase(c):
    tech = "".join(f"<li>{t}</li>" for t in c["tech"])
    page_name = f'project-{c["slug"]}.html'
    return f'''<article class="showcase reveal">
          <a class="showcase__media" href="{page_name}" tabindex="-1" aria-hidden="true">{desktop(c)}</a>
          <div class="showcase__body">
            <p class="kicker">{c["kind"]}</p>
            <h3><a href="{page_name}">{c["name"]}</a></h3>
            <dl class="pb"><div><dt>Problem</dt><dd>{c["problem"]}</dd></div><div><dt>What I built</dt><dd>{c["built"]}</dd></div></dl>
            <ul class="tags" aria-label="Technologies">{tech}</ul>
            <div class="project__links">{go(page_name, "Case study", "link-pill link-pill--primary")}{ext(c["live"], "Live site")}{ext(c["code"], "Source")}</div>
          </div>
        </article>'''


def role_item(r, full=True):
    when, kind, title, org, link, place, points = r
    org_html = f'<a href="{link}" target="_blank" rel="noopener noreferrer">{org}<span class="sr-only"> (opens in new tab)</span></a>' if link else org
    body = '<ul class="role__points">' + "".join(f"<li>{p}</li>" for p in points) + "</ul>" if full else ""
    now = " role--now" if "Present" in when else ""
    start, _, end = when.partition(" — ")
    end_html = f'<span class="role__end">to {end.replace("Present", "present")}</span>' if end else ""
    return f'''<li class="role{now} reveal">
            <p class="role__when"><span class="role__start">{start}</span>{end_html}</p>
            <div class="role__card">
              <p class="role__kind">{kind}</p>
              <h3>{title}</h3>
              <p class="role__org">{org_html}</p>
              <p class="role__place">{icon("i-map-pin")}{place}</p>{body}
            </div>
          </li>'''


def figures():
    data = [("5,000+", "pupils taught", "experience.html"), ("200+", "teachers trained", "experience.html"),
            ("11", "partner schools and organisations with Techbase", "project-techbase.html"),
            ("47", "public projects", "projects.html"), ("472", "free lessons and projects in Techbase Academy", "project-techbase.html"),
            ("7", "flagship platforms", "projects.html#flagship")]
    return '<dl class="figures">' + "".join(
        f'<div class="reveal"><dt>{t}</dt><dd><a href="{h}">{n}</a></dd></div>' for n, t, h in data) + "</dl>"


def cert_card(c):
    link = ""
    if c["file"]:
        link = (f'<p class="creds__link"><a class="link-pill" href="{c["file"]}" data-lightbox="{c["title"]}">View '
                f'{"letter" if "Programs Associate" in c["title"] else "certificate"}{icon("i-arrow-up-right")}</a></p>')
    return f'<li class="card reveal"><strong>{c["title"]}</strong><small>{c["by"]}</small>{link}</li>'


# Excerpts, word for word, from the testimonials published on the Techbase website.
QUOTES = [
    ("Our school has partnered with Techbase Consultant Services in recent years, and the impact on our students&#8217; digital and STEM education has been exceptional.",
     "Mrs Funke Okikiolu", "Proprietress, KBI Schools"),
    ("Techbase has not only taught my children to code but has nurtured their confidence, creativity, problem-solving abilities, and passion for technology.",
     "Edith Ahonkhai", "Parent"),
    ("Techbase Consultant Services has helped our teachers prepare lessons and assessments by introducing practical AI tools for education.",
     "Mr Adeoti Kolawole", "Principal, ISCGS Iseyin"),
    ("Joining a training programme with TechBase Consultant Services last December completely transformed my approach to content creation and personal branding.",
     "Modupe Oladipo", "Food Scientist, International Institute of Tropical Agriculture (IITA)"),
]


def testimonials():
    items = "".join(f'''<li class="quote reveal"><figure><blockquote><p>{q}</p></blockquote>
            <figcaption><strong>{n}</strong><span>{r}</span></figcaption></figure></li>''' for q, n, r in QUOTES)
    return section(head("Testimonials", "What people say about Techbase.") +
                   f'\n        <ul class="quotes">{items}</ul>\n        <p class="section__more"><a class="text-link" href="https://techbasengr.com.ng/testimonials/" target="_blank" rel="noopener noreferrer">Read them in full on the Techbase website{icon("i-arrow-up-right")}</a></p>')


# ---------------------------------------------------------------- gallery
# Captions describe the activity only. Never name a pupil here.
ALBUMS = [
    ("Coding and web development", "Secondary pupils writing Scratch programs and web pages.", [
        (40, "Building a Scratch maths game as a class"), (21, "Programming a quiz game in Scratch"),
        (30, "Styling a web page with CSS"), (29, "Writing code in the computer lab"),
        (32, "A Scratch space game in progress"), (33, "Following a game build on the big screen"),
        (34, "Debugging together"), (41, "Hands on the keyboard"), (42, "Working it out in a group"),
        (43, "Concentrating on a task"), (37, "A project team"), (38, "Pair programming"),
        (36, "A practical session in full swing"), (44, "Girls at work on their laptops"),
        (35, "A class celebrating"), (39, "End of a lively session"), (3, "Laptop lesson"),
        (45, "Teaching in a school computer lab"), (46, "Block coding on a desktop computer"),
        (31, "In the science laboratory"),
    ]),
    ("Coding clubs for younger pupils", "Early block coding, mostly in small groups.", [
        (28, "Coaching a Scratch class"), (27, "Trying out their programs"), (9, "Gathered around the laptops"),
        (13, "Coding club in session"), (14, "Helping with a Scratch exercise"), (15, "Guiding a group"),
        (17, "Following a Scratch activity card"), (18, "Sharing laptops"), (10, "A community coding session"),
    ]),
    ("Robotics and STEM outreach", "Robotics kits, STEM sessions for girls and community outreach.", [
        (5, "Building a robotics model"), (4, "Showing off a finished model"), (2, "A whole school group with robotics kits"),
        (7, "Discussion during a STEM Girls session"), (8, "Introducing robotics"), (6, "STEM Girls presentation"),
        (11, "A crowded outreach session"),
    ]),
    ("Digital skills", "Presentation and computer skills practice.", [
        (22, "Preparing slides about the planets"), (23, "Researching and presenting"), (1, "Working on solar system slides"),
        (19, "A planets presentation project"), (20, "Group work on slides"), (24, "Building presentations"),
        (25, "Slides on transport"), (26, "Learning alongside the class"), (12, "Giving instructions"), (16, "Practice time"),
    ]),
]
HOME_PHOTOS = [28, 40, 5, 22, 34, 39]


def shot_link(n, caption, group):
    base = f"assets/images/gallery/{n:02d}"
    return (f'<li class="photos__item reveal"><a href="{base}.webp" data-lightbox="{caption}" data-group="{group}">'
            f'<img src="{base}-480.webp" width="640" height="480" alt="{caption}" loading="lazy" decoding="async"></a></li>')


def gallery():
    total = sum(len(a[2]) for a in ALBUMS)
    main = page_hero("Gallery", "Teaching in action.",
                     f"{total} photographs from classrooms, coding clubs and STEM outreach. Tap any photo to enlarge it.",
                     crumbs=[("index.html", "Home")])
    for i, (title, lede, shots) in enumerate(ALBUMS):
        items = "".join(shot_link(n, c, i) for n, c in shots)
        main += section(head(f"{len(shots)} photos", title) + f'\n        <ul class="photos">{items}</ul>')
    return dict(title="Gallery | Babatunde Ayoola Awoyemi",
                desc="Photographs of coding, robotics and STEM sessions taught by Babatunde Ayoola Awoyemi.",
                main=main + cta())


def home_photos():
    captions = {n: c for _, _, shots in ALBUMS for n, c in shots}
    items = "".join(shot_link(n, captions[n], "home") for n in HOME_PHOTOS)
    return section(head("In the classroom", "Teaching in action.") +
                   f'\n        <ul class="photos photos--home">{items}</ul>\n        <p class="section__more">{go("gallery.html", "See all the photos", "text-link")}</p>')


# ---------------------------------------------------------------- home
def home():
    photo = "assets/images/portrait-office"
    hero = f'''    <section class="hero">
      <div class="hero__bg" aria-hidden="true"></div>
      <div class="container hero__grid">
        <div class="hero__copy">
          <p class="eyebrow hero__enter">Atmospheric physics · STEM education · Technology</p>
          <h1 class="hero__title hero__enter">Science, education and technology, brought together to create <span class="hl">meaningful impact</span>.</h1>
          <p class="hero__lead hero__enter">I'm Babatunde Ayoola Awoyemi, an atmospheric physicist, STEM educator and technology consultant. My work spans climate research, science education and practical digital solutions that help people, schools and organisations solve real problems.</p>
          <div class="hero__actions hero__enter">
            {go("projects.html", "Explore my work")}
            <a class="btn btn--ghost" href="about.html">Get to know me</a>
            <a class="btn btn--text" href="{RESUME_PDF}" download>{icon("i-download")} Download resume</a>
          </div>
        </div>
        <figure class="portrait-office hero__enter hero__enter--late">
          <picture>
            <source type="image/avif" srcset="{photo}-480.avif 480w, {photo}-720.avif 720w, {photo}-864.avif 864w" sizes="(min-width: 56rem) 30rem, 90vw">
            <source type="image/webp" srcset="{photo}-480.webp 480w, {photo}-720.webp 720w, {photo}-864.webp 864w" sizes="(min-width: 56rem) 30rem, 90vw">
            <img src="{photo}-720.jpg" width="720" height="719" alt="Babatunde Ayoola Awoyemi seated at a desk with a laptop" fetchpriority="high">
          </picture>
          <figcaption>{icon("i-map-pin")} Ibadan, Nigeria</figcaption>
        </figure>
      </div>
    </section>
    <div class="strip"><ul class="container strip__list">
      <li>Atmospheric Physicist</li><li>STEM Educator</li><li>Technology Consultant</li><li>Digital Solutions Builder</li>
    </ul></div>
'''
    about = section(f'''<div class="split">
          {head("About", "A little about who I am.")}
          <div class="prose reveal">
            <p>I trained as a physicist at the University of Ibadan, where my master's research estimated sunlight reaching the ground through cloud and haze using satellite data.</p>
            <p>Alongside research I have taught and built programmes for more than a decade: in public and private schools, with my own consultancy, and as a volunteer. When a school or community needs a tool that does not exist yet, I build it.</p>
            <p>{go("about.html", "Read my story", "text-link")}</p>
          </div>
        </div>''')
    rows = "".join(f'''<li class="area reveal">
            <span class="area__no" aria-hidden="true">{i:02d}</span>
            <h3><a href="expertise.html#{a[0]}">{a[1]}</a></h3>
            <p>{a[2]}</p>
          </li>''' for i, a in enumerate(AREAS, 1))
    expertise = section(head("Areas of expertise", "Where science, learning and technology meet.") +
                        f'\n        <ol class="areas">{rows}</ol>', sunken=True)
    timeline = "".join(role_item(r, full=False) for r in CURRENT + EARLIER[:2])
    journey = section(head("Experience", "My professional journey.") +
                      f'\n        <ol class="roles roles--brief">{timeline}</ol>\n        <p class="section__more">{go("experience.html", "View full professional experience")}</p>')
    achievements = section(head("Achievements", "Work that extends beyond the job title.",
                                "Tools and lessons built for schools, learners and community groups.") +
                           "\n        " + figures() + '''
        <ul class="ticks reveal">
          <li>Selected as Programs Associate, STEM for Development (2026)</li>
          <li>Certificate of Appreciation, Rise Conference 1.0 (2024)</li>
          <li>M.Sc. irradiance model: 19.7% annual RMSD, against 31.5% for NASA SSE</li>
        </ul>''', sunken=True)
    research_band = section(f'''<div class="band reveal">
          <div>
            <p class="eyebrow">Research</p>
            <h2>Exploring the science behind our atmosphere.</h2>
            <p>How much direct sunlight reaches the ground in Nigeria when the sky is not clear? My M.Sc. work coupled a clear-sky model with satellite cloud data at 11 sites to find out.</p>
            <div class="band__actions">{go("research.html", "Explore the research", "btn btn--light")}</div>
          </div>
          <p class="band__figure"><strong>19.7%</strong><span>annual RMSD against ground measurements, compared with 31.5% for NASA SSE (lower is better)</span></p>
        </div>''', cls="band-section")
    projects = section(head("Selected projects", "Built to be used.") + "\n        " +
                       '<div class="showcases">' + "".join(showcase(c) for c in CASES) + '</div>' +
                       f'\n        <p class="section__more">{go("projects.html", "See all 47 projects")}</p>', sunken=False)
    edu = section(f'''<div class="split">
          {head("Education", "The foundation behind my work.")}
          <ol class="edu-list">
            <li class="reveal"><span>2019</span><h3>M.Sc. Physics (Atmospheric Physics)</h3><p>University of Ibadan</p></li>
            <li class="reveal"><span>2014</span><h3>B.Sc. Physics</h3><p>University of Ibadan</p></li>
          </ol>
        </div>''', sunken=True)
    groups = load("certificates.json")
    picks = ["Digital Pedagogy", "Data Analysis and Visualisation", "Digital Agriculture", "YALI"]
    chosen = [c for p in picks for g in groups for c in g["items"] if c["title"].startswith(p)]
    creds = section(head("Credentials", "Learning that keeps going.") +
                    f'\n        <ul class="creds">{"".join(cert_card(c) for c in chosen)}</ul>\n        <p class="section__more">{go("credentials.html", "All credentials", "text-link")}</p>')
    res = section(head("Resources", "Ideas, resources and knowledge worth sharing.") +
                  "\n        " + resource_list(RESOURCES[:3]) +
                  f'\n        <p class="section__more">{go("resources.html", "All resources", "text-link")}</p>', sunken=True)
    return dict(title="Babatunde Ayoola Awoyemi | Atmospheric Physicist, STEM Educator, Technology Consultant",
                desc="Atmospheric physicist, STEM educator and technology consultant in Ibadan, Nigeria: climate research, science education and practical digital platforms.",
                main=hero + about + expertise + journey + achievements + research_band + projects + home_photos() + testimonials() + edu + creds + res + cta())


# ---------------------------------------------------------------- about
def about():
    p = "assets/images/babatunde"
    body = section(f'''<div class="about">
          <div class="prose reveal">
            <h2>From solar radiation to school portals</h2>
            <p>My starting point is physics. At the University of Ibadan I studied the structure and variability of the Sun for my first degree, then moved to the atmosphere for my master's: estimating the direct sunlight that reaches the ground through clouds, using data from NASA's MODIS satellites.</p>
            <p>Teaching runs through the same years. I taught during national service in Akwa Ibom, then with the NTeach programme, led training programmes in Lagos, and now teach STEM subjects with the Oyo State Post-Primary Schools Teaching Service Commission (TESCOM).</p>
            <p>Working inside schools shows where time is lost: registers, score sheets, fees, lesson notes. I learned to build the websites and apps that deal with those problems, and founded that work within Techbase Consultant Services.</p>
            <h2>What I care about</h2>
            <ul class="ticks">
              <li>Science explained so that learners can test it for themselves</li>
              <li>Tools that work on the phones and networks people actually have</li>
              <li>Claims that can be checked against evidence</li>
              <li>Service in my community, in classrooms and at church</li>
            </ul>
            <h2>Where I am heading</h2>
            <p>I am interested in doctoral study and research collaboration in atmospheric radiation, remote sensing, renewable energy and climate.</p>
          </div>
          <figure class="about__photo reveal">
            <picture>
              <source type="image/avif" srcset="{p}-320.avif 320w, {p}-480.avif 480w, {p}-646.avif 646w" sizes="(min-width: 56rem) 24rem, 90vw">
              <source type="image/webp" srcset="{p}-320.webp 320w, {p}-480.webp 480w, {p}-646.webp 646w" sizes="(min-width: 56rem) 24rem, 90vw">
              <img src="{p}-480.jpg" width="480" height="495" alt="Portrait of Babatunde Ayoola Awoyemi smiling with arms folded" loading="lazy" decoding="async">
            </picture>
            <figcaption>English, Yoruba and Nigerian Pidgin; basic French.</figcaption>
          </figure>
        </div>''')
    edu = section(head("Education", "The foundation behind my work.") + '''
        <ol class="edu-list">
          <li class="reveal"><span>Completed March 2019</span><h3>M.Sc. Physics (Atmospheric Physics), University of Ibadan</h3><p>Project: Parametric Estimation of Direct Irradiance under All-Sky Conditions from Publicly Available Satellite Datasets.</p></li>
          <li class="reveal"><span>Completed April 2014</span><h3>B.Sc. Physics, University of Ibadan</h3><p>Project: Investigating Solar Dynamics: Unveiling the Intricacies of Solar Structure and Variability.</p></li>
          <li class="reveal"><span>2002 — 2008</span><h3>Federal Government College, Ogbomoso</h3></li>
          <li class="reveal"><span>1994 — 2002</span><h3>Ronk New Age Nursery and Primary School</h3></li>
        </ol>''', sunken=True)
    return dict(title="About | Babatunde Ayoola Awoyemi",
                desc="Physicist by training, teacher and builder by practice: the story behind Babatunde Ayoola Awoyemi's research, teaching and technology work.",
                main=page_hero("About", "A little about who I am.", "Physicist by training, teacher and builder by practice, based in Ibadan, Nigeria.") + body + edu + cta())


# ---------------------------------------------------------------- expertise
def expertise():
    rows = ""
    for i, (ident, name, text, tags, href, label) in enumerate(AREAS, 1):
        chips = "".join(f'<li class="chip">{t}</li>' for t in tags)
        rows += section(f'''<div class="feature reveal">
          <span class="feature__no" aria-hidden="true">{i:02d}</span>
          <div><h2>{name}</h2><p>{text}</p></div>
          <div><ul class="chips">{chips}</ul><p>{go(href, label, "text-link")}</p></div>
        </div>''', sunken=i % 2 == 0, ident=ident, cls="section--tight")
    return dict(title="Expertise | Babatunde Ayoola Awoyemi",
                desc="Atmospheric physics, renewable energy data, STEM education, curriculum design, web platforms and technology consultancy.",
                main=page_hero("Expertise", "Where science, learning and technology meet.", "Six connected areas of work. Each one links to evidence of it.") + rows + cta())


# ---------------------------------------------------------------- experience
def experience():
    now = section(head("Now", "Current roles") + f'\n        <ol class="roles">{"".join(role_item(r) for r in CURRENT)}</ol>', ident="consultancy")
    then = section(head("Before", "Earlier roles") + f'\n        <ol class="roles">{"".join(role_item(r) for r in EARLIER)}</ol>', sunken=True)
    extra = section(head("Service", "Beyond the job title") + '''
        <div class="cols">
          <div class="reveal"><h3>Community and volunteering</h3><ul class="ticks"><li>STEM Education Mentor, Education Support Network, since February 2020</li><li>Volunteer STEM Educator, Ivory Comprehensive College, since November 2016</li><li>Member of the NYSC SERVICOM group during national service</li></ul></div>
          <div class="reveal"><h3>Professional service</h3><ul class="ticks"><li>Standardised examination papers for Knowledge Base International Schools, 2026/2027</li><li>Logistics for the Akinyele Maths and Science Challenge, 2026</li><li>Built the Akinyele Spelling Challenge website</li><li>Prepared a 12-week midweek curriculum for youths</li><li>Research consulting, data analysis and journal editing</li></ul></div>
          <div class="reveal"><h3>Earlier placements</h3><ul class="ticks"><li>Presiding Officer, INEC, 2015</li><li>Industrial trainee, Nigerian Institute of Radiation Protection and Research, 2012–2013</li><li>Industrial trainee, Broadcasting Corporation of Oyo State, 2011–2012</li></ul></div>
        </div>''')
    return dict(title="Experience | Babatunde Ayoola Awoyemi",
                desc="Teaching, consultancy, research, data analysis and volunteer roles held by Babatunde Ayoola Awoyemi since 2012.",
                main=page_hero("Experience", "My professional journey.", "Employment, consultancy, research and volunteer work, each labelled for what it is.",
                               after=f'\n        <div class="hero__actions hero__enter">{go("resume.html", "View resume")}</div>') + now + then + extra + cta())


# ---------------------------------------------------------------- research
STATIONS = [  # name, model, measured, NASA SSE: annual mean beam normal irradiance, W/m²
    ("Port Harcourt", 101.4, 121.4, 186.7), ("Lagos", 103.0, 116.0, 224.4), ("Ikeja", 103.3, 135.9, 196.5),
    ("Nsukka", 168.8, 132.3, 213.9), ("Shagamu", 106.9, 144.8, 211.8), ("Ondo", 109.0, 160.1, 196.7),
    ("Lokoja", 172.2, 154.8, 219.3), ("Makurdi", 180.3, 147.6, 226.2), ("Bida", 194.7, 183.7, 234.4),
    ("Abuja", 190.5, 168.1, 233.2), ("Yola", 204.3, 202.9, 246.1),
]
RMSD = [("Annual, all sites", 19.7, 31.5), ("Monsoon zone", 14.7, 28.9), ("Tropical savanna", 22.2, 34.9),
        ("Rainy season", 22.4, 27.5), ("Dry season", 21.2, 33.9)]


def rmsd_chart():
    rows, y = "", 8
    for label, mine, nasa in RMSD:
        rows += f'<text class="c-label" x="0" y="{y + 12}">{label}</text>'
        for j, (val, cls) in enumerate(((mine, "c-a"), (nasa, "c-b"))):
            by, w = y + 20 + j * 18, val * 8
            rows += (f'<path class="{cls}" d="M0 {by}h{w - 4:.1f}a4 4 0 0 1 4 4v6a4 4 0 0 1-4 4H0z">'
                     f'<title>{label}, {"this model" if j == 0 else "NASA SSE"}: {val}%</title></path>'
                     f'<text class="c-value" x="{w + 8:.1f}" y="{by + 11}">{val}%</text>')
        y += 68
    desc = "; ".join(f"{a}: model {b}%, NASA SSE {c}%" for a, b, c in RMSD)
    return f'''<figure class="card chart reveal">
          <h3>Error against ground measurements (RMSD, lower is better)</h3>
          <ul class="legend"><li><span class="key key--a"></span>This model</li><li><span class="key key--b"></span>NASA SSE</li></ul>
          <svg viewBox="0 0 340 {y}" role="img" aria-label="{e(desc)}">{rows}</svg>
        </figure>'''


def research():
    rows = "".join(f"<tr><th scope=\"row\">{n}</th><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for n, a, b, c in STATIONS)
    interests = "".join(f'<li class="chip">{t}</li>' for t in [
        "Atmospheric radiative transfer and energy balance", "Aerosol, cloud and radiation interactions",
        "Remote sensing and data assimilation", "Solar irradiance variability", "Vegetation and atmosphere interactions",
        "Carbon and methane dynamics", "Climate extremes", "Renewable energy and climate"])
    main = page_hero("Research", "Exploring the science behind our atmosphere.",
                     "Atmospheric radiation, satellite data and renewable energy, with a focus on tropical West Africa.",
                     after=f'\n        <div class="hero__actions">{go("#invite", "Invite me to a project")}</div>')
    main += section(f'''<div class="split">
          {head("M.Sc. research", "Sunlight through a cloudy sky")}
          <div class="prose reveal">
            <p><strong>The question.</strong> Solar projects need to know how much direct sunlight reaches the ground, but measuring stations are few. Can freely available satellite data fill the gap, including when there is cloud?</p>
            <p><strong>The method.</strong> I combined the Yang clear-sky broadband model with a satellite-based cloud transmittance scheme, using monthly MODIS Terra and Aqua data from 2007 to 2012, processed with Ferret and MATLAB.</p>
            <p><strong>The check.</strong> Estimates for 11 sites were compared with ground measurements from the TRODAN network, and with the NASA Surface meteorology and Solar Energy (SSE) product.</p>
            <p><strong>The result.</strong> Annual RMSD was 19.7% for the model and 31.5% for NASA SSE; in the monsoon zone, 14.7% and 28.9%.</p>
          </div>
        </div>
        <div class="two">
          {rmsd_chart()}
          <figure class="card reveal table-card">
            <h3>Annual mean direct irradiance by site (W/m²)</h3>
            <div class="table-wrap" tabindex="0" role="region" aria-label="Table of irradiance by site">
              <table><thead><tr><th scope="col">Site</th><th scope="col">Model</th><th scope="col">Measured</th><th scope="col">NASA SSE</th></tr></thead><tbody>{rows}</tbody></table>
            </div>
          </figure>
        </div>''')
    fig = (CONTENT / "sun-figure.html").read_text(encoding="utf-8")
    main += section(f'''<div class="split">
          {head("Explore", "A clear day of sunlight", "Move the sun to see how irradiance rises and falls. This is an idealised illustration, not data from the study.")}
          {fig}
        </div>''', sunken=True)
    main += section(head("Other studies", "Wind, and the Sun itself") + '''
        <div class="two">
          <article class="card reveal"><p class="kicker">Wind energy · Nsukka</p><h3>Wind-speed distributions for energy planning</h3><p>Fitted Weibull and Maximum Entropy Principle distributions to wind-speed data (R² from 0.90 to 0.99) and described seasonal patterns relevant to placing turbines.</p></article>
          <article class="card reveal"><p class="kicker">Undergraduate · 2013–2014</p><h3>Investigating solar dynamics</h3><p>Studied the Sun's structure, radiative processes, plasma dynamics and solar cycle, flares and coronal mass ejections, and their effects on Earth's magnetosphere, ionosphere and climate.</p></article>
        </div>
        <p class="note">These studies are unpublished manuscripts.</p>''', ident="studies")
    main += section(head("Interests", "Where I want to work next", "I am interested in doctoral study and research collaboration in these areas.") +
                    f'\n        <ul class="chips">{interests}</ul>', sunken=True)
    mail = (f"mailto:{EMAIL}?subject=Project%20invitation&amp;body=Project%20title%3A%0AThe%20question%3A%0A"
            "Data%20or%20methods%3A%0AThe%20role%20you%20have%20in%20mind%3A%0ATimeline%3A%0A")
    main += section(head("Collaborate", "Invite me to a project", "If your work touches atmospheric radiation, remote sensing, renewable energy or climate, I would like to hear about it.", ident="invite-title") + f'''
        <div class="two">
          <article class="card reveal"><h3>What I can bring</h3><ul class="ticks"><li>Satellite data processing (MODIS) with Ferret and MATLAB</li><li>Solar irradiance modelling under clear and cloudy skies</li><li>Checking estimates against ground measurements</li><li>Fitting wind-speed distributions for energy studies</li></ul></article>
          <article class="card reveal"><h3>What to send</h3><ul class="ticks"><li>The question you are working on</li><li>The data or methods involved</li><li>The role you have in mind for me</li><li>Your timeline</li></ul></article>
        </div>
        <div class="hero__actions">{go("contact.html", "Invite me to a project")}<a class="btn btn--ghost" href="{mail}">Email the invitation</a></div>''', ident="invite")
    return dict(title="Research | Babatunde Ayoola Awoyemi",
                desc="Atmospheric physics research: estimating all-sky direct solar irradiance over Nigeria from MODIS satellite data, wind energy statistics and solar dynamics.",
                main=main)


# ---------------------------------------------------------------- projects
def projects():
    data = json.loads((ROOT / "data/projects.json").read_text(encoding="utf-8"))
    icons = load("project-icons.json")
    by_live = {c["code"]: c for c in CASES}
    accounts = [("personal", "Personal"), ("techbase", "Techbase"), ("kbi", "Knowledge Base Schools"),
                ("termbook", "Termbook"), ("agrictool", "Agrictool"), ("rccg", "Kingdom Diplomats")]
    names = dict(accounts)
    tags = sorted({t for p in data["projects"] for t in p["tags"]}, key=str.lower)
    groups = ""
    for tier in data["tiers"]:
        cards = ""
        for p in [x for x in data["projects"] if x["tier"] == tier["id"]]:
            case = by_live.get(p["repo"])
            live = case["live"] if case else p["live"]
            links = ""
            if case:
                links += go(f'project-{case["slug"]}.html', "Case study", "link-pill link-pill--primary")
            if live:
                links += ext(live, "Live site", "link-pill" if case else "link-pill link-pill--primary")
            links += ext(p["repo"], "Source")
            badge = '<span class="badge badge--live">Live</span>' if live else '<span class="badge">Source only</span>'
            kind = "Featured" if tier["id"] == "flagship" else p.get("kind", "")
            if kind:
                badge = f'<span class="project__badges"><span class="badge">{kind}</span>{badge}</span>'
            chips = "".join(f"<li>{e(t)}</li>" for t in p["tags"])
            cards += f'''<li data-account="{p["account"]}" data-tags="{e("|".join(p["tags"]))}" data-rank="{p["rank"]}" data-name="{e(p["title"])}"{" data-featured" if p["tier"] == "flagship" else ""}>
            <article class="card project">
              <div class="project__top"><span class="project__icon">{icon(icons.get(p["title"], "i-rocket"))}</span>{badge}</div>
              <h3>{e(p["title"])}</h3>
              <p class="project__account">{names[p["account"]]}</p>
              <p>{e(p["summary"])}</p>
              <ul class="tags" aria-label="Technologies">{chips}</ul>
              <div class="project__links">{links}</div>
            </article>
          </li>
          '''
        groups += f'''
      <section class="group" id="{tier["id"]}" aria-labelledby="g-{tier["id"]}">
        <div class="group__head"><h2 id="g-{tier["id"]}">{tier["title"]}</h2><p class="group__blurb">{tier["blurb"]}</p></div>
        <ul class="cards">
          {cards}</ul>
      </section>'''
    buttons = '<button class="filter" type="button" data-filter="all" aria-pressed="true">All accounts</button>' + "".join(
        f'<button class="filter" type="button" data-filter="{k}" aria-pressed="false">{v}</button>' for k, v in accounts)
    opt = lambda v, t: f'<option value="{e(v)}">{e(t)}</option>'
    controls = f'''<div class="controls">
        {"".join(f'<span id="{k}"></span>' for k, _ in accounts)}
        <div class="filters" role="group" aria-label="Filter projects by account">{buttons}</div>
        <label class="search"><span class="sr-only">Search projects</span>{icon("i-search")}<input type="search" data-search placeholder="Search projects" autocomplete="off" spellcheck="false"></label>
        <div class="refine">
          <label>Category <select data-category>{opt("", "All")}{"".join(opt(t["id"], t["title"]) for t in data["tiers"])}</select></label>
          <label>Technology <select data-tech>{opt("", "All")}{"".join(opt(t, t) for t in tags)}</select></label>
          <label>Sort <select data-sort>{opt("rank", "Most important first")}{opt("name", "Name, A to Z")}</select></label>
          <label class="check"><input type="checkbox" data-featured-only> Featured only</label>
          <button class="link-pill" type="button" data-reset>Clear filters</button>
        </div>
        <p class="results-status" data-status role="status" aria-live="polite"></p>
      </div>'''
    main = page_hero("Projects", "What I've built, most important first.",
                     f'{len(data["projects"])} public projects across six GitHub accounts. Platforms serving schools, organisations and communities come first. Live links last checked {data["liveLastChecked"]}.')
    main += section(head("Case studies", "Six worth a closer look") + "\n        " +
                    '<ul class="casegrid">' + "".join(
                        f'<li class="reveal"><a href="project-{c["slug"]}.html">{desktop(c)}<span class="casegrid__name">{c["name"]}</span><span class="casegrid__line">{c["line"]}</span></a></li>' for c in CASES) + "</ul>",
                    sunken=True, cls="section--tight")
    main += f'''    <div class="container directory" data-projects>
      {controls}{groups}
      <div class="empty" data-empty hidden>{icon("i-search")}<h2>No projects match</h2><p>Try a different word or clear the filters.</p><button class="btn btn--ghost" type="button" data-reset>Clear filters</button></div>
    </div>
'''
    return dict(title="Projects | Babatunde Ayoola Awoyemi",
                desc="School systems, learning platforms, community websites and web apps built by Babatunde Ayoola Awoyemi, searchable by account, category and technology.",
                main=main + cta())


def case_page(i):
    c = CASES[i]
    nxt = CASES[(i + 1) % len(CASES)]
    tech = "".join(f'<li class="chip">{t}</li>' for t in c["tech"])
    feats = "".join(f"<li>{f}</li>" for f in c["features"])
    phones = phone_img(c["phone"], c["phone_alt"]) + (phone_img(c["app"], c["app_alt"]) if "app" in c else "")

    def build():
        main = page_hero(c["name"], c["name"], c["line"], crumbs=[("index.html", "Home"), ("projects.html", "Projects")],
                         after=f'\n        <div class="hero__actions hero__enter">{ext(c["live"], "Visit the live site", "btn btn--primary")}{ext(c["code"], "Source code", "btn btn--ghost")}</div>')
        main += f'    <div class="container case-shot">{desktop(c, lazy=False)}</div>\n'
        main += section(f'''<div class="split">
          <dl class="meta reveal"><div><dt>Type</dt><dd>{c["kind"]}</dd></div><div><dt>My role</dt><dd>{c["role"]}</dd></div><div><dt>Built with</dt><dd><ul class="chips">{tech}</ul></dd></div></dl>
          <div class="prose reveal">
            <h2>The problem</h2><p>{c["problem"]}</p>
            <h2>What I built</h2><p>{c["built"]}</p>
            <ul class="ticks">{feats}</ul>
            <h2>What it makes easier</h2><p>{c["easier"]}</p>
          </div>
        </div>''')
        main += section(head("On a phone", "Designed for the screen people have") + f'\n        <div class="phones reveal">{phones}</div>', sunken=True)
        main += section(f'<p class="next reveal"><span>Next case study</span>{go("project-" + nxt["slug"] + ".html", nxt["name"], "text-link")}</p>', cls="section--tight")
        return dict(title=f'{c["name"]} | Babatunde Ayoola Awoyemi', desc=c["line"], crumb=[("projects.html", "Projects")],
                    main=main + cta(),
                    ld={"@type": "CreativeWork", "name": c["name"], "description": c["line"], "url": c["live"],
                        "creator": {"@id": SITE + "#person"}})
    return build


# ---------------------------------------------------------------- resources
RESOURCES = [
    ("Free lessons", "Techbase STEM Academy", "472 lessons and projects in coding and robotics, free to use.", "https://techbasengr.com.ng/"),
    ("For teachers", "Educator AI Toolkit", "Set up one Claude Project to draft lesson notes, exams and marking guides for JSS1 to SS3, then review them.", SITE + "educator-ai-toolkit/"),
    ("Climate", "Global Warming Explorer", "A guided course, data explorer and classroom worksheets on global warming.", SITE + "globalwarming/"),
    ("Essays", "Deep Calls", "A library of long essays in Christian apologetics, with search and saved reading.", SITE + "deep-calls/"),
    ("Study", "RCCG Training Portal", "56 studies and class tests for the Believers', Baptismal and Workers-in-Training classes.", SITE + "rccg-training-portal/"),
    ("Guide", "Personal AI Career Engine", "A free guide to organising your own career material with AI.", SITE + "career-engine-guide/"),
    ("Guide", "AI Studio to Android", "Steps for turning an AI Studio build into an Android app.", SITE + "ai-studio-android-guide/"),
]


def resource_list(items):
    return '<ul class="resources">' + "".join(
        f'<li class="reveal"><p class="kicker">{k}</p><h3><a href="{h}" target="_blank" rel="noopener noreferrer">{t}<span class="sr-only"> (opens in new tab)</span></a></h3><p>{d}</p></li>'
        for k, t, d, h in items) + "</ul>"


def resources():
    return dict(title="Resources | Babatunde Ayoola Awoyemi",
                desc="Free lessons, teacher tools, climate education, essays and guides published by Babatunde Ayoola Awoyemi.",
                main=page_hero("Resources", "Ideas, resources and knowledge worth sharing.", "Free to use. Each opens on its own site.") +
                section('<h2 class="sr-only">All resources</h2>\n        ' + resource_list(RESOURCES)) + cta("Want something like this for your school or group?", "Tell me what your teachers, learners or members struggle with."))


# ---------------------------------------------------------------- credentials
def credentials():
    main = page_hero("Credentials", "Certificates and recognition.", "Teaching, data, web, design and leadership. Select a certificate to view it.")
    for i, g in enumerate(load("certificates.json")):
        main += section(head("Credentials", g["group"]) + f'\n        <ul class="creds">{"".join(cert_card(c) for c in g["items"])}</ul>',
                        sunken=i % 2 == 1, cls="section--tight")
    return dict(title="Credentials | Babatunde Ayoola Awoyemi",
                desc="Teaching, data, web, design and leadership certificates held by Babatunde Ayoola Awoyemi.", main=main + cta())


# ---------------------------------------------------------------- contact
def contact():
    body = section(f'''<div class="contact">
          <form class="card form reveal" action="https://formsubmit.co/{EMAIL}" method="POST">
            <h2>Send a message</h2>
            <input type="hidden" name="_subject" value="New message from your portfolio">
            <input type="hidden" name="_template" value="table">
            <input type="hidden" name="_next" value="{SITE}thanks.html">
            <p class="sr-only" aria-hidden="true"><label>Leave this empty <input type="text" name="_honey" tabindex="-1" autocomplete="off"></label></p>
            <label>Your name <input type="text" name="name" autocomplete="name" required maxlength="100"></label>
            <label>Your email <input type="email" name="email" autocomplete="email" required maxlength="160"></label>
            <label>What is it about?
              <select name="topic"><option>Research collaboration or study</option><option>School or education project</option><option>Website or platform</option><option>Training or speaking</option><option>Something else</option></select></label>
            <label>Message <textarea name="message" rows="6" required maxlength="3000"></textarea></label>
            <button class="btn btn--primary" type="submit">Send message</button>
            <p class="note">Your message is delivered by <a href="https://formsubmit.co/privacy.pdf" target="_blank" rel="noopener noreferrer">FormSubmit</a>, which may ask you to confirm you are not a robot.</p>
          </form>
          <div class="contact__card reveal">
            <h2>Or reach me directly</h2>
            <p class="contact-row">{icon("i-mail")}<a class="email" href="mailto:{EMAIL}">{EMAIL}</a></p>
            <p><button class="btn btn--ghost btn--small copy-btn" type="button" data-copy="{EMAIL}">{icon("i-copy")} Copy address</button></p>
            <p class="contact-row">{icon("i-map-pin")}Ibadan, Oyo State, Nigeria</p>
            {social()}
          </div>
        </div>''')
    return dict(title="Contact | Babatunde Ayoola Awoyemi",
                desc="Contact Babatunde Ayoola Awoyemi about research collaboration, education projects, websites and training.",
                main=page_hero("Contact", "Have a project, idea or opportunity in mind?", "I'm interested in meaningful collaborations, research opportunities, educational initiatives and technology projects that create practical value.") + body)


def thanks():
    return dict(title="Message sent | Babatunde Ayoola Awoyemi", desc="Your message has been sent.", noindex=True,
                main=page_hero("Contact", "Thank you. Your message is on its way.", "I will reply to the email address you gave.",
                               after=f'\n        <div class="hero__actions">{go("index.html", "Back to home")}</div>'))


# ---------------------------------------------------------------- resume
def resume():
    body = section(f'''<div class="split">
          {head("Summary", "In short")}
          <div class="prose reveal">
            <p>Atmospheric physicist, STEM educator and education technology consultant with more than ten years of experience in teaching, research, data analysis and programme leadership.</p>
            <ul class="ticks">
              <li><strong>Research:</strong> atmospheric and climate modelling, radiative transfer, solar irradiance, remote sensing, wind energy, scientific writing</li>
              <li><strong>Data and computing:</strong> Python, Fortran, MATLAB, Ferret, SPSS, MODIS data, visualisation</li>
              <li><strong>Web:</strong> HTML, CSS, JavaScript, TypeScript, React, Tailwind CSS, Firebase, Git, WordPress</li>
              <li><strong>Education:</strong> curriculum design, teacher training, digital pedagogy and assessment, Scratch, robotics, responsible AI</li>
            </ul>
            <p>More detail: <a class="underline" href="experience.html">experience</a>, <a class="underline" href="research.html">research</a>, <a class="underline" href="projects.html">projects</a> and <a class="underline" href="credentials.html">credentials</a>.</p>
          </div>
        </div>''')
    return dict(title="Resume | Babatunde Ayoola Awoyemi",
                desc="Download the resume of Babatunde Ayoola Awoyemi: atmospheric physicist, STEM educator and EdTech consultant.",
                main=page_hero("Resume", "Resume", "Four pages: summary, education, research, experience, projects and certifications.",
                               after=f'\n        <div class="hero__actions hero__enter"><a class="btn btn--primary" href="{RESUME_PDF}" download>{icon("i-download")} Download PDF</a><a class="btn btn--ghost" href="{RESUME_PDF}">Open in browser</a></div>') + body + cta())


# ---------------------------------------------------------------- utility pages
def not_found():
    return dict(title="Page not found | Babatunde Ayoola Awoyemi", desc="The page you asked for does not exist.",
                main=page_hero("404", "That page isn't here.", "It may have moved when the site was redesigned.",
                               after=f'\n        <div class="hero__actions">{go("/index.html", "Back to home")}<a class="btn btn--ghost" href="/projects.html">Projects</a></div>'))


def offline():
    return dict(title="You're offline | Babatunde Ayoola Awoyemi", desc="This page is not saved for offline use yet.",
                main=page_hero("Offline", "You're offline.", "This page hasn't been saved on your device yet. Pages you have saved still work.",
                               after='\n        <div class="hero__actions"><button class="btn btn--primary" type="button" data-reload>Try again</button><a class="btn btn--ghost" href="/index.html">Home</a></div>'))


PAGES = {
    "index.html": home, "about.html": about, "expertise.html": expertise, "experience.html": experience,
    "research.html": research, "projects.html": projects, "gallery.html": gallery,
    **{f'project-{c["slug"]}.html': case_page(i) for i, c in enumerate(CASES)},
    "resources.html": resources, "credentials.html": credentials, "contact.html": contact,
    "resume.html": resume, "thanks.html": thanks,
}
ROOT_PAGES = {"404.html": not_found, "offline.html": offline}
