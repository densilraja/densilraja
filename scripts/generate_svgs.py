#!/usr/bin/env python3
"""Generates the themed SVG graphics used by the profile README.

Edit the content below, then run:  python3 scripts/generate_svgs.py
Every file in assets/ (except banner.png) is rewritten.
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"

# ---------------------------------------------------------------- theme
BG = "#0B1020"
CARD = "#111A2E"
CARD2 = "#0F1729"
BORDER = "#22304D"
TEXT = "#E6EDF7"
MUTED = "#94A3B8"
DIM = "#64748B"
CYAN = "#22D3EE"
VIOLET = "#A78BFA"
GREEN = "#34D399"
ORANGE = "#F59E0B"
PINK = "#F472B6"

SANS = "'Segoe UI', Inter, 'Helvetica Neue', Arial, sans-serif"
MONO = "'JetBrains Mono', 'Cascadia Code', Consolas, Menlo, 'DejaVu Sans Mono', monospace"

STYLE = f"""
<style>
  .sans {{ font-family: {SANS}; }}
  .mono {{ font-family: {MONO}; }}
  .t {{ fill: {TEXT}; }} .m {{ fill: {MUTED}; }} .d {{ fill: {DIM}; }}
  .c {{ fill: {CYAN}; }} .v {{ fill: {VIOLET}; }} .g {{ fill: {GREEN}; }}
  .o {{ fill: {ORANGE}; }} .p {{ fill: {PINK}; }}
  .b {{ font-weight: 700; }} .sb {{ font-weight: 600; }}
  .fade {{ animation: fade 1s ease-out both; }}
  @keyframes fade {{ from {{ opacity: 0; transform: translateY(6px); }} to {{ opacity: 1; transform: none; }} }}
</style>"""

DEFS = f"""
<defs>
  <linearGradient id="grad" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{CYAN}"/><stop offset="1" stop-color="{VIOLET}"/>
  </linearGradient>
  <linearGradient id="gradv" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{CYAN}"/><stop offset="1" stop-color="{VIOLET}"/>
  </linearGradient>
  <radialGradient id="glow1" cx="0.12" cy="0.1" r="0.6">
    <stop offset="0" stop-color="{CYAN}" stop-opacity="0.18"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="glow2" cx="0.92" cy="0.95" r="0.6">
    <stop offset="0" stop-color="{VIOLET}" stop-opacity="0.18"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/>
  </radialGradient>
  <pattern id="grid" width="28" height="28" patternUnits="userSpaceOnUse">
    <path d="M28 0H0V28" fill="none" stroke="#1B2742" stroke-width="1"/>
  </pattern>
</defs>"""


def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(title)}"><title>{escape(title)}</title>{STYLE}{DEFS}{body}</svg>\n')


def panel(w, h, glow=True, grid=False):
    s = f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="18" fill="{BG}" stroke="{BORDER}"/>'
    if grid:
        s += f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="url(#grid)" opacity="0.55"/>'
    if glow:
        s += (f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="url(#glow1)"/>'
              f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="18" fill="url(#glow2)"/>')
    return s


def card(x, y, w, h, accent=None, rx=14):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{CARD}" stroke="{BORDER}"/>'
    if accent:
        s += f'<rect x="{x}" y="{y+16}" width="3" height="{h-32}" rx="1.5" fill="{accent}"/>'
    return s


def text(x, y, s, cls="t", size=16, anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}" text-anchor="{anchor}" {extra}>'
            f'{escape(s)}</text>')


CHAR = 0.6  # monospace advance per font-size unit


def chip_w(label, size=12.5, pad=12):
    return len(label) * size * CHAR + pad * 2


def chip(x, y, label, color=CYAN, size=12.5, dashed=False):
    w = chip_w(label, size)
    h = size + 15
    dash = ' stroke-dasharray="4 3"' if dashed else ""
    return (f'<rect x="{x}" y="{y}" width="{w:.1f}" height="{h}" rx="{h/2}" fill="{color}" fill-opacity="0.10" '
            f'stroke="{color}" stroke-opacity="0.45"{dash}/>'
            + text(x + w / 2, y + h / 2 + size * 0.36, label, "mono", size, "middle", f'fill="{color}"')), w


def chips(x, y, labels, color=CYAN, max_x=None, gap=8, size=12.5, dashed=False, line_h=34):
    out, cx, cy = "", x, y
    for lab in labels:
        w = chip_w(lab, size)
        if max_x and cx + w > max_x:
            cx, cy = x, cy + line_h
        s, w = chip(cx, cy, lab, color, size, dashed)
        out += s
        cx += w + gap
    return out, cy + size + 15


def write(name, content):
    (OUT / name).write_text(content, encoding="utf-8")
    print("wrote", name)


# ---------------------------------------------------------------- hero
def hero():
    W, H = 1000, 400
    b = panel(W, H, grid=True)
    # status pill
    status = "Currently building SkyOps · fleet platform"
    b += (f'<rect x="56" y="48" width="{len(status) * 7.5 + 46:.0f}" height="30" rx="15" fill="{GREEN}" fill-opacity="0.1" stroke="{GREEN}" stroke-opacity="0.4"/>'
          f'<circle cx="74" cy="63" r="4.5" fill="{GREEN}"><animate attributeName="opacity" values="1;0.25;1" dur="1.8s" repeatCount="indefinite"/></circle>'
          + text(86, 68, status, "mono", 12.5, extra=f'fill="{GREEN}"'))
    b += text(56, 122, "> hello world, I'm", "mono c", 18)
    b += text(52, 184, "Densil Raja", "sans b", 60, extra='fill="url(#grad)"')
    b += text(56, 222, "Java Backend Developer @ Anugraha Exceed", "sans sb t", 21)
    # rotating stack line
    lines = ["Spring Boot · REST APIs · Microservices",
             "Hibernate · JPA · MySQL · SQL",
             "Docker · Jenkins · AWS · Kubernetes",
             "Problem solving · DSA with Java"]
    n = len(lines)
    for i, ln in enumerate(lines):
        vals = ";".join("1" if j == i else "0" for j in range(n)) + (";1" if i == 0 else ";0")
        b += (f'<g opacity="{1 if i == 0 else 0}">'
              f'<animate attributeName="opacity" values="{vals}" keyTimes="{";".join(f"{k/n:.3f}" for k in range(n))};1" '
              f'calcMode="discrete" dur="{n*2.6}s" repeatCount="indefinite"/>'
              + text(56, 258, "$ " + ln, "mono m", 15) + '</g>')
    # stats
    stats = [("250+", "LeetCode solved"), ("8.1", "CGPA · 2026 grad"), ("6", "Internships"), ("3", "Featured builds")]
    sx = 56
    for val, lab in stats:
        b += text(sx, 322, val, "sans b", 26, extra='fill="url(#grad)"')
        b += text(sx, 346, lab, "sans m", 13)
        sx += 128
    # code window
    x, y, w, h = 600, 60, 344, 286
    b += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{CARD2}" stroke="{BORDER}"/>'
    b += f'<path d="M{x} {y+40}H{x+w}" stroke="{BORDER}"/>'
    for i, col in enumerate(["#FF5F57", "#FEBC2E", "#28C840"]):
        b += f'<circle cx="{x+22+i*18}" cy="{y+20}" r="5.5" fill="{col}"/>'
    b += text(x + w / 2 + 20, y + 25, "DensilRaja.java", "mono d", 12.5, "middle")
    code = [
        [("@RestController", ORANGE)],
        [("public class ", VIOLET), ("DensilRaja", CYAN), (" {", TEXT)],
        [("  String ", VIOLET), ("role", TEXT), (" = ", MUTED), ('"Backend Dev"', GREEN), (";", MUTED)],
        [("  String[] ", VIOLET), ("stack", TEXT), (" = {", MUTED)],
        [('    "Java"', GREEN), (", ", MUTED), ('"Spring Boot"', GREEN), (",", MUTED)],
        [('    "MySQL"', GREEN), (", ", MUTED), ('"Docker"', GREEN), (" };", MUTED)],
        [("  String ", VIOLET), ("next", TEXT), (" = ", MUTED), ('"DevOps & AWS"', GREEN), (";", MUTED)],
        [("  boolean ", VIOLET), ("coffee", TEXT), (" = ", MUTED), ("true", ORANGE), (";", MUTED)],
        [("}", TEXT)],
    ]
    ly = y + 70
    for i, parts in enumerate(code):
        b += text(x + 18, ly, str(i + 1), "mono d", 12.5, "end", 'opacity="0.6"')
        b += f'<text x="{x+30}" y="{ly}" class="mono" font-size="13.5" xml:space="preserve">'
        for s, col in parts:
            b += f'<tspan fill="{col}">{escape(s)}</tspan>'
        b += "</text>"
        ly += 24
    write("hero.svg", svg(W, H, b, "Densil Raja, Java Backend Developer at Anugraha Exceed"))


# ---------------------------------------------------------------- nav pills
def pill(name, label, icon, color=CYAN, w=None):
    w = w or int(len(label) * 8.2 + 58)
    h = 40
    b = (f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="20" fill="{CARD}" stroke="{BORDER}"/>'
         + text(22, 26, icon, "mono b", 14, "middle", f'fill="{color}"')
         + text(36, 25.5, label, "sans sb t", 14))
    write(name, svg(w, h, b, label))


# ---------------------------------------------------------------- section header
def section(name, num, title, sub):
    W, H = 1000, 96
    b = panel(W, H, glow=False, grid=True)
    b += text(32, 46, num, "mono c b", 16)
    b += text(70, 48, title, "sans b t", 28)
    b += text(32, 76, sub, "sans m", 14.5)
    tw = 70 + len(title) * 15.5 + 24
    b += f'<rect x="{tw:.0f}" y="38" width="{W - 32 - tw:.0f}" height="2" rx="1" fill="url(#grad)" opacity="0.5"/>'
    write(name, svg(W, H, b, title))


# ---------------------------------------------------------------- about
def about():
    W, H = 1000, 380
    b = panel(W, H)
    b += card(28, 28, 584, 324, CYAN)
    b += text(56, 68, "Who I am", "sans b t", 20)
    bio = [
        "Software engineer focused on reliable, scalable backend",
        "applications with Java, Spring Boot, REST APIs, Hibernate/JPA",
        "and MySQL. At Anugraha Exceed I work on business logic,",
        "REST APIs, database integration, debugging and testing.",
        "",
        "I like understanding how systems work internally, and I'm",
        "growing into DevOps and cloud to own the full delivery",
        "lifecycle: AWS, Linux, Docker, Jenkins and CI/CD.",
    ]
    y = 102
    for ln in bio:
        b += text(56, y, ln, "sans m", 15.5)
        y += 25 if ln else 12
    b += text(56, 298, "ROADMAP  →", "mono d b", 11, extra='letter-spacing="2"')
    road = ["Java", "Spring Boot", "SQL", "Microservices", "Docker", "AWS", "K8s"]
    cx = 56
    for i, r in enumerate(road):
        s, w = chip(cx, 310, r, CYAN if i < 5 else VIOLET, 11, dashed=i >= 5)
        b += s
        cx += w + 6
    # facts
    fx = 636
    b += card(fx, 28, 336, 324, VIOLET)
    b += text(fx + 28, 68, "Quick facts", "sans b t", 20)
    facts = [("ROLE", "Java Backend Developer"), ("COMPANY", "Anugraha Exceed · 2026 –"),
             ("EDUCATION", "Graduate 2026 · CGPA 8.1"), ("FOCUS", "Spring Boot · APIs · SQL"),
             ("LEARNING", "Microservices · AWS · K8s"), ("DSA", "250+ LeetCode in Java")]
    y = 104
    for k, v in facts:
        b += text(fx + 28, y, k, "mono d b", 11, extra='letter-spacing="1.5"')
        b += text(fx + 128, y, v, "sans t", 14.5)
        y += 40
    write("about.svg", svg(W, H, b, "About Densil Raja"))


# ---------------------------------------------------------------- experience
def experience():
    W, H = 1000, 520
    b = panel(W, H)
    # current role
    b += card(28, 28, 944, 176, GREEN)
    b += (f'<rect x="56" y="50" width="84" height="24" rx="12" fill="{GREEN}" fill-opacity="0.12" stroke="{GREEN}" stroke-opacity="0.5"/>'
          + text(98, 66, "CURRENT", "mono b", 11, "middle", f'fill="{GREEN}" letter-spacing="1.5"'))
    b += text(154, 68, "2026 – Present", "mono m", 13)
    b += text(56, 106, "Java Backend Developer", "sans b t", 24)
    b += text(56, 132, "Anugraha Exceed", "sans sb c", 16)
    pts = ["Builds and maintains Java backend applications: REST APIs, business logic, DB integration.",
           "Debugging, testing, application releases and real-world enterprise Java workflows."]
    y = 162
    for p in pts:
        b += f'<circle cx="62" cy="{y-5}" r="3" fill="{GREEN}"/>' + text(76, y, p, "sans m", 14.5)
        y += 24
    # internships grid
    b += text(28, 242, "INTERNSHIPS", "mono d b", 12, extra='letter-spacing="2"')
    interns = [
        ("DevOps Intern", "JSpiders", "2026", "CI/CD · Docker · Jenkins · AWS", CYAN),
        ("Java Full Stack Intern", "JSpiders", "2026", "Spring Boot · REST · Hibernate", CYAN),
        ("AI Intern", "Devadas Technologies", "2025", "Face-recognition attendance", VIOLET),
        ("Software Engineer Intern", "HCLTech", "2025", "Software engineering practices", VIOLET),
        ("RPA Intern", "Infosys", "2025", "Robotic process automation", PINK),
        ("AI Intern", "Edunet Foundation", "2025", "AI foundations", PINK),
    ]
    cw, ch = 302, 118
    for i, (role, org, yr, note, col) in enumerate(interns):
        x = 28 + (i % 3) * (cw + 19)
        y = 258 + (i // 3) * (ch + 16)
        b += card(x, y, cw, ch, col, 12)
        b += text(x + 24, y + 32, yr, "mono", 12, extra=f'fill="{col}"')
        b += text(x + 24, y + 58, role, "sans b t", 16)
        b += text(x + 24, y + 80, org, "sans sb m", 13.5)
        b += text(x + 24, y + 101, note, "sans d", 12.5)
    write("experience.svg", svg(W, H, b, "Experience"))


# ---------------------------------------------------------------- projects
def bullets(x, y, items, color, size=14, step=23, cls="sans m"):
    s = ""
    for it in items:
        s += text(x, y, "▹", "mono", size, extra=f'fill="{color}"') + text(x + 18, y, it, cls, size)
        y += step
    return s, y


def skyops():
    W, H = 1000, 430
    b = panel(W, H, grid=True)
    b += (f'<rect x="40" y="36" width="184" height="26" rx="13" fill="{ORANGE}" fill-opacity="0.12" stroke="{ORANGE}" stroke-opacity="0.5"/>'
          + text(132, 53, "FEATURED · IN PROGRESS", "mono b", 11, "middle", f'fill="{ORANGE}" letter-spacing="1"'))
    b += text(40, 104, "✈  SkyOps", "sans b", 34, extra='fill="url(#grad)"')
    b += text(40, 134, "Fleet health & maintenance monitoring platform for a fictional airline", "sans sb t", 17)
    b += text(40, 160, "Tracks aircraft and maintenance tasks, ingests flight hours, and works out what is due or overdue.", "sans m", 14.5)
    b += text(40, 198, "BUILT · fleet-service", "mono b c", 12, extra='letter-spacing="1.5"')
    s, _ = bullets(40, 224, ["Aircraft REST APIs: paging, filters, validation",
                             "Due status (OK / DUE_SOON / OVERDUE) from date + hours",
                             "Idempotent flight ingestion in one transaction",
                             "Flyway schema · Problem Details errors",
                             "Testcontainers integration tests · Swagger UI"], CYAN, 14)
    b += s
    b += text(560, 198, "NEXT", "mono b v", 12, extra='letter-spacing="1.5"')
    s, _ = bullets(560, 224, ["Python ingestion & alert services",
                              "Docker Compose + CI/CD pipeline",
                              "Kubernetes deploy · Prometheus & Grafana",
                              "AWS provisioning with Ansible"], VIOLET, 14)
    b += s
    s, _ = chips(40, 346, ["Java 21", "Spring Boot 3.5", "PostgreSQL", "Flyway", "Testcontainers",
                          "OpenAPI", "Docker", "Kubernetes", "AWS", "Prometheus", "Grafana"], CYAN, 960, 7, 11.5)
    b += s
    b += text(960, 104, "GitLab ↗", "mono b c", 13, "end")
    write("project-skyops.svg", svg(W, H, b, "SkyOps: fleet health and maintenance monitoring platform"))


def small_project(name, icon, title, tagline, items, tech, color, link_label, status=None):
    W, H = 490, 410
    b = panel(W, H)
    b += f'<rect x="28" y="30" width="44" height="44" rx="12" fill="{color}" fill-opacity="0.14" stroke="{color}" stroke-opacity="0.5"/>'
    b += text(50, 60, icon, "sans", 22, "middle")
    if status:
        sw = chip_w(status, 11)
        s, _ = chip(W - 28 - sw, 38, status, GREEN, 11)
        b += s
    b += text(28, 116, title, "sans b t", 25)
    b += text(28, 142, tagline, "sans sb", 14.5, extra=f'fill="{color}"')
    s, y = bullets(28, 182, items, color, 13.5, 25)
    b += s
    s, _ = chips(28, 314, tech, color, W - 28, 7, 11.5, line_h=32)
    b += s
    b += f'<path d="M28 {H-34}H{W-28}" stroke="{BORDER}"/>'
    b += text(W - 28, H - 13, link_label, "mono b", 12.5, "end", f'fill="{color}"')
    write(name, svg(W, H, b, title))


# ---------------------------------------------------------------- skills
def skills():
    groups = [
        ("Languages", ["Java", "JavaScript", "Python", "SQL"], ORANGE, False),
        ("Backend", ["Spring Boot", "Spring", "Spring Security", "Hibernate", "JPA", "JDBC", "Servlets",
                     "REST APIs", "JWT", "Swagger", "Microservices"], CYAN, False),
        ("Databases", ["MySQL", "PostgreSQL", "Oracle SQL", "MongoDB", "Redis"], GREEN, False),
        ("Cloud & DevOps", ["AWS", "Linux", "Docker", "Jenkins", "GitHub Actions", "Nginx", "Git", "GitHub"], VIOLET, False),
        ("Learning now", ["Kubernetes", "Terraform", "Ansible", "System Design", "Monitoring", "IAM"], PINK, True),
        ("Tools", ["IntelliJ IDEA", "VS Code", "Eclipse", "Maven", "Postman", "MySQL Workbench", "pgAdmin"], MUTED, False),
    ]
    W = 1000
    body, y = "", 46
    for label, items, col, dashed in groups:
        body += f'<circle cx="46" cy="{y+10}" r="5" fill="{col}"/>'
        body += text(62, y + 15, label, "sans b t", 15.5)
        s, end = chips(220, y, items, col, W - 36, 8, 12.5, dashed, 36)
        body += s
        y = end + 22
        body += f'<path d="M36 {y-11}H{W-36}" stroke="{BORDER}" opacity="0.6"/>'
    H = y + 6
    write("skills.svg", svg(W, H, panel(W, H) + body, "Tech stack"))


# ---------------------------------------------------------------- certifications
def certs():
    W, H = 1000, 210
    b = panel(W, H)
    items = [("Java Full Stack Development Internship", "JSpiders", CYAN),
             ("AI Internship", "Devadas Technologies", VIOLET),
             ("Python Developer Internship", "HCLTech", GREEN),
             ("Connecting to a MongoDB Database", "MongoDB", ORANGE),
             ("C Programming", "Bharathidasan University", PINK)]
    for i, (t, org, col) in enumerate(items):
        x = 36 + (i % 2) * 476
        y = 36 + (i // 2) * 56
        b += f'<rect x="{x}" y="{y}" width="38" height="38" rx="10" fill="{col}" fill-opacity="0.12" stroke="{col}" stroke-opacity="0.45"/>'
        b += text(x + 19, y + 25, "✓", "sans b", 17, "middle", f'fill="{col}"')
        b += text(x + 54, y + 17, t, "sans sb t", 15)
        b += text(x + 54, y + 35, org, "sans m", 13)
    write("certifications.svg", svg(W, H, b, "Certifications"))


# ---------------------------------------------------------------- contact + footer
def contact():
    W, H = 1000, 190
    b = panel(W, H, grid=True)
    b += text(W / 2, 74, "Let's build something reliable.", "sans b", 32, "middle", 'fill="url(#grad)"')
    b += text(W / 2, 108, "Open to conversations about Java backend, Spring Boot and DevOps work.", "sans m", 16, "middle")
    b += text(W / 2, 146, "densil.raja@gmail.com", "mono c", 15, "middle")
    write("contact.svg", svg(W, H, b, "Contact Densil Raja"))


def footer():
    W, H = 1000, 64
    b = panel(W, H, glow=False)
    b += f'<rect x="1" y="1" width="{W-2}" height="3" rx="1.5" fill="url(#grad)" opacity="0.7"/>'
    b += text(W / 2, 38, "Build reliable systems  •  Solve problems  •  Keep learning", "mono m", 14, "middle")
    write("footer.svg", svg(W, H, b, "Build reliable systems, solve problems, keep learning"))


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    hero()
    for f, label, icon, col in [("nav-about.svg", "About", "#", CYAN), ("nav-experience.svg", "Experience", "#", CYAN),
                                ("nav-projects.svg", "Projects", "#", CYAN), ("nav-skills.svg", "Skills", "#", CYAN),
                                ("nav-stats.svg", "Stats", "#", CYAN), ("nav-contact.svg", "Contact", "@", VIOLET)]:
        pill(f, label, icon, col)
    for f, n, t, s in [("sec-about.svg", "01", "About me", "Backend engineer who likes knowing how things work underneath."),
                       ("sec-experience.svg", "02", "Experience", "Where I've worked and what I've learned."),
                       ("sec-projects.svg", "03", "Featured projects", "Things I've built end to end."),
                       ("sec-skills.svg", "04", "Tech stack", "What I work with, and what I'm learning next."),
                       ("sec-certs.svg", "05", "Certifications", "Courses and programs completed."),
                       ("sec-stats.svg", "06", "GitHub & LeetCode", "Consistency over intensity."),
                       ("sec-contact.svg", "07", "Contact", "The quickest way to reach me.")]:
        section(f, n, t, s)
    about()
    experience()
    skyops()
    small_project("project-votex.svg", "🗳️", "VoteX", "Secure online voting system",
                  ["JWT auth with role-based access (admin / voter)",
                   "Admins run elections, candidates, users, results",
                   "One vote per user per position, enforced in DB",
                   "Voting closes automatically at end time",
                   "Planned AWS pipeline: Jenkins → ECR → ALB"],
                  ["Java 21", "Spring Boot 3", "Security", "JWT", "MySQL", "React 19", "Tailwind"],
                  VIOLET, "View repository ↗")
    small_project("project-zepto.svg", "🛒", "Zepto Clone", "Enterprise e-commerce platform",
                  ["Spring Boot backend + React frontend",
                   "JWT authentication and product module done",
                   "Docker Compose for the full stack",
                   "GitHub Actions CI, CodeQL and Dependabot",
                   "Backend and frontend test suites"],
                  ["Java", "Spring Boot", "MySQL", "React", "Docker", "GitHub Actions"],
                  CYAN, "View repository ↗", "ACTIVE")
    skills()
    certs()
    contact()
    footer()
