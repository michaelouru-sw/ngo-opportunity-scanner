"""
Configuration for the Opportunity Scanner: consultancies (individual or firm),
calls for experts / resource persons, grants and other funding, plus jobs.
It deliberately does NOT collect research-paper, chapter or conference calls.

Edit this file to change what it searches for, where it looks, and
whether/how it emails you. Nothing here needs to be a Python expert
to edit — just change the values inside the quotes/brackets.
"""

# ---------------------------------------------------------------------------
# KEYWORDS
# A listing is flagged as a match if its title/text contains ANY of these
# (case-insensitive). Keep this list focused — too broad and you'll get
# noise; too narrow and you'll miss things.
# ---------------------------------------------------------------------------
KEYWORDS = [
    "instructional design",
    "instructional designer",
    "e-learning",
    "elearning",
    "learning management system",
    "lms",
    "learning experience design",
    "learning experience designer",
    "learning designer",
    "learning technologist",
    "curriculum developer",
    "course developer",
    "moodle",
    "curriculum digitization",
    "digital learning",
    "capacity building consultant",
    "edtech consultant",
    "monitoring and evaluation",
    "training of trainers",
    "capacity development",
    "learning and development",
    "online course development",
]

# Words that, if present, should EXCLUDE an otherwise-matching listing.
EXCLUDE_KEYWORDS = [
    "unpaid",
    "volunteer",
    "intern",       # whole-word match: also catches "internship", not "international"
    "internship",
    "asistente",    # Spanish-language postings
    # research-paper / conference / publishing calls are not wanted
    "call for papers", "call for chapters", "call for book chapters", "call for abstracts",
    "special issue", "book chapter", "edited volume", "edited book", "manuscript submission",
    "paper submission", "article processing charge",
]

# ---------------------------------------------------------------------------
# CATEGORIZATION: Jobs / Consultancies / Grants
# Every matched listing is classified into one of these three so the email
# digest and CSV can group them. This is best-effort keyword matching, not
# guaranteed — ambiguous listings fall into "Uncertain" rather than being
# force-fit into the wrong bucket. Order matters in the code (grants and
# consultancy signals are checked before job signals, since a job posting
# rarely also says "call for proposals").
#
# "Consultancy" deliberately covers BOTH individual-consultant and
# firm/company bids (RFPs, ToRs, EOIs are almost always open to either
# unless a listing explicitly says "individuals only" or "firms only") —
# so Instracta-eligible and personal-capacity opportunities both land here.
# ---------------------------------------------------------------------------
GRANT_KEYWORDS = [
    "call for proposals", "request for applications", "grant opportunity",
    "funding opportunity", "sub-grant", "subgrant", "seed grant",
    "grant application", "notice of funding", "rfa ",
    # anything that gives money
    "small grants", "mini-grant", "mini grant", "research grant", "innovation fund",
    "challenge fund", "funding call", "call for applications", "call for concept notes",
    "fellowship", "scholarship", "bursary", "stipend", "prize", "pitch competition",
    "innovation challenge", "grand challenge", "startup competition", "accelerator programme",
    "accelerator program", "seed funding", "equity-free", "catalytic funding", "matching grant",
    "funding window", "funding programme", "funding program",
]

# Calls for experts, resource persons, rosters, facilitators, trainers,
# evaluators, mentors, judges (paid engagements, individuals or firms).
EXPERT_KEYWORDS = [
    "call for experts", "call for expert", "calling for experts", "expert roster",
    "roster of experts", "roster of consultants", "register of experts", "expert database",
    "talent pool of consultants", "consultant roster", "consultants roster", "vendor roster",
    "resource person", "resource persons", "resource speaker", "call for facilitators",
    "call for trainers", "call for evaluators", "call for mentors", "call for judges",
    "call for technical experts", "pre-qualification of consultants", "prequalification of consultants",
    "pre-qualification of firms", "prequalification of firms", "supplier registration",
    "individual consultants wanted", "seeking experts", "expert panel", "technical expert",
    "subject matter expert", "subject-matter expert", "registration of interest",
    "register your interest",
]

CONSULTANCY_KEYWORDS = [
    "consultant", "consultancy", "individual contractor", "terms of reference",
    "request for proposals", "rfp", "expression of interest", "eoi",
    "call for consultancy", "firm or individual", "short-term expert",
    "sti ", "long-term expert", "lte ",
]

JOB_KEYWORDS = [
    "vacancy", "vacancies",
    "job opening", "we are hiring", "is hiring", "hiring",
    "recruitment", "full-time position", "permanent position", "staff position",
    "career opportunity", "job opportunity", "job posting",
]

# Extra generic phrases that mark something as an actual opportunity
# (not a vendor/blog/product page) but aren't specific enough to assign a
# category on their own — combined with GRANT/CONSULTANCY/JOB_KEYWORDS
# below to decide whether to keep a web-search result at all.
OPPORTUNITY_SIGNAL_EXTRA_KEYWORDS = [
    "position available", "role available", "apply now", "how to apply",
    "application deadline", "submit your application", "open position",
    "now recruiting", "we're recruiting",
]

# ---------------------------------------------------------------------------
# GRANTS / FUNDING: topic AND a funding signal (beyond GRANT_KEYWORDS above).
# Topics are wide on purpose: Instracta (company) and Michael (individual
# research) can both apply, so education / technology / AI / research /
# youth / innovation funding is all in scope.
# ---------------------------------------------------------------------------
GRANT_TOPICS = [
    "education", "training", "skills", "youth", "innovation", "technology", "digital",
    "artificial intelligence", "research", "africa", "kenya", "capacity building",
    "social enterprise", "startup", "entrepreneur", "learning", "inclusion",
    "accessibility", "higher education", "workforce", "employability",
    "edtech", "education technology", "educational technology", "e-learning",
    "digital learning", "digital education", "ai in education",
    "artificial intelligence in education", "learning technology", "digital skills",
    "digital literacy", "open educational resources", "teacher training",
    "education innovation", "moocs", "distance learning", "ai readiness",
    "learning management", "moodle", "open and distance",
]
GRANT_EXTRA_SIGNALS = [
    "open call", "call for applications", "call for concept notes", "concept note",
    "funding call", "innovation challenge", "research grant", "grants for",
    "grant programme", "grant program", "fellowship", "research funding",
    "applications are invited", "applications are open", "now accepting applications",
    "apply for funding", "funding of up to", "grants of up to", "awards of up to",
]

# Web queries ({year} = current year). No paper/conference queries by design.
EXPERT_WEB_QUERIES = [
    "call for experts e-learning {year}",
    "call for experts digital learning Africa {year}",
    "roster of consultants education technology {year}",
    "expert roster call instructional design {year}",
    "call for resource persons e-learning Kenya",
    "resource persons needed capacity building training Kenya {year}",
    "call for facilitators trainers digital skills Africa {year}",
    "call for evaluators education programme {year}",
    "register of experts consultants education UN agency {year}",
    "prequalification of consultants e-learning {year}",
]
TENDER_WEB_QUERIES = [   # open tenders / EOIs / RFPs (deadline-bound), individuals or firms
    "request for proposals e-learning development {year}",
    "expression of interest instructional design consultancy {year}",
    "terms of reference e-learning consultant {year}",
    "tender LMS Moodle development NGO {year}",
    "call for proposals digital learning platform Africa {year}",
    "consultancy curriculum digitization e-learning Kenya {year}",
    "request for quotation online course development {year}",
    "individual consultant digital learning {year}",
    "firm or individual consultant education technology {year}",
    "request for proposals training capacity building Kenya {year}",
    "consultancy monitoring evaluation education Africa {year}",
    "request for proposals AI in education {year}",
    "expression of interest eLearning content development firm {year}",
    "consultancy learning platform development UN {year}",
]
WORLDBANK_TERMS = ["instructional design", "e-learning", "learning management system", "digital learning",
                   "online course", "education technology", "distance learning", "curriculum", "training platform",
                   "teacher training", "capacity building training", "learning platform"]
GRANT_WEB_QUERIES = [
    "grant call e-learning Africa {year}",
    "funding opportunity digital learning Kenya {year}",
    "call for proposals AI in education {year}",
    "research grant educational technology Africa {year}",
    "edtech grant nonprofit Africa {year}",
    "fellowship open and distance learning {year}",
    "grants for startups edtech Africa {year}",
    "social enterprise grant Kenya {year}",
    "innovation fund AI education Africa {year}",
    "research grant early career Africa education {year}",
    "small grants digital skills youth Kenya {year}",
    "innovation challenge education technology {year}",
    "pitch competition edtech startups Africa {year}",
    "open call grant AI for good Africa {year}",
    "fellowship learning design technology {year}",
]
MAX_ITEMS_IN_EMAIL = 40  # top-scored items go in the email; the rest stay on the dashboard

# ---------------------------------------------------------------------------
# NOISE FILTERING FOR OPEN-WEB SEARCH
# The open web search (below) will happily return vendor product pages,
# blog posts, and "best LMS for nonprofits" listicles that mention your
# topic keywords without being an actual opportunity. Two defenses:
#
# 1. REQUIRE_OPPORTUNITY_SIGNAL_FOR_WEB_SEARCH: a web-search result must
#    contain a job/consultancy/grant signal word (not just a topic keyword)
#    to be kept at all. This is what filters out "Moodle LMS Development,
#    Hosting & Consulting" (no signal word) while keeping "Consultant —
#    Instructional Design | UNITAR" (has "consultant").
#
# 2. DOMAIN_BLOCKLIST / URL_PATTERN_BLOCKLIST: known vendor/blog/aggregator
#    sites and generic category/search-listing pages (not specific
#    postings) are skipped outright regardless of wording. Add to these
#    lists whenever a repeat offender shows up in your digest.
# ---------------------------------------------------------------------------
REQUIRE_OPPORTUNITY_SIGNAL_FOR_WEB_SEARCH = True

DOMAIN_BLOCKLIST = [
    "moodle.org", "moodle.com", "docs.moodle.org",
    "raccoongang.com", "ispring.com", "softwareadvice.com", "ruzuku.com",
    "evolmind.com", "dynamind-elearning.com", "teachers.institute",
    "groundwork1.com", "elearningtrendz.com", "thelearningnuggets.com",
    "kiron.digital", "beyondkey.com", "learnstream.io", "openlms.net",
    "christytuckerlearning.com", "humentum.org",
]

# Any of these substrings appearing anywhere in a URL causes it to be
# skipped — used for generic category/tag/search-result pages rather than
# specific postings, and personal profile pages.
URL_PATTERN_BLOCKLIST = [
    "/skills/",       # unjobs.org tag/category pages, not specific postings
    "/themes/",       # same
    "linkedin.com/in/",   # personal profile, not a job posting
    "linkedin.com/jobs/moodle-jobs",  # generic aggregator listing page
    "wikicfp.com", "easychair.org", "call-for-papers", "conferenceindex.org",  # paper/conference calls: not wanted
    "indeed.com/q-", # generic Indeed search-results page, not one posting
    "jooble.org/jobs-",  # generic Jooble search-results page
]

# ---------------------------------------------------------------------------
# REMOTE SIGNAL
# ---------------------------------------------------------------------------
REMOTE_SIGNAL_KEYWORDS = [
    "remote", "home-based", "home based", "telecommute", "virtual",
    "worldwide", "any location", "work from anywhere", "global consultant",
]

REQUIRE_REMOTE_SIGNAL = False

# ---------------------------------------------------------------------------
# EXPIRATION FILTERING
# ReliefWeb's API gives a real closing date, so those are filtered
# precisely. For scraped/web-search sources, the scanner opens each match's
# own page and looks for a deadline phrase ("deadline", "closing date",
# "apply by", etc.) and drops it if that date has passed. If no date can be
# found at all, it's kept but flagged "deadline not found — verify manually".
# ---------------------------------------------------------------------------
CHECK_DEADLINES_ON_DETAIL_PAGES = True
# Never report these without a verified future deadline (sources marked "rolling": True are exempt).
# Jobs may lack a deadline but are dropped if the page says closed or the posting is old.
REQUIRE_DEADLINE_CATEGORIES = ["Consultancy", "Grant"]  # Expert Calls (rosters) are often rolling: no deadline is allowed
MAX_POST_AGE_DAYS = 75
MAX_DETAIL_PAGE_CHECKS_PER_RUN = 150  # only NEW items are checked, so this is rarely hit

# ---------------------------------------------------------------------------
# OPEN-WEB SEARCH (reaches institutional sites you haven't hardcoded)
# In addition to fixed sources below, the scanner runs keyword searches
# against DuckDuckGo's HTML search (no API key needed, no JS required) —
# this is what reaches UNESCO/UNICEF/World Bank/foundation pages etc. that
# aren't in the fixed SOURCES list. Each topic below is combined with a
# category modifier ("consultancy", "vacancy", "grant") to build queries,
# e.g. "instructional design consultancy NGO".
#
# MAX_WEB_SEARCH_QUERIES_PER_RUN caps how many searches run per execution —
# keep this modest; DuckDuckGo can temporarily block an IP that queries it
# too aggressively. At ~1 query/second this is a light load.
# ---------------------------------------------------------------------------
WEB_SEARCH_ENABLED = True
WEB_SEARCH_TOPICS = [
    "instructional design",
    "e-learning",
    "learning management system Moodle",
    "digital learning",
]
WEB_SEARCH_CATEGORY_MODIFIERS = ["consultancy NGO", "call for experts", "grant education", "fellowship funding", "vacancy NGO"]
MAX_WEB_SEARCH_QUERIES_PER_RUN = 24  # queries rotate daily so every combination gets covered
MAX_RESULTS_PER_WEB_SEARCH_QUERY = 8

# ---------------------------------------------------------------------------
# SOURCES
# Fixed sources checked every run, in addition to the open-web search above.
#
# Types supported:
#   "reliefweb_api" — ReliefWeb's public jobs API (global, real closing dates)
#   "generic_html"  — scans a listing/search page for keyword-matching links
#
# NOTE: HTML-scraped sources can break if a site redesigns its page, and
# some (DevelopmentAid, Idealist) gate full detail behind a membership
# login — scraping will surface titles/snippets from public pages only.
# ---------------------------------------------------------------------------
SOURCES = [
    {
        # ReliefWeb retired API v1 and disables any appname that has not been
        # approved (https://apidoc.reliefweb.int/). Request an appname, then
        # set it as the RELIEFWEB_APPNAME environment variable / Actions secret.
        # Until then this source is skipped (and reported in the health section).
        "name": "ReliefWeb Jobs (global)",
        "type": "reliefweb_api",
        "url": "https://api.reliefweb.int/v2/jobs",
        "appname_env": "RELIEFWEB_APPNAME",
    },
    {
        "name": "UNjobs — Instructional Design",
        "type": "generic_html",
        "url": "https://unjobs.org/skills/instructional-design",
        "css_selector": "a",
        "inherently_global": True,
    },
    {
        "name": "UNjobs — E-learning",
        "type": "generic_html",
        "url": "https://unjobs.org/skills/e-learning",
        "css_selector": "a",
        "inherently_global": True,
    },
    {
        "name": "UNjobs — Learning Management Systems",
        "type": "generic_html",
        "url": "https://unjobs.org/skills/learning-management-systems",
        "css_selector": "a",
        "inherently_global": True,
    },
    {
        "name": "Devex Jobs — Instructional Design",
        "type": "org_site", "render": True, "expect_matches": True,
        "url": "https://www.devex.com/jobs/search?filter%5Bkeywords%5D=instructional+design",
        "css_selector": "a",
        "inherently_global": True,
    },
    {
        "name": "Idealist — Instructional Design (remote)",
        "type": "org_site", "render": True, "expect_matches": True,
        "url": "https://www.idealist.org/en/jobs?q=instructional%20design&type=REMOTE",
        "css_selector": "a",
        "inherently_global": True,
        # JavaScript-rendered site — may return little via plain HTML fetch.
    },
    {
        "name": "DevelopmentAid — Jobs",
        "type": "org_site", "render": True, "expect_matches": True,
        "url": "https://www.developmentaid.org/jobs?keywords=instructional+design",
        "css_selector": "a",
        "inherently_global": True,
        # Full listings require a paid membership; public page surfaces
        # titles/previews only.
    },
    {
        "name": "DevelopmentAid — Tenders (consultancies)",
        "type": "org_site", "render": True, "expect_matches": True,
        "url": "https://www.developmentaid.org/tenders/search?keywords=instructional+design",
        "css_selector": "a",
        "inherently_global": True,
    },
    {
        "name": "DevelopmentAid — Grants",
        "type": "org_site", "render": True, "expect_matches": True,
        "url": "https://www.developmentaid.org/grants/search?keywords=education",
        "css_selector": "a",
        "inherently_global": True,
    },

    # -----------------------------------------------------------------------
    # ORGANISATION SITES — SEEDS. Reached from a sandbox without internet, so
    # these URLs are unverified: the first Actions run's source-health lines
    # show which ones need fixing. Failures are isolated and reported, never
    # fatal. Options per source: "render": True (JavaScript pages),
    # "search_url": "...{q}..." (site search), "wp_search": True (WordPress
    # sites), "region": "Kenya/Africa" (treat unlabelled results as local),
    # "terms": [...] (override ORG_SEARCH_TERMS).
    # ATS boards found on these pages are auto-discovered and scanned too.
    # -----------------------------------------------------------------------
    {"name": "World Bank Procurement (open consulting notices)", "type": "worldbank"},
    {"name": "ReliefWeb site search (jobs)", "type": "org_site", "search_url": "https://reliefweb.int/jobs?search={q}&page={p}",
     "pages": 2, "terms": ["instructional design", "e-learning", "learning management system", "digital learning"], "max_queries": 4,
     "css_selector": "a"},
    {"name": "ReliefWeb site search (training/other)", "type": "org_site", "search_url": "https://reliefweb.int/updates?search={q}&advanced-search=%28F10%29",
     "terms": ["call for proposals e-learning", "call for proposals digital learning", "request for proposals instructional design"], "max_queries": 3,
     "require_signal": True},
    {"name": "Impactpool", "type": "org_site", "url": "https://www.impactpool.org/search?q=instructional+design", "render": True},
    {"name": "UN Careers", "type": "org_site", "url": "https://careers.un.org/jobopening", "render": True},
    {"name": "AfDB Procurement", "type": "org_site", "url": "https://www.afdb.org/en/projects-and-operations/procurement", "require_signal": True},
    {"name": "Kenya Public Tenders (PPIP)", "type": "org_site", "url": "https://tenders.go.ke/tenders", "render": True, "region": "Kenya/Africa", "require_signal": True},
    {"name": "UNICEF Supply & Procurement Notices", "type": "org_site", "url": "https://www.unicef.org/supply/procurement-notices", "require_signal": True},
    {"name": "Save the Children Jobs", "type": "org_site", "url": "https://careers.savethechildren.net/", "render": True},
    {"name": "IRC Careers", "type": "org_site", "url": "https://rescue.csod.com/ux/ats/careersite/1/home?c=rescue", "render": True},
    {"name": "Mercy Corps Careers", "type": "org_site", "url": "https://www.mercycorps.org/careers", "render": True},
    {"name": "Amref Health Africa Careers", "type": "org_site", "url": "https://amref.org/careers/", "region": "Kenya/Africa"},
    {"name": "GIZ Jobs", "type": "org_site", "url": "https://jobs.giz.de/index.php?ac=search_result&search_criterion_keyword%5B%5D=e-learning", "render": True},
    {"name": "Devex Funding (grants)", "type": "org_site", "url": "https://www.devex.com/funding/r?query=education", "render": True,
     "category": "Grant", "topic_only": True},
    {"name": "UNDP Jobs", "type": "org_site", "url": "https://jobs.undp.org/cj_view_jobs.cfm"},
    {"name": "UNICEF Jobs", "type": "org_site", "url": "https://jobs.unicef.org/en-us/listing/", "render": True},
    {"name": "UNESCO Careers", "type": "org_site", "url": "https://careers.unesco.org/", "render": True},
    {"name": "ILO Jobs", "type": "org_site", "url": "https://jobs.ilo.org/", "render": True},
    {"name": "FAO Jobs", "type": "org_site", "url": "https://jobs.fao.org/", "render": True},
    {"name": "WHO Careers", "type": "org_site", "url": "https://careers.who.int/careersection/ex/jobsearch.ftl", "render": True},
    {"name": "UNITAR Vacancies", "type": "org_site", "url": "https://unitar.org/vacancy-announcements"},
    {"name": "UNGM Notices", "type": "org_site", "url": "https://www.ungm.org/Public/Notice", "render": True},
    {"name": "Medair Tenders", "type": "org_site", "url": "https://medair.org/tenders/"},
    {"name": "NGO Tenders — ID consultants", "type": "org_site", "url": "https://ngotenders.net/instructional-design-consultants/"},
    {"name": "fundsforNGOs (grants)", "type": "org_site", "search_url": "https://www.fundsforngos.org/?s={q}",
     "terms": ["edtech", "digital learning", "ai in education", "e-learning", "teacher training",
               "research grant", "innovation fund", "fellowship", "consultancy", "call for experts"],
     "max_queries": 10, "category": "Grant", "topic_only": True},
    # --- calls for experts / rosters / grants / other funding (no paper or conference calls) ---
    {"name": "ReliefWeb site search (calls for experts)", "type": "org_site",
     "search_url": "https://reliefweb.int/updates?search={q}&advanced-search=%28F10%29",
     "terms": ["call for experts", "roster of consultants", "resource persons", "expression of interest consultants"],
     "max_queries": 4, "require_signal": True, "category": "Expert Call"},
    {"name": "Opportunity Desk (grants, fellowships)", "type": "org_site", "url": "https://opportunitydesk.org",
     "wp_search": True, "category": "Grant", "topic_only": True},
    {"name": "Opportunities for Africans (grants)", "type": "org_site", "url": "https://www.opportunitiesforafricans.com",
     "wp_search": True, "category": "Grant", "topic_only": True},
    {"name": "Devex Funding (innovation)", "type": "org_site", "url": "https://www.devex.com/funding/r?query=innovation", "render": True,
     "category": "Grant", "topic_only": True},
    {"name": "BrighterMonday Kenya", "type": "org_site", "search_url": "https://www.brightermonday.co.ke/jobs?q={q}", "region": "Kenya/Africa"},
    {"name": "Corporate Staffing Kenya", "type": "org_site", "search_url": "https://www.corporatestaffing.co.ke/?s={q}", "region": "Kenya/Africa"},
    {"name": "KENET", "type": "org_site", "url": "https://www.kenet.or.ke", "wp_search": True, "region": "Kenya/Africa"},
    {"name": "APHRC", "type": "org_site", "url": "https://aphrc.org", "wp_search": True, "region": "Kenya/Africa"},

    # LinkedIn: reads the job-alert emails LinkedIn sends YOU (IMAP, read-only, same
    # Gmail app password as the digest). Create alerts at linkedin.com/jobs with
    # "email" notifications; saved searches that work well: "instructional designer",
    # "e-learning consultant", "Moodle LMS", "learning experience designer".
    {"name": "LinkedIn job alerts (email)", "type": "linkedin_alerts", "days": 4, "max_emails": 60},

    # ATS boards you know about can be added directly (types: greenhouse,
    # lever, smartrecruiters, workable, recruitee, workday), e.g.:
    # {"name": "Example Org", "type": "lever", "token": "example", "quiet": True},
    # {"name": "Example UN agency", "type": "workday", "host": "x.wd3.myworkdayjobs.com",
    #  "tenant": "x", "site": "Careers", "quiet": True},
]

# ---------------------------------------------------------------------------
# PERFORMANCE
# ---------------------------------------------------------------------------
MAX_WORKERS = 8            # parallel page fetches (sources and deadline checks)
REQUEST_RETRIES = 2        # automatic retries on 429/5xx/connection errors
SEEN_RETENTION_DAYS = 365  # forget dedup entries older than this

# ---------------------------------------------------------------------------
# RELEVANCE SCORING (higher = shown first; "TOP PICKS" in the digest)
# Tuned for a Nairobi-based consultant/lead: remote or Kenya/Africa first,
# consultancies and grants above jobs, onsite-elsewhere roles pushed down.
# ---------------------------------------------------------------------------
HOME_REGION_KEYWORDS = ["kenya", "nairobi", "east africa", "africa", "sub-saharan"]
CATEGORY_SCORE = {"Consultancy": 3, "Expert Call": 3, "Grant": 3, "Job": 1, "Uncertain": 0}
LOCATION_NEUTRAL_CATEGORIES = []
REMOTE_SCORE = 3
HOME_REGION_SCORE = 3
ONSITE_ELSEWHERE_PENALTY = -2
PREFERRED_TERMS = {          # term -> points (each counted once)
    "moodle": 2, "lms": 1, "learning management": 1,
    "instructional design": 1, "learning experience": 1,
    "digital learning": 1, "ai in education": 2, "e-learning": 1, "elearning": 1,
    "lead": 1, "senior": 1, "consultant": 1,
    # money / eligibility signals
    "individual": 1, "firm or individual": 1, "research grant": 2, "fellowship": 1,
    "roster": 1, "resource person": 1, "call for experts": 2,
    "open and distance": 2, "odel": 2, "adaptive learning": 2, "global south": 1,
    "sub-saharan": 1, "africa": 1,
}
TOP_PICK_MIN_SCORE = 6

# ---------------------------------------------------------------------------
# ORGANISATION-SITE SEARCH
# Terms used for ATS searches, site-search URLs and WordPress search.
# ---------------------------------------------------------------------------
ORG_SEARCH_TERMS = [
    "instructional design", "e-learning", "learning management system",
    "moodle", "digital learning", "call for experts", "research grant",
]
MAX_DYNAMIC_BOARDS = 60  # auto-discovered ATS boards kept under watch

# Site-targeted web queries: find postings on the platforms organisations
# publish on, even when no aggregator lists them. Each filter x term is a query.
WEB_SEARCH_SITE_FILTERS = [
    "site:myworkdayjobs.com", "site:boards.greenhouse.io", "site:jobs.lever.co",
    "site:apply.workable.com", "site:jobs.smartrecruiters.com", "site:recruitee.com",
    "site:ungm.org", "site:devex.com/jobs", "site:impactpool.org", "site:reliefweb.int/job",
    "site:linkedin.com/jobs/view",   # public LinkedIn job pages as indexed by the search engine
]
WEB_SEARCH_SITE_TERMS = ["instructional design", "e-learning consultant", "moodle LMS", "digital learning"]

# Optional Brave Search API (free tier ~2,000 queries/month): far more
# reliable from cloud IPs than scraping DuckDuckGo, and returns fresh results.
# Get a key at https://brave.com/search/api/ and add it as the BRAVE_API_KEY
# repo secret. Without it the scanner falls back to DuckDuckGo.
BRAVE_API_KEY_ENV = "BRAVE_API_KEY"
BRAVE_MAX_QUERIES_PER_RUN = 60

# ---------------------------------------------------------------------------
# OUTPUT
# ---------------------------------------------------------------------------
LOG_CSV_PATH = "opportunities_log.csv"
SEEN_STORE_PATH = "seen_opportunities.json"

# ---------------------------------------------------------------------------
# EMAIL (optional) — digest is grouped into Jobs / Consultancies / Grants
# ---------------------------------------------------------------------------
EMAIL_ENABLED = True

SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = 587
SMTP_USERNAME = "michaelouru2@gmail.com"
SMTP_PASSWORD_ENV_VAR = "OPPORTUNITY_SCANNER_SMTP_PASSWORD"
EMAIL_FROM = "michaelouru2@gmail.com"
EMAIL_TO = "michaelouru2@gmail.com"
EMAIL_SUBJECT = "New consultancies, expert calls and grants found"

# ---------------------------------------------------------------------------
# NETWORK
# ---------------------------------------------------------------------------
REQUEST_TIMEOUT_SECONDS = 25
USER_AGENT = "Mozilla/5.0 (compatible; OpportunityScanner/1.0; personal use)"
