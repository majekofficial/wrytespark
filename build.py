#!/usr/bin/env python3
"""Build the WryteSpark Academy Phase One test website.

Zero-dependency. Generates:
  - the multi-page static site (ready for GitHub Pages later)
  - preview.html, one self-contained file for testing on a phone
  - github-export/, a text-only copy (fonts + photos inlined as data URIs)
    for pushing to GitHub through a text-only snapshot
Run:  python3 build.py
"""
import base64
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SITE = "WryteSpark Academy"
TAGLINE = "Think. Write. Connect."

NAV = [
    ("index", "Home"),
    ("about", "About Us"),
    ("programs", "Our Programs"),
    ("spark-trybe", "Spark Trybe"),
    ("events", "Events"),
    ("blog", "Blog &amp; Resources"),
    ("contact", "Contact Us"),
]

VALUES = [
    ("Intentionality", "Growth begins with purpose."),
    ("Excellence", "Quality in thinking, learning and execution."),
    ("Authenticity", "Discover, develop and own your voice."),
    ("Continuous Growth", "Becoming is a lifelong journey."),
    ("Meaningful Impact", "Knowledge should create value."),
    ("Innovation", "Curiosity, creativity, real solutions."),
]

PILLARS = [
    {
        "id": "think", "name": "Think", "kicker": "Personal and Intellectual Growth",
        "image": "think", "alt": "Hands writing reflections in a notebook",
        "short": "Understand yourself, ask better questions, explore perspectives and develop independent ideas.",
        "detail": "Helping individuals understand themselves, develop independent perspectives and become intentional thinkers.",
        "outcomes": ["Sharper questions", "Reflective journaling", "Clear, independent ideas", "Confidence in your perspective"],
        "topics": ["Self-discovery", "Critical thinking", "Journaling", "Idea development"],
    },
    {
        "id": "write", "name": "Write", "kicker": "Writing and Communication",
        "image": "write", "alt": "A young woman writing in a notebook",
        "short": "Turn your thoughts into clear, intentional, meaningful and compelling communication.",
        "detail": "Helping individuals transform their thoughts into clear, structured, intentional and impactful communication.",
        "outcomes": ["Clarity and structure", "Stories that hold attention", "Professional communication", "A trained editing eye"],
        "topics": ["Content writing", "Storytelling", "Creative writing", "Editing"],
    },
    {
        "id": "connect", "name": "Connect", "kicker": "Community and Leadership",
        "image": "connect", "alt": "Young professionals collaborating around a laptop",
        "short": "Build relationships, share your voice, communicate your values and create meaningful impact.",
        "detail": "Helping individuals develop the confidence and skills needed to build relationships, communicate their ideas and lead with purpose.",
        "outcomes": ["Confident public speaking", "Relationships that support growth", "Intentional personal brand", "Ideas that move people"],
        "topics": ["Public speaking", "Networking", "Personal branding", "Leadership"],
    },
]

AUDIENCE = ["Students", "Young people", "Aspiring writers", "Emerging leaders", "Young professionals",
            "Entrepreneurs", "Content creators", "Lifelong learners"]

TRANSFORMATION = [
    "Understand yourself", "Develop your authentic voice",
    "Think critically and independently", "Communicate with confidence",
    "Create value and meaningful impact",
]

FAQS = [
    ("Who can join WryteSpark Academy?",
     "Students, aspiring writers, professionals, emerging leaders &mdash; anyone growing in writing "
     "and communication."),
    ("Do I need prior writing experience?",
     "Not necessarily. Beginner-friendly programs say so; others state their requirements clearly."),
    ("Are all WryteSpark Academy programs paid?",
     "Both free and paid opportunities are offered. Each program page shows the details."),
    ("How do I join Spark Trybe?",
     "Through the official community link on the Spark Trybe page."),
    ("How will I receive details about my registered program?",
     "Registered participants receive details through our approved communication channels."),
    ("Can I partner or collaborate with WryteSpark Academy?",
     "Yes &mdash; partnerships aligned with our vision and mission are welcome. Reach us via Contact."),
    ("Will participants receive certificates?",
     "Where applicable, this is stated on the individual program page."),
]

ARTICLES = [
    {
        "slug": "article-before-you-write-think",
        "title": "Before You Write, Think: A Simple Way to Find Your Point",
        "category": "Critical Thinking",
        "series": "Writing Friday",
        "excerpt": "Weak writing is usually a thinking problem. Find your point first.",
        "image": "think", "alt": "Hands writing reflections in a notebook",
        "read": "4 min read",
        "body": """
<p>Many people sit down to write and immediately start fighting the blank page. They write a sentence, delete it, write another, and conclude that they are &ldquo;not good at writing.&rdquo; Often, the real problem is earlier: they have not yet decided what they actually think.</p>
<p>Writing is thinking made visible. If the thinking is still foggy, the sentences will be foggy too. That is not a failure of talent. It is a signal to pause and think first.</p>
<h2>Start with one honest sentence</h2>
<p>Before drafting, answer this question in one sentence: <strong>What do I want the reader to understand, feel or do after reading this?</strong> Not three things. One. If you cannot say it in one sentence, you do not have a point yet &mdash; you have a topic. Topics are wide; points are sharp. &ldquo;Consistency&rdquo; is a topic. &ldquo;Consistency beats intensity because small daily effort compounds&rdquo; is a point.</p>
<h2>Ask the three thinking questions</h2>
<ul>
<li><strong>What do I believe about this?</strong> State your position plainly, even if it feels too simple.</li>
<li><strong>Why do I believe it?</strong> List your reasons. Two or three strong reasons beat seven weak ones.</li>
<li><strong>What would a thoughtful person say back?</strong> If you can answer the strongest objection, your writing becomes trustworthy.</li>
</ul>
<p>Write the answers roughly, in fragments if you like. This is not the article; it is the skeleton the article will hang on.</p>
<h2>Then write the ugly first version</h2>
<p>With a point and reasons in hand, draft quickly without editing. Your job in the first draft is to get the thinking down, not to sound impressive. Impressive comes later, in revision, when you can see what you actually said.</p>
<h2>Try it this week</h2>
<p>Pick one idea you have been meaning to write about. Spend ten minutes on the one sentence and the three questions before you write a single paragraph. Notice how much easier the drafting becomes when the thinking is done first.</p>
<p>Before the writing comes the thinking. Beyond the writing comes the impact.</p>
""",
    },
    {
        "slug": "article-first-draft-is-allowed-to-be-rough",
        "title": "The First Draft Is Allowed to Be Rough",
        "category": "Writing and Communication",
        "series": "Writing Friday",
        "excerpt": "Separate drafting from editing, and finishing gets easier.",
        "image": "write", "alt": "A young woman writing in a notebook",
        "read": "4 min read",
        "body": """
<p>Here is a quiet truth about writing: the first draft of almost everything good was rough. The polished article you admired, the speech that moved you, the book you could not put down &mdash; each began as something its writer would not have shown you.</p>
<p>The problem is not that your first drafts are rough. The problem is expecting them not to be, and then judging yourself mid-sentence until you stop writing altogether.</p>
<h2>Two different jobs</h2>
<p>Drafting and editing are two different jobs, and they need two different mindsets. The drafter is generous and fast: get it down, keep moving, leave gaps. The editor is strict and slow: cut, sharpen, rearrange. When you try to do both at the same time, you get neither &mdash; you get stuck.</p>
<p>So give each job its own time. While drafting, you are not allowed to delete whole paragraphs or hunt for the perfect word. If a sentence is clumsy, mark it and move on. The editor will have a turn.</p>
<h2>How to draft without freezing</h2>
<ul>
<li><strong>Set a small target.</strong> Three hundred words, or fifteen minutes. Small targets get finished.</li>
<li><strong>Write the easy part first.</strong> You do not have to start at the beginning. Start where the energy is.</li>
<li><strong>Leave placeholders.</strong> Write &ldquo;[example here]&rdquo; and keep going. Momentum matters more than completeness.</li>
<li><strong>End mid-thought if you must.</strong> Stopping while you still know what comes next makes tomorrow&rsquo;s start easier.</li>
</ul>
<h2>Editing is where quality is made</h2>
<p>When you return with fresh eyes, read the draft aloud. Your ear will catch what your eye missed: sentences that run too long, words repeated, points that arrive before they are earned. Cut anything that does not serve your one main point. Shorten sentences that make the reader work. Replace vague words with specific ones.</p>
<p>This is not a sign that the draft failed. This is the process working exactly as it should.</p>
<h2>Try it this week</h2>
<p>Choose one piece you have been avoiding because it has to be &ldquo;good.&rdquo; Give yourself twenty minutes to write the rough version, with editing strictly forbidden. Then schedule a separate twenty minutes to edit. You may be surprised how much of the fear was just two jobs fighting in the same chair.</p>
""",
    },
    {
        "slug": "article-say-it-clearly",
        "title": "Say It Clearly: Turning Big Ideas into Sentences People Understand",
        "category": "Leadership and Influence",
        "series": "Writing Friday",
        "excerpt": "Five habits that make your ideas land the first time.",
        "image": "desk", "alt": "A notebook, pen and coffee on a writer&rsquo;s desk",
        "read": "5 min read",
        "body": """
<p>You can have a brilliant idea and still lose your audience in the first paragraph. Not because the idea was weak, but because the sentences made the reader work too hard to find it. Clarity is not the enemy of depth. Clarity is how depth reaches people.</p>
<h2>1. Lead with the point</h2>
<p>Busy readers decide quickly whether to keep reading. Put your main point early &mdash; in the first sentence or two &mdash; then explain and support it. Saving your best idea for the end is a gamble most readers will not wait for.</p>
<h2>2. One idea per sentence</h2>
<p>When a sentence carries three ideas, the reader has to unpack it like an overstuffed bag. Split it. Short sentences are not childish; they are confident. Vary the length so the writing breathes, but let each sentence do one job well.</p>
<h2>3. Choose concrete words</h2>
<p>Abstract words hide weak thinking. &ldquo;We leverage synergies to optimise outcomes&rdquo; says almost nothing. &ldquo;We work together so students finish the course&rdquo; says something real. Whenever you write a vague word &mdash; <em>things, stuff, various, impactful</em> &mdash; ask: what exactly do I mean? Then write that.</p>
<h2>4. Use examples</h2>
<p>An example is a bridge between your idea and the reader&rsquo;s life. After making a claim, show it: a short story, a before-and-after, a familiar situation. People remember examples long after they forget definitions.</p>
<h2>5. Read it as a stranger</h2>
<p>Before you share anything important, read it once pretending you know nothing about the topic. Where would a stranger get confused? Which word would they stumble on? What question would they ask that you have not answered? Fix those places, and your writing becomes welcoming without becoming shallow.</p>
<h2>Try it this week</h2>
<p>Take a message, post or paragraph you wrote recently. Rewrite it using the five habits: point first, one idea per sentence, concrete words, one example, stranger test. Compare the two versions. The clearer one is not less intelligent &mdash; it is more generous.</p>
<p>Your voice is worth developing. Make it easy for people to hear.</p>
""",
    },
]

# Montserrat (SIL OFL 1.1, see fonts/OFL.txt) — variable font, weights 400-800.
# Multi-page site loads fonts/*.woff2; preview.html embeds them base64 so it
# stays one self-contained offline file.
FONT_SUBSETS = [
    ("montserrat-latin.woff2",
     "U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,"
     "U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD"),
    ("montserrat-latin-ext.woff2",
     "U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,"
     "U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C4,"
     "U+2113,U+2C60-2C7F,U+A720-A7FF"),
]


IMAGES = {  # stock placeholders until authentic Academy photos are supplied (see README credits)
    "hero": "Young students writing and learning together in a classroom",
    "about": "A young woman writing in a notebook",
    "think": "Hands writing reflections in a notebook",
    "write": "A young woman writing in a notebook",
    "connect": "Young professionals collaborating around a laptop",
    "community": "A community group gathered for a workshop discussion",
    "events": "A speaker addressing an audience at a workshop",
    "desk": "A notebook, pen and coffee on a writer\u2019s desk",
    "reading": "A young woman reading and writing with focus",
}


def img(name, cls="split-img", eager=False):
    loading = "eager" if eager else "lazy"
    return (f'<img class="{cls}" src="images/{name}.jpg" data-img="{name}" alt="{IMAGES[name]}" '
            f'loading="{loading}" decoding="async">')


def font_faces(embed=False):
    rules = []
    for fname, urange in FONT_SUBSETS:
        if embed:
            data = base64.b64encode((ROOT / "fonts" / fname).read_bytes()).decode()
            src = f"url(data:font/woff2;base64,{data}) format('woff2')"
        else:
            src = f"url('fonts/{fname}') format('woff2')"
        rules.append(
            "@font-face{font-family:'Montserrat';font-style:normal;"
            "font-weight:400 800;font-display:swap;"
            f"src:{src};unicode-range:{urange}}}")
    return "\n".join(rules)


def css_text(embed_fonts=False):
    return font_faces(embed=embed_fonts) + "\n" + CSS


CSS = """
:root{
  --blue-950:#061a38; --blue-900:#0a2a5c; --blue-800:#0d3f82; --blue-700:#0b4fa8; --blue-100:#e3ecfa; --blue-50:#f2f6fd;
  --orange:#f26d1d; --orange-dark:#c24e08; --orange-soft:#fdf0e4; --orange-light:#ffb27a;
  --ink:#1a1c20; --muted:#565f6e; --cream:#fbf7ef; --paper:#ffffff; --line:#e7e1d3; --line-strong:#d8d0bd;
  --ok:#0e7a45; --ok-bg:#e7f6ee; --err:#b3261e; --err-bg:#fdecea; --warn-bg:#fff6e0; --warn:#8a6100;
  --radius:16px; --max:1100px;
  --shadow-sm:none;
  --shadow-md:none;
  --font-body:"Montserrat",-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;
  --font-display:"Montserrat",-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;font-family:var(--font-body);color:var(--ink);background:var(--cream);
  line-height:1.5;font-size:15px;font-weight:400;-webkit-font-smoothing:antialiased;text-rendering:optimizeLegibility}
@media(min-width:700px){body{font-size:15.5px}}
img,svg{max-width:100%}
a{color:var(--blue-800);text-underline-offset:3px}
a:hover{color:var(--orange-dark)}
::selection{background:var(--orange-soft);color:var(--blue-950)}
:focus-visible{outline:2px solid var(--orange);outline-offset:2px;border-radius:4px}
.skip-link{position:absolute;left:-9999px;top:0;background:var(--blue-950);color:#fff;
  padding:.55rem .95rem;z-index:200;border-radius:0 0 8px 0;font-size:.88rem}
.skip-link:focus{left:0;color:#fff}
.wrap{max-width:var(--max);margin:0 auto;padding:0 20px}
@media(min-width:860px){.wrap{padding:0 24px}}
.narrow{max-width:760px}
h1,h2,h3{font-family:var(--font-display);font-weight:600;line-height:1.15;color:var(--blue-950);margin:0 0 .45em}
h1{font-size:clamp(1.95rem,5vw,3.5rem);font-weight:600;letter-spacing:-.01em;line-height:1.12}
h2{font-size:clamp(1.5rem,3.4vw,2.5rem);letter-spacing:-.01em;line-height:1.15}
h3{font-size:1.05rem;font-weight:600;letter-spacing:-.005em;line-height:1.25}
p{margin:0 0 .85em}
.lead{font-size:1rem;font-weight:400;line-height:1.5;color:var(--muted)}
.eyebrow{display:flex;align-items:center;gap:10px;text-transform:uppercase;letter-spacing:.22em;
  font-size:.72rem;font-weight:600;line-height:1.3;color:var(--orange-dark);margin:0 0 .8rem}
.eyebrow::before{content:"";width:26px;height:1px;background:var(--orange);flex:0 0 auto}
.center .eyebrow{justify-content:center}
.center .eyebrow::after{content:"";width:26px;height:1px;background:var(--orange);flex:0 0 auto}
.section{padding:56px 0}
@media(min-width:860px){.section{padding:104px 0}.lead{font-size:1.12rem}}
.section.alt{background:var(--paper)}
.section.tint{background:var(--blue-50)}
.section-head{max-width:680px;margin-bottom:34px}
.section[id]{border-top:1px solid var(--line)}
.center{text-align:center;margin-left:auto;margin-right:auto}

/* Header — slim, quiet, hairline */
.site-header{position:sticky;top:0;z-index:100;background:rgba(251,247,239,.92);backdrop-filter:blur(10px);
  border-bottom:1px solid var(--line)}
.header-inner{display:flex;align-items:center;gap:14px;padding:12px 20px;max-width:var(--max);margin:0 auto}
@media(min-width:860px){.header-inner{padding:14px 24px}}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--blue-950);margin-right:auto;min-width:0}
.brand-mark{width:32px;height:32px;flex:0 0 auto;border-radius:10px}
.brand-name{font-family:var(--font-display);font-weight:600;font-size:.95rem;letter-spacing:-.01em;line-height:1.12;display:block;white-space:nowrap}
.brand-tag{font-size:.6rem;letter-spacing:.16em;white-space:nowrap;text-transform:uppercase;color:var(--orange-dark);font-weight:600}
.main-nav{display:none}
.main-nav.open{display:block;position:absolute;top:100%;left:0;right:0;background:var(--paper);
  border-bottom:1px solid var(--line);padding:6px 20px 14px}
.main-nav ul{list-style:none;margin:0;padding:0}
.main-nav a{display:block;padding:10px 2px;text-decoration:none;color:var(--ink);font-weight:600;line-height:1.3;
  font-size:.92rem;border-bottom:1px solid var(--line);transition:color .18s ease}
.main-nav li:last-child a{border-bottom:0}
.main-nav a:hover{color:var(--orange-dark)}
.main-nav a[aria-current="page"]{color:var(--orange-dark)}
.menu-btn{background:transparent;color:var(--blue-950);border:1px solid var(--line-strong);border-radius:999px;
  padding:7px 14px;min-height:38px;font-weight:600;line-height:1.25;cursor:pointer;font-size:.82rem;font-family:inherit;transition:border-color .18s ease,background .18s ease}
.menu-btn:hover{border-color:var(--blue-900);background:var(--paper)}
.btn.header-cta{display:inline-flex}
@media(min-width:1020px){
  .menu-btn{display:none}
  .main-nav{display:block}
  .main-nav ul{display:flex;gap:24px}
  .main-nav a{border:0;padding:7px 2px;font-size:.92rem;font-weight:600;color:#333a47}
  .main-nav a:hover{color:var(--orange-dark)}
  .main-nav a[aria-current="page"]{color:var(--orange-dark);box-shadow:inset 0 -2px 0 var(--orange);border-radius:0}
  .btn.header-cta{display:inline-flex}
}

/* Buttons — pill geometry, flat (writer.com-inspired restraint, WryteSpark palette) */
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:38px;background:var(--orange);color:#fff;text-decoration:none;font-weight:600;
  font-family:inherit;padding:8px 18px;border-radius:999px;border:1px solid var(--orange);cursor:pointer;
  font-size:.85rem;line-height:1.3;text-align:center;white-space:nowrap;max-width:100%;box-shadow:none;
  transition:background .18s ease,border-color .18s ease,transform .18s ease}
@media(min-width:860px){.btn{min-height:36px;padding:7px 16px;font-size:.82rem}}
.btn:hover{background:var(--orange-dark);border-color:var(--orange-dark);color:#fff;transform:translateY(-1px)}
.btn.secondary{background:transparent;color:var(--blue-900);border-color:var(--line-strong);box-shadow:none}
.btn.secondary:hover{background:var(--paper);border-color:var(--blue-900);color:var(--blue-950);box-shadow:none}
.btn.light{background:#fff;color:var(--blue-950);border-color:#fff;box-shadow:none}
.btn.light:hover{background:var(--orange-soft);border-color:var(--orange-soft);color:var(--blue-950)}
.hero .btn.secondary,.cta-band .btn.secondary,.quote-band .btn.secondary{
  background:transparent;color:#fff;border-color:rgba(255,255,255,.45);box-shadow:none}
.hero .btn.secondary:hover,.cta-band .btn.secondary:hover,.quote-band .btn.secondary:hover{
  background:rgba(255,255,255,.09);border-color:rgba(255,255,255,.8);color:#fff}
.btn.small{min-height:30px;padding:5px 12px;font-size:.76rem;border-radius:999px}
.btn.danger{background:var(--err);border-color:var(--err);box-shadow:none}
.btn.danger:hover{background:#8f1d17;border-color:#8f1d17}
.btn.ghost{background:transparent;color:var(--blue-800);border-color:var(--line);box-shadow:none}
.btn.ghost:hover{background:var(--blue-50);border-color:var(--line-strong);color:var(--blue-950)}
.btn-row{display:flex;flex-wrap:wrap;gap:10px;margin-top:24px}
.btn-row.center{justify-content:center}

/* Hero — editorial, restrained */
.hero{color:#eef3fd;position:relative;overflow:hidden;background:var(--blue-950)}
.hero-bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.hero::after{content:"";position:absolute;inset:0;
  background:linear-gradient(100deg,rgba(6,26,56,.94) 0%,rgba(6,26,56,.82) 52%,rgba(10,42,92,.45) 100%)}
.hero .wrap{padding-top:72px;padding-bottom:76px;position:relative;z-index:2}
@media(min-width:860px){.hero .wrap{padding-top:112px;padding-bottom:116px}}
.glass-chips{display:flex;flex-wrap:wrap;gap:9px;list-style:none;margin:34px 0 0;padding:0}
.glass-chips li{background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.28);
  backdrop-filter:blur(8px);border-radius:999px;padding:7px 15px;font-size:.82rem;font-weight:600;line-height:1.3;color:#eef3fd}
.hero h1{color:#fff;max-width:700px}
.hero h1 .accent{color:var(--orange-light)}
.hero .lead{color:#c3d2ec;max-width:620px}
.hero .eyebrow{color:var(--orange-light)}
.hero-meta{display:flex;flex-wrap:wrap;gap:9px 26px;margin-top:40px;padding-top:20px;
  border-top:1px solid rgba(255,255,255,.18)}
.meta-item{display:inline-flex;align-items:center;gap:9px;font-size:.72rem;font-weight:600;
  letter-spacing:.13em;line-height:1.3;text-transform:uppercase;color:#c3d2ec}
.meta-item::before{content:"";width:5px;height:5px;border-radius:6px;background:var(--orange);flex:0 0 auto}
@keyframes rise{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
.hero .wrap>*{animation:rise .65s ease both}
.hero .wrap>*:nth-child(2){animation-delay:.07s}
.hero .wrap>*:nth-child(3){animation-delay:.14s}
.hero .wrap>*:nth-child(4){animation-delay:.21s}
.hero .wrap>*:nth-child(5){animation-delay:.28s}
.page-hero{color:#eef3fd;background:var(--blue-950)}
.page-hero .wrap{padding-top:56px;padding-bottom:60px}
@media(min-width:860px){.page-hero .wrap{padding-top:80px;padding-bottom:84px}}
.page-hero h1{color:#fff;font-size:clamp(1.85rem,4vw,2.75rem);max-width:720px}
.page-hero .lead{color:#c3d2ec;max-width:640px}
.page-hero .eyebrow{color:var(--orange-light)}

/* Cards & grids — flat, hairline edge, no drop shadows */
.grid{display:grid;gap:16px;counter-reset:value}
@media(min-width:700px){.grid.cols-2{grid-template-columns:1fr 1fr}.grid.cols-3{grid-template-columns:repeat(3,1fr)}}
.card{background:var(--paper);border:1px solid var(--line);border-radius:var(--radius);padding:24px;
  box-shadow:none;transition:transform .2s ease,border-color .2s ease}
@media(hover:hover){.card:hover{transform:translateY(-2px);border-color:#c9bfa5}}
.card h3{margin-bottom:.38em}
.card p{color:var(--muted);font-size:.95rem;line-height:1.5}
.card p:last-child{margin-bottom:0}
.card-link{font-weight:600;font-size:.9rem;text-decoration:none;color:var(--blue-900);
  border-bottom:1px solid var(--orange);padding-bottom:1px;transition:color .18s ease}
.card-link:hover{color:var(--orange-dark)}
button.card-link{background:none;border:0;border-bottom:1px solid var(--orange);padding:0 0 1px;
  cursor:pointer;font-family:inherit}
.pillar-num{display:flex;align-items:center;gap:12px;font-family:var(--font-display);font-size:1.35rem;
  font-weight:600;color:var(--orange);line-height:1;margin-bottom:14px}
.pillar-num::after{content:"";flex:1;height:1px;background:var(--line)}
.value-card{counter-increment:value}
.value-card::before{content:counter(value,decimal-leading-zero);display:block;font-family:var(--font-display);
  font-size:.9rem;font-weight:600;color:var(--orange);margin-bottom:10px}
.badge{display:inline-block;background:var(--orange-soft);color:var(--orange-dark);font-weight:600;font-size:.68rem;
  letter-spacing:.09em;line-height:1.3;text-transform:uppercase;padding:4px 11px;border-radius:999px;margin-bottom:11px}
.badge.blue{background:var(--blue-100);color:var(--blue-900)}
.badge.green{background:var(--ok-bg);color:var(--ok)}
.chips{display:flex;flex-wrap:wrap;gap:8px;list-style:none;margin:0;padding:0}
.chips li{background:var(--paper);border:1px solid var(--line);border-radius:999px;padding:7px 15px;
  font-weight:600;font-size:.86rem;line-height:1.3;color:#333a47}
.check-list{list-style:none;margin:0;padding:0}
.check-list li{padding:5px 0 5px 29px;position:relative;font-size:.95rem;line-height:1.45;color:#333a47}
.check-list li::before{content:"✓";position:absolute;left:0;top:6px;width:18px;height:18px;border-radius:50%;
  background:var(--orange-soft);color:var(--orange-dark);font-weight:600;font-size:.68rem;text-align:center;line-height:18px}
.split{display:grid;gap:36px;align-items:start}
@media(min-width:860px){.split{grid-template-columns:1.05fr .95fr;gap:56px}}
.quote-band{background:var(--blue-950);color:#eef3fd;
  border-radius:24px;padding:44px 36px}
.quote-band h2{color:#fff;font-size:clamp(1.35rem,2.6vw,1.9rem);line-height:1.2}
.quote-band p{color:#c3d2ec;font-size:.96rem;line-height:1.5}
.quote-band .eyebrow{color:var(--orange-light)}
.cta-band{background:var(--blue-950);
  color:#fff;border-radius:24px;padding:56px 32px;text-align:center}
@media(min-width:860px){.cta-band{padding:72px 48px}}
.cta-band .eyebrow{color:var(--orange-light);justify-content:center}
.cta-band .eyebrow::after{content:"";width:26px;height:1px;background:var(--orange);flex:0 0 auto}
.cta-band h2{color:#fff;max-width:640px;margin-left:auto;margin-right:auto}
.cta-band p{color:#c3d2ec;max-width:560px;margin-left:auto;margin-right:auto;font-size:.97rem;line-height:1.5}
.notice{border-radius:16px;padding:13px 15px;margin:16px 0;font-size:.92rem;line-height:1.45}
.notice.test{background:var(--warn-bg);border:1px solid #ecd28a;color:#5f4700}
.notice.info{background:var(--blue-50);border:1px solid var(--blue-100)}
.notice.success{background:var(--ok-bg);border:1px solid #a9dec2;color:#084d2b}
.notice.error{background:var(--err-bg);border:1px solid #f3b8b4;color:#7a1712}
.empty-state{border:1px dashed var(--line-strong);border-radius:var(--radius);padding:34px 24px;
  text-align:center;background:var(--paper)}
.empty-state h3{margin-bottom:.4em}
.empty-state p{color:var(--muted);max-width:500px;margin-left:auto;margin-right:auto;font-size:.95rem;line-height:1.5}

/* FAQ */
details.faq{background:var(--paper);border:1px solid var(--line);border-radius:16px;padding:15px 18px;margin-bottom:10px}
details.faq summary{font-weight:600;cursor:pointer;color:var(--blue-950);font-size:.96rem;line-height:1.35}
details.faq summary:hover{color:var(--orange-dark)}
details.faq p{color:var(--muted);margin-top:9px;font-size:.94rem;line-height:1.5}

/* Forms — compact premium */
.form-card{background:var(--paper);border:1px solid var(--line);border-radius:var(--radius);padding:26px;box-shadow:none}
@media(min-width:860px){.form-card{padding:32px}}
.field{margin-bottom:18px}
.field label{display:block;font-weight:600;font-size:.85rem;line-height:1.3;margin-bottom:5px;color:var(--blue-950)}
.field .hint{font-size:.82rem;line-height:1.4;color:var(--muted);margin:4px 0 0}
.hint{font-size:.85rem;line-height:1.45;color:var(--muted)}
.field input[type="text"],.field input[type="email"],.field input[type="tel"],.field input[type="url"],
.field input[type="search"],.field select,.field textarea{
  width:100%;padding:12px 18px;border:1px solid #cbd2de;border-radius:999px;font:inherit;font-size:.95rem;
  background:#fff;color:var(--ink);line-height:1.4;transition:border-color .18s ease,box-shadow .18s ease}
.field textarea{min-height:120px;resize:vertical;border-radius:16px;line-height:1.5}
.field input:focus,.field select:focus,.field textarea:focus{outline:none;border-color:var(--orange);
  box-shadow:0 0 0 3px rgba(242,109,29,.18)}
.field .error-text{color:var(--err);font-size:.85rem;font-weight:600;margin:5px 0 0;display:none}
.field.invalid input,.field.invalid select,.field.invalid textarea{border-color:var(--err)}
.field.invalid .error-text{display:block}
.check-field{display:flex;gap:10px;align-items:flex-start;font-size:.92rem;line-height:1.45}
.check-field input{width:17px;height:17px;margin-top:2px;flex:0 0 auto;accent-color:var(--orange-dark)}
.radio-row{display:flex;flex-wrap:wrap;gap:8px}
.radio-pill{border:1px solid #cbd2de;border-radius:999px;padding:9px 15px;cursor:pointer;
  font-weight:600;font-size:.9rem;line-height:1.3;background:#fff;transition:border-color .18s ease,background .18s ease}
.radio-pill:hover{border-color:var(--blue-900)}
.radio-pill input{accent-color:var(--orange-dark);margin-right:6px}

/* Blog */
.filter-row{display:flex;flex-wrap:wrap;gap:8px;margin:20px 0 6px}
.filter-btn{border:1px solid var(--line-strong);background:#fff;color:var(--blue-900);border-radius:999px;
  padding:8px 15px;min-height:38px;font-weight:600;line-height:1.25;cursor:pointer;font-size:.85rem;font-family:inherit;
  transition:background .18s ease,color .18s ease,border-color .18s ease}
.filter-btn:hover{border-color:var(--blue-900)}
.filter-btn[aria-pressed="true"]{background:var(--blue-900);border-color:var(--blue-900);color:#fff}
.article-meta{font-size:.8rem;line-height:1.4;color:var(--muted);font-weight:600;letter-spacing:.02em}
.prose{font-size:1rem;line-height:1.62}
.prose p{margin-bottom:.9em}
.prose h2{font-size:1.35rem;line-height:1.25;margin-top:1.4em}
.prose li{margin-bottom:.3em}

/* Admin */
.admin-stats{display:grid;gap:14px;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));margin-bottom:22px}
.stat{background:var(--paper);border:1px solid var(--line);border-radius:var(--radius);padding:20px;text-align:center;box-shadow:none}
.stat .num{font-family:var(--font-display);font-size:1.55rem;font-weight:600;color:var(--blue-950);display:block;line-height:1.15}
.stat .lbl{font-size:.72rem;font-weight:600;text-transform:uppercase;letter-spacing:.09em;color:var(--muted)}
.table-wrap{overflow-x:auto;background:var(--paper);border:1px solid var(--line);border-radius:var(--radius)}
table{border-collapse:collapse;width:100%;min-width:620px;font-size:.88rem;line-height:1.45}
th,td{text-align:left;padding:9px 12px;border-bottom:1px solid var(--line);vertical-align:top}
th{background:var(--blue-50);color:var(--blue-950);font-size:.76rem;text-transform:uppercase;letter-spacing:.06em}
.record-list{list-style:none;margin:0;padding:0}
.record-list li{background:var(--paper);border:1px solid var(--line);border-radius:16px;padding:14px 16px;margin-bottom:10px;font-size:.94rem;line-height:1.5}
.record-list .meta{font-size:.82rem;color:var(--muted)}
.admin-tools{display:flex;flex-wrap:wrap;gap:9px;margin:14px 0 22px}

/* Footer */
.site-footer{background:var(--blue-950);color:#c3d2ec}
.site-footer .wrap{padding-top:72px;padding-bottom:28px}
.footer-grid{display:grid;gap:30px}
@media(min-width:820px){.footer-grid{grid-template-columns:1.4fr 1fr 1fr;gap:40px}}
.site-footer h3{color:#fff;font-family:var(--font-body);font-size:.78rem;font-weight:600;
  text-transform:uppercase;letter-spacing:.2em;margin-bottom:14px}
.site-footer p{font-size:.9rem;line-height:1.5}
.site-footer a{color:#e8effc;text-decoration:none;font-size:.9rem;line-height:1.4;transition:color .18s ease}
.site-footer a:hover{color:var(--orange-light)}
.footer-links{list-style:none;margin:0;padding:0}
.footer-links li{margin-bottom:6px}
.footer-bottom{border-top:1px solid rgba(255,255,255,.16);margin-top:48px;padding-top:20px;font-size:.82rem;
  display:flex;flex-wrap:wrap;gap:8px 22px;justify-content:space-between;line-height:1.45}
.footer-bottom a{font-size:.82rem}

/* Images — visual, premium, no layout jump */
.split-img,.band-img{width:100%;display:block;object-fit:cover;border-radius:16px;
  aspect-ratio:4/3;box-shadow:none}
.band-img{aspect-ratio:16/9}
.card.img-card{padding:0;overflow:hidden}
.card-img{width:100%;display:block;object-fit:cover;aspect-ratio:16/10}
.card-body{padding:22px 24px 24px}
.article-hero-img{margin:6px 0 26px}
.pull-line{font-size:clamp(1.2rem,2.6vw,1.6rem);font-weight:600;color:var(--blue-950);
  line-height:1.32;letter-spacing:-.01em;margin:0}

/* Contact / impact / resource details */
.contact-list{list-style:none;margin:0;padding:0}
.contact-list li{display:flex;justify-content:space-between;gap:16px;padding:9px 0;
  border-bottom:1px solid var(--line);font-size:.93rem;line-height:1.45}
.contact-list li:last-child{border-bottom:0}
.contact-list .who{font-weight:600;color:var(--blue-950)}
.contact-list .pending{color:var(--muted)}
.btn[disabled]{opacity:.55;cursor:not-allowed;box-shadow:none}
.btn[disabled]:hover{transform:none}
.philosophy-band{text-align:center}
.philosophy-band h2{max-width:680px;margin-left:auto;margin-right:auto}
.philosophy-band p{max-width:640px;margin-left:auto;margin-right:auto}
.philosophy-band .btn-row{justify-content:center}
.philosophy-band .eyebrow{justify-content:center}
.philosophy-band .eyebrow::after{content:"";width:26px;height:1px;background:var(--orange-light);flex:0 0 auto}


/* --- Focused redesign: hero / believe / blog / FAQ (visual, less text) --- */
.page-hero.slim .wrap{padding-top:48px;padding-bottom:52px}
@media(min-width:860px){.page-hero.slim .wrap{padding-top:64px;padding-bottom:68px}}
.believe-grid{display:grid;gap:36px;align-items:center}
@media(min-width:900px){.believe-grid{grid-template-columns:1.08fr .92fr;gap:64px}}
.believe-quote{font-size:clamp(1.6rem,3.4vw,2.4rem);line-height:1.16;font-weight:600;letter-spacing:-.01em;max-width:600px}
.believe-quote .accent{color:var(--orange-dark)}
.believe-sub{color:var(--muted);font-weight:400;line-height:1.5;max-width:520px;margin-bottom:24px}
.believe-tiles{display:grid;grid-template-columns:1fr 1fr;gap:16px}
.believe-tile{background:var(--paper);border:1px solid var(--line);border-radius:16px;padding:20px;
  font-weight:600;font-size:.92rem;line-height:1.4;color:var(--blue-950);box-shadow:none}
.believe-tile span{display:block;font-size:.72rem;font-weight:600;color:var(--orange-dark);letter-spacing:.12em;margin-bottom:7px}
.believe-img{width:100%;display:block;object-fit:cover;aspect-ratio:4/3;border-radius:16px;box-shadow:none}
@media(min-width:900px){.believe-img{aspect-ratio:4/4.4}}
/* FAQ accordion + help card */
.faq-layout{display:grid;gap:26px;align-items:start}
@media(min-width:900px){.faq-layout{grid-template-columns:1.55fr .85fr;gap:36px}}
.faq-list{background:var(--paper);border:1px solid var(--line);border-radius:16px;padding:8px 24px;box-shadow:none}
details.faq{background:transparent;border:0;border-bottom:1px solid var(--line);border-radius:0;padding:0;margin:0}
details.faq:last-child{border-bottom:0}
details.faq summary{list-style:none;display:flex;align-items:center;justify-content:space-between;gap:16px;
  padding:18px 2px;font-size:.95rem}
details.faq summary::-webkit-details-marker{display:none}
details.faq summary::after{content:"+";flex:0 0 auto;width:26px;height:26px;border:1px solid var(--line-strong);
  border-radius:50%;display:grid;place-items:center;font-size:1rem;font-weight:600;color:var(--orange-dark);
  transition:transform .22s ease,background .22s ease,color .22s ease}
details.faq[open ] summary::after{transform:rotate(45deg);background:var(--blue-900);border-color:var(--blue-900);color:#fff}
details.faq p{margin:0;padding:0 38px 17px 2px;font-size:.93rem;line-height:1.5}
.faq-help{overflow:hidden}
.faq-help .card-body{padding:22px 24px 24px}
.faq-help h3{font-size:1.05rem}
.faq-help p{font-size:.92rem}
/* Blog magazine */
.wf-banner{position:relative;border-radius:16px;overflow:hidden;min-height:260px;display:flex;align-items:flex-end;
  box-shadow:none;margin-bottom:32px}
.wf-banner img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.wf-banner::after{content:"";position:absolute;inset:0;background:linear-gradient(95deg,rgba(6,26,56,.92),rgba(6,26,56,.35))}
.wf-banner .inner{position:relative;z-index:2}
.wf-banner .inner{position:relative;padding:32px;color:#eef3fd;max-width:560px}
.wf-banner h2{color:#fff;margin-bottom:.35em}
.wf-banner p{color:#d7e3f5;font-weight:500;margin:0 0 14px;font-size:.95rem;line-height:1.5}
.wf-banner .eyebrow{color:var(--orange-light)}
.blog-toolbar{display:flex;flex-wrap:wrap;gap:12px;align-items:center;margin-bottom:28px}
.blog-search{flex:1 1 220px;max-width:340px}
.blog-search input{width:100%;padding:11px 18px;min-height:44px;border:1px solid #cbd2de;border-radius:999px;font:inherit;
  font-size:.9rem;background:#fff;color:var(--ink)}
.blog-search input:focus{outline:none;border-color:var(--orange);box-shadow:0 0 0 3px rgba(242,109,29,.18)}
.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.filter-row{flex:2 1 320px;flex-wrap:nowrap;overflow-x:auto;margin:0;padding-bottom:4px;scrollbar-width:none}
.filter-row::-webkit-scrollbar{display:none}
.filter-btn{white-space:nowrap;flex:0 0 auto}
.featured-card{display:grid;margin-bottom:16px}
.featured-card .card-img{aspect-ratio:16/9;height:100%}
.featured-card .card-body{display:flex;flex-direction:column;justify-content:center;padding:32px}
.featured-card h3{font-size:clamp(1.25rem,2.4vw,1.65rem);line-height:1.2}
@media(min-width:820px){.featured-card{grid-template-columns:1.25fr 1fr}
  .featured-card .card-img{aspect-ratio:auto;min-height:300px}}
.blog-card .card-body{padding:20px 22px 22px}
.blog-card h3{font-size:1.02rem;line-height:1.32}
.resource-grid{display:grid;gap:16px;grid-template-columns:1fr 1fr}
@media(min-width:820px){.resource-grid{grid-template-columns:repeat(3,1fr)}}
.resource-tile{background:var(--paper);border:1px solid var(--line);border-radius:16px;padding:22px;
  box-shadow:none;display:flex;flex-direction:column;gap:8px}
.resource-tile .num{font-size:.72rem;font-weight:600;letter-spacing:.12em;color:var(--orange-dark)}
.resource-tile h3{margin:0;font-size:.95rem;line-height:1.35}
.resource-tile .soon{font-size:.78rem;font-weight:600;color:var(--muted);text-transform:uppercase;letter-spacing:.07em}
.resource-tile .btn{margin-top:auto;align-self:flex-start}
@media(prefers-reduced-motion:reduce){details.faq summary::after{transition:none}}

/* Mobile compact — normal phone view stays small and clean */
@media(max-width:640px){
  body{font-size:13px}
  .wrap{padding:0 16px}
  h1{font-size:1.45rem}
  h2{font-size:1.18rem}
  h3{font-size:.92rem}
  .lead{font-size:.85rem}
  .eyebrow{font-size:.64rem;letter-spacing:.18em}
  .header-inner{padding:10px 14px;gap:8px}
  .brand-mark{width:30px;height:30px}
  .brand-text{display:none}
  .header-inner{padding:9px 8px;gap:5px}
  .brand-mark{width:26px;height:26px}
  .btn.header-cta,.btn.header-founder{min-height:26px;padding:3px 6px;font-size:.57rem;letter-spacing:-.01em}
  .menu-btn{min-height:26px;padding:3px 9px;font-size:.68rem}
  .btn{min-height:28px;padding:5px 11px;font-size:.72rem}
  .btn.small{min-height:26px;padding:4px 9px;font-size:.68rem}
  .btn-row{gap:7px;margin-top:15px}
  .hero .wrap{padding-top:36px;padding-bottom:40px}
  .glass-chips{margin-top:22px;gap:7px}
  .glass-chips li{padding:4px 9px;font-size:.68rem}
  .page-hero .wrap{padding-top:40px;padding-bottom:44px}
  .page-hero h1{font-size:1.35rem}
  .section{padding:36px 0}
  .section-head{margin-bottom:24px}
  .grid{gap:12px}
  .card{padding:13px;border-radius:12px}
  .believe-quote{font-size:1.25rem}
  .believe-sub{font-size:.9rem;margin-bottom:18px}
  .believe-tiles{gap:10px}
  .believe-tile{padding:11px;border-radius:11px;font-size:.77rem;line-height:1.32}
  .believe-tile span{font-size:.64rem;margin-bottom:5px}
  .card p{font-size:.83rem}
  .card-body{padding:16px 17px 18px}
  .chips li{padding:4px 9px;font-size:.72rem}
  .quote-band,.cta-band{padding:30px 20px;border-radius:18px}
  .resource-tile{padding:17px}
  .form-card{padding:19px}
  .faq-list{padding:4px 17px}
  details.faq summary{font-size:.9rem}
  details.faq p{font-size:.88rem}
  .site-footer .wrap{padding-top:44px}
}

/* Preview routing + dialog */
.page{display:none}
.page.active{display:block}
.dialog-backdrop{position:fixed;inset:0;background:rgba(6,26,56,.62);z-index:300;display:none;
  align-items:flex-start;justify-content:center;padding:18px 12px;overflow-y:auto}
.dialog-backdrop.open{display:flex}
.dialog{background:#fff;border-radius:16px;max-width:700px;width:100%;padding:32px 28px;box-shadow:0 24px 64px rgba(6,26,56,.28)}
.dialog .close-row{text-align:right;margin-bottom:4px}
@media(prefers-reduced-motion:reduce){
  html{scroll-behavior:auto}
  .hero .wrap>*{animation:none}
  .btn,.card{transition:none}
  .btn:hover,.card:hover{transform:none}
}

"""

JS = r"""
(function(){
"use strict";
var LS={reg:"ws_registrations",msg:"ws_messages",settings:"ws_settings",custom:"ws_custom"};
function read(key,fallback){try{var v=localStorage.getItem(key);return v?JSON.parse(v):fallback;}catch(e){return fallback;}}
function write(key,val){try{localStorage.setItem(key,JSON.stringify(val));}catch(e){}}
function esc(s){return String(s==null?"":s).replace(/[&<>"']/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c];});}
function settings(){var s=read(LS.settings,{});if(typeof s.registrationOpen!=="boolean")s.registrationOpen=true;if(!s.communityLink)s.communityLink="";return s;}
function custom(){var c=read(LS.custom,{});c.programs=c.programs||[];c.events=c.events||[];c.articles=c.articles||[];return c;}
function $(sel,root){return (root||document).querySelector(sel);}
function $$(sel,root){return Array.prototype.slice.call((root||document).querySelectorAll(sel));}

/* Preview only: images embedded once in window.__WS_IMGS, assigned here */
if(window.__WS_IMGS){$$("img[data-img]").forEach(function(im){
  var d=window.__WS_IMGS[im.getAttribute("data-img")];if(d)im.src=d;});}

/* Mobile menu */
var menuBtn=$("#menu-btn"),nav=$("#main-nav");
if(menuBtn&&nav){menuBtn.addEventListener("click",function(){
  var open=nav.classList.toggle("open");menuBtn.setAttribute("aria-expanded",open?"true":"false");
});}
function closeMenu(){if(nav)nav.classList.remove("open");if(menuBtn)menuBtn.setAttribute("aria-expanded","false");}

/* Preview hash routing (only active when .page sections exist) */
var pages=$$(".page[data-route]");
function route(){
  if(!pages.length)return;
  var hash=location.hash.replace(/^#\/?/,"")||"home";
  var target=null;
  pages.forEach(function(p){if(p.getAttribute("data-route")===hash)target=p;});
  if(!target)target=pages[0];
  pages.forEach(function(p){p.classList.toggle("active",p===target);});
  $$("#main-nav a[data-route]").forEach(function(a){
    if(a.getAttribute("data-route")===target.getAttribute("data-route"))a.setAttribute("aria-current","page");
    else a.removeAttribute("aria-current");
  });
  document.title=target.getAttribute("data-title")||document.title;
  closeMenu();
  var scrollId=sessionStorage.getItem("ws_scrollto");
  sessionStorage.removeItem("ws_scrollto");
  if(scrollId){var el=document.getElementById(scrollId);if(el&&el.scrollIntoView){el.scrollIntoView();return;}}
  window.scrollTo(0,0);
  renderAdmin();
}
window.addEventListener("hashchange",route);
$$("[data-scrollto]").forEach(function(a){a.addEventListener("click",function(){
  sessionStorage.setItem("ws_scrollto",a.getAttribute("data-scrollto"));
  if(pages.length&&location.hash===a.getAttribute("href"))route();
});});

/* Program preselect from "Register your interest" buttons */
$$("[data-preselect]").forEach(function(a){a.addEventListener("click",function(){
  sessionStorage.setItem("ws_preselect",a.getAttribute("data-preselect"));
});});

/* Community join buttons use admin-set link when available */
function wireCommunity(){
  var link=settings().communityLink;
  $$("[data-community-join]").forEach(function(a){
    if(link){a.setAttribute("href",link);a.setAttribute("target","_blank");a.setAttribute("rel","noopener");}
  });
  var note=$("#community-link-note");
  if(note&&link)note.textContent="The button above opens the official Spark Trybe community link.";
}

/* Custom (admin-added) content rendering */
function programCard(p){
  return '<article class="card"><span class="badge">Coming soon</span><h3>'+esc(p.title)+'</h3>'+
  '<p>'+esc(p.description)+'</p><p class="article-meta">'+esc(p.category||"Program")+'</p>'+
  '<p><a class="btn small" href="'+regHref()+'" data-preselect="'+esc(p.title)+'">Register your interest</a></p></article>';
}
function eventCard(e){
  return '<article class="card"><span class="badge blue">'+esc(e.category||"Event")+'</span><h3>'+esc(e.title)+'</h3>'+
  '<p>'+esc(e.description)+'</p><p class="article-meta">'+esc(e.when||"Date to be announced")+'</p>'+
  '<p><a class="btn small secondary" href="'+regHref()+'">Register for this event</a></p></article>';
}
function articleCard(a,idx){
  var search=(a.title+" "+a.category+" "+a.excerpt).toLowerCase();
  var src=(window.__WS_IMGS&&window.__WS_IMGS.desk)?window.__WS_IMGS.desk:"images/desk.jpg";
  return '<article class="card img-card blog-card" data-category="'+esc(a.category)+'" data-search="'+esc(search)+'">'+
  '<img class="card-img" src="'+src+'" alt="A notebook, pen and coffee on a writer\u2019s desk" loading="lazy">'+
  '<div class="card-body"><p class="article-meta">'+esc(a.category)+'</p><h3>'+esc(a.title)+'</h3>'+
  '<p><button type="button" class="card-link" data-read-custom="'+idx+'">Read &rarr;</button></p></div></article>';
}
function regHref(){return pages.length?"#/register":"register.html";}
function renderCustom(){
  var c=custom();
  var pc=$("#custom-programs");if(pc)pc.innerHTML=c.programs.map(programCard).join("");
  var ec=$("#custom-events");if(ec){ec.innerHTML=c.events.map(eventCard).join("");
    var empty=$("#events-empty");if(empty&&c.events.length)empty.style.display="none";}
  var bc=$("#custom-articles");if(bc)bc.innerHTML=c.articles.map(articleCard).join("");
  $$("[data-read-custom]").forEach(function(b){b.addEventListener("click",function(){
    var a=custom().articles[Number(b.getAttribute("data-read-custom"))];if(!a)return;
    openDialog('<span class="badge">Writing Friday</span><h2>'+esc(a.title)+'</h2>'+
      '<p class="article-meta">'+esc(a.category)+' &middot; WryteSpark Academy</p>'+
      a.body.split(/\n\s*\n/).map(function(par){return "<p>"+esc(par)+"</p>";}).join(""));
  });});
  $$("[data-preselect]").forEach(function(a){a.addEventListener("click",function(){
    sessionStorage.setItem("ws_preselect",a.getAttribute("data-preselect"));applyPreselect();
  });});
}

/* Dialog */
var backdrop=null;
function openDialog(htmlContent){
  if(!backdrop){
    backdrop=document.createElement("div");backdrop.className="dialog-backdrop";
    backdrop.innerHTML='<div class="dialog" role="dialog" aria-modal="true"><div class="close-row">'+
      '<button type="button" class="btn small ghost" id="dialog-close">Close ✕</button></div><div id="dialog-body"></div></div>';
    document.body.appendChild(backdrop);
    backdrop.addEventListener("click",function(e){if(e.target===backdrop)closeDialog();});
    $("#dialog-close",backdrop).addEventListener("click",closeDialog);
    document.addEventListener("keydown",function(e){if(e.key==="Escape")closeDialog();});
  }
  $("#dialog-body",backdrop).innerHTML=htmlContent;
  backdrop.classList.add("open");
  $("#dialog-close",backdrop).focus();
}
function closeDialog(){if(backdrop)backdrop.classList.remove("open");}

/* FAQ accordion: one open at a time */
$$("details.faq").forEach(function(d){d.addEventListener("toggle",function(){
  if(d.open)$$("details.faq").forEach(function(o){if(o!==d)o.open=false;});
});});

/* Blog search + filter */
var blogSearch=$("#blog-search"),activeFilter="All";
function applyBlogFilter(){
  var q=blogSearch?blogSearch.value.trim().toLowerCase():"";
  var visible=0;
  $$("#blog-grid .blog-card,.featured-card,#custom-articles .blog-card").forEach(function(card){
    var okCat=activeFilter==="All"||card.getAttribute("data-category")===activeFilter;
    var okQ=!q||(card.getAttribute("data-search")||"").indexOf(q)>-1;
    var show=okCat&&okQ;card.style.display=show?"":"none";if(show)visible++;
  });
  var none=$("#blog-none");if(none)none.style.display=visible?"none":"block";
}
if(blogSearch)blogSearch.addEventListener("input",applyBlogFilter);
$$(".filter-btn").forEach(function(b){b.addEventListener("click",function(){
  activeFilter=b.getAttribute("data-filter");
  $$(".filter-btn").forEach(function(x){x.setAttribute("aria-pressed",x===b?"true":"false");});
  applyBlogFilter();
});});

/* Form helpers */
function setInvalid(field,bad){
  var wrap=field.closest(".field");if(wrap)wrap.classList.toggle("invalid",bad);
  field.setAttribute("aria-invalid",bad?"true":"false");return !bad;
}
function validEmail(v){return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v);}
function validateField(field){
  var v=(field.value||"").trim();
  if(field.type==="checkbox")return setInvalid(field,field.required&&!field.checked);
  if(field.required&&!v)return setInvalid(field,true);
  if(field.type==="email"&&v&&!validEmail(v))return setInvalid(field,true);
  if(field.type==="tel"&&v&&v.replace(/\D/g,"").length<7)return setInvalid(field,true);
  return setInvalid(field,false);
}
function validateForm(form){
  var ok=true,first=null;
  $$("input,select,textarea",form).forEach(function(f){
    if(!validateField(f)){ok=false;if(!first)first=f;}
  });
  if(first)first.focus();
  return ok;
}
$$("form[data-validate]").forEach(function(form){
  $$("input,select,textarea",form).forEach(function(f){
    f.addEventListener("blur",function(){validateField(f);});
    f.addEventListener("input",function(){if(f.closest(".field")&&f.closest(".field").classList.contains("invalid"))validateField(f);});
  });
});

/* Registration */
var regForm=$("#register-form");
function applyPreselect(){
  var sel=$("#reg-program");if(!sel)return;
  var want=sessionStorage.getItem("ws_preselect");if(!want)return;
  for(var i=0;i<sel.options.length;i++){if(sel.options[i].value===want){sel.selectedIndex=i;return;}}
  var opt=document.createElement("option");opt.value=want;opt.textContent=want;sel.appendChild(opt);sel.value=want;
}
function applyRegistrationState(){
  var open=settings().registrationOpen;
  var closed=$("#registration-closed"),submit=$("#reg-submit");
  if(closed)closed.style.display=open?"none":"block";
  if(submit){submit.disabled=!open;submit.textContent=open?"Register for a Program":"Registration Closed";}
}
if(regForm){
  applyPreselect();applyRegistrationState();
  var typeRadios=$$('input[name="program-type"]',regForm);
  function syncPaidNote(){
    var checked=$('input[name="program-type"]:checked',regForm);
    var note=$("#paid-note");
    if(note)note.style.display=(checked&&checked.value==="Paid program")?"block":"none";
  }
  typeRadios.forEach(function(r){r.addEventListener("change",syncPaidNote);});syncPaidNote();
  regForm.addEventListener("submit",function(e){
    e.preventDefault();
    if(!settings().registrationOpen){applyRegistrationState();return;}
    if(!validateForm(regForm))return;
    var data=new FormData(regForm);
    var record={id:Date.now(),name:data.get("full-name"),email:data.get("email"),phone:data.get("phone"),
      location:data.get("location"),category:data.get("category"),program:data.get("program"),
      type:data.get("program-type"),reason:data.get("reason"),consent:!!data.get("consent"),
      paymentStatus:(data.get("program-type")==="Paid program")?"Awaiting Academy confirmation":"Free / not applicable",
      submittedAt:new Date().toISOString()};
    var all=read(LS.reg,[]);all.push(record);write(LS.reg,all);
    regForm.reset();syncPaidNote();
    var box=$("#register-success");
    if(box){box.style.display="block";box.scrollIntoView&&box.scrollIntoView({block:"center"});}
  });
}

/* Contact */
var contactForm=$("#contact-form");
if(contactForm){contactForm.addEventListener("submit",function(e){
  e.preventDefault();if(!validateForm(contactForm))return;
  var data=new FormData(contactForm);
  var all=read(LS.msg,[]);
  all.push({id:Date.now(),name:data.get("name"),email:data.get("email"),type:data.get("enquiry-type"),
    subject:data.get("subject"),message:data.get("message"),submittedAt:new Date().toISOString()});
  write(LS.msg,all);contactForm.reset();
  var box=$("#contact-success");
  if(box){box.style.display="block";box.scrollIntoView&&box.scrollIntoView({block:"center"});}
});}

/* Admin (test mode, on-device only) */
function fmtDate(iso){try{return new Date(iso).toLocaleString();}catch(e){return iso;}}
function renderAdmin(){
  var root=$("#admin-root");if(!root)return;
  var regs=read(LS.reg,[]),msgs=read(LS.msg,[]),c=custom(),s=settings();
  $("#stat-regs").textContent=regs.length;
  $("#stat-msgs").textContent=msgs.length;
  $("#stat-custom").textContent=c.programs.length+c.events.length+c.articles.length;
  $("#stat-reg-state").textContent=s.registrationOpen?"Open":"Closed";
  var toggle=$("#toggle-registration");
  if(toggle)toggle.textContent=s.registrationOpen?"Close registration":"Open registration";
  var linkInput=$("#community-link-input");
  if(linkInput&&document.activeElement!==linkInput)linkInput.value=s.communityLink||"";

  var regBody=$("#reg-table-body");
  if(regBody){
    regBody.innerHTML=regs.length?regs.map(function(r){
      return "<tr><td>"+esc(r.name)+"<br><span class='meta'>"+esc(r.email)+"<br>"+esc(r.phone)+"</span></td>"+
      "<td>"+esc(r.program)+"<br><span class='meta'>"+esc(r.type)+"</span></td>"+
      "<td>"+esc(r.category)+"<br><span class='meta'>"+esc(r.location)+"</span></td>"+
      "<td>"+esc(r.paymentStatus)+"</td><td>"+esc(fmtDate(r.submittedAt))+"</td>"+
      "<td><button type='button' class='btn small danger' data-del-reg='"+r.id+"'>Delete</button></td></tr>";
    }).join(""):"<tr><td colspan='6'>No registrations yet on this device. Submit the registration form to test.</td></tr>";
  }
  var msgList=$("#msg-list");
  if(msgList){
    msgList.innerHTML=msgs.length?msgs.map(function(m){
      return "<li><strong>"+esc(m.subject)+"</strong> <span class='badge blue'>"+esc(m.type)+"</span>"+
      "<p>"+esc(m.message)+"</p><p class='meta'>"+esc(m.name)+" &middot; "+esc(m.email)+" &middot; "+esc(fmtDate(m.submittedAt))+"</p>"+
      "<button type='button' class='btn small danger' data-del-msg='"+m.id+"'>Delete message</button></li>";
    }).join(""):"<li>No contact messages yet on this device.</li>";
  }
  var customList=$("#custom-list");
  if(customList){
    var items=[];
    c.programs.forEach(function(p,i){items.push("<li><span class='badge'>Program</span> <strong>"+esc(p.title)+"</strong> "+
      "<button type='button' class='btn small danger' data-del-custom='programs:"+i+"'>Delete</button></li>");});
    c.events.forEach(function(e2,i){items.push("<li><span class='badge blue'>Event</span> <strong>"+esc(e2.title)+"</strong> "+
      "<button type='button' class='btn small danger' data-del-custom='events:"+i+"'>Delete</button></li>");});
    c.articles.forEach(function(a,i){items.push("<li><span class='badge'>Article</span> <strong>"+esc(a.title)+"</strong> "+
      "<button type='button' class='btn small danger' data-del-custom='articles:"+i+"'>Delete</button></li>");});
    customList.innerHTML=items.length?items.join(""):"<li>Nothing added yet. Use the forms below to test adding a program, event or article.</li>";
  }
  $$("[data-del-reg]").forEach(function(b){b.addEventListener("click",function(){
    write(LS.reg,read(LS.reg,[]).filter(function(r){return String(r.id)!==b.getAttribute("data-del-reg");}));renderAdmin();});});
  $$("[data-del-msg]").forEach(function(b){b.addEventListener("click",function(){
    write(LS.msg,read(LS.msg,[]).filter(function(m){return String(m.id)!==b.getAttribute("data-del-msg");}));renderAdmin();});});
  $$("[data-del-custom]").forEach(function(b){b.addEventListener("click",function(){
    var parts=b.getAttribute("data-del-custom").split(":"),cc=custom();
    cc[parts[0]].splice(Number(parts[1]),1);write(LS.custom,cc);renderCustom();renderAdmin();applyBlogFilter();});});
}
function csvCell(v){return '"'+String(v==null?"":v).replace(/"/g,'""')+'"';}
var exportBtn=$("#export-csv");
if(exportBtn)exportBtn.addEventListener("click",function(){
  var regs=read(LS.reg,[]);
  var head=["Name","Email","Phone/WhatsApp","Location","Category","Program","Type","Reason","Consent","Payment status","Submitted"];
  var lines=[head.map(csvCell).join(",")].concat(regs.map(function(r){
    return [r.name,r.email,r.phone,r.location,r.category,r.program,r.type,r.reason,r.consent?"Yes":"No",r.paymentStatus,r.submittedAt].map(csvCell).join(",");
  }));
  var blob=new Blob([lines.join("\n")],{type:"text/csv"});
  var a=document.createElement("a");a.href=URL.createObjectURL(blob);
  a.download="wrytespark-registrations.csv";document.body.appendChild(a);a.click();a.remove();
  setTimeout(function(){URL.revokeObjectURL(a.href);},2000);
});
var toggleBtn=$("#toggle-registration");
if(toggleBtn)toggleBtn.addEventListener("click",function(){
  var s=settings();s.registrationOpen=!s.registrationOpen;write(LS.settings,s);
  applyRegistrationState();renderAdmin();
});
var saveLinkBtn=$("#save-community-link");
if(saveLinkBtn)saveLinkBtn.addEventListener("click",function(){
  var input=$("#community-link-input"),s=settings();
  s.communityLink=input.value.trim();write(LS.settings,s);wireCommunity();
  var note=$("#community-link-saved");if(note){note.style.display="block";}
});
function wireAddForm(formId,kind,fields,after){
  var form=$(formId);if(!form)return;
  form.addEventListener("submit",function(e){
    e.preventDefault();if(!validateForm(form))return;
    var data=new FormData(form),item={};
    fields.forEach(function(f){item[f]=data.get(f);});
    var c=custom();c[kind].push(item);write(LS.custom,c);
    form.reset();renderCustom();renderAdmin();applyBlogFilter();
    var note=$(after);if(note)note.style.display="block";
  });
}
wireAddForm("#add-program-form","programs",["title","category","description"],"#add-program-done");
wireAddForm("#add-event-form","events",["title","category","when","description"],"#add-event-done");
wireAddForm("#add-article-form","articles",["title","category","excerpt","body"],"#add-article-done");
var clearBtn=$("#clear-test-data");
if(clearBtn)clearBtn.addEventListener("click",function(){
  if(!confirm("Delete all test registrations, messages and added content on this device?"))return;
  [LS.reg,LS.msg,LS.custom].forEach(function(k){localStorage.removeItem(k);});
  renderCustom();renderAdmin();applyBlogFilter();
});

renderCustom();wireCommunity();applyBlogFilter();renderAdmin();route();
})();
"""

LOGO_SVG = """<svg class="brand-mark" viewBox="0 0 64 64" role="img" aria-label="WryteSpark Academy logo mark">
<rect width="64" height="64" rx="8" fill="#0a2a5c"/>
<path d="M32 8 L38 26 L56 32 L38 38 L32 56 L26 38 L8 32 L26 26 Z" fill="#f26d1d"/>
<circle cx="32" cy="32" r="5" fill="#fffaf2"/></svg>"""

def header(active="", preview=False):
    items = []
    for slug, label in NAV:
        href = "#/home" if (preview and slug == "index") else (f"#/{slug}" if preview else f"{slug}.html")
        route = "home" if slug == "index" else slug
        current = ' aria-current="page"' if slug == active else ""
        items.append(f'<li><a href="{href}" data-route="{route}"{current}>{label}</a></li>')
    home_href = "#/home" if preview else "index.html"
    reg_href = "#/register" if preview else "register.html"
    founder_href = "#/founder" if preview else "founder.html"
    skip = "#main-content" if preview else "#main"
    return f"""<a class="skip-link" href="{skip}">Skip to main content</a>
<header class="site-header">
  <div class="header-inner">
    <a class="brand" href="{home_href}" aria-label="WryteSpark Academy home">
      {LOGO_SVG}
      <span class="brand-text"><span class="brand-name">WryteSpark Academy</span>
      <span class="brand-tag">Think. Write. Connect.</span></span>
    </a>
    <nav class="main-nav" id="main-nav" aria-label="Main navigation">
      <ul>{''.join(items)}</ul>
    </nav>
    <a class="btn small header-cta" href="{reg_href}">Register for a Program</a>
    <a class="btn small header-founder" href="{founder_href}">Meet the Founder</a>
    <button class="menu-btn" id="menu-btn" type="button" aria-expanded="false" aria-controls="main-nav">Menu</button>
  </div>
</header>"""


def footer(preview=False):
    def href(slug):
        if preview:
            return "#/home" if slug == "index" else f"#/{slug}"
        return f"{slug}.html"
    explore = "".join(f'<li><a href="{href(s)}">{label}</a></li>' for s, label in NAV)
    return f"""<footer class="site-footer">
  <div class="wrap">
    <div class="footer-grid">
      <div>
        <h3>WryteSpark Academy</h3>
        <p>Think critically. Write intentionally. Communicate with confidence.</p>
      </div>
      <nav aria-label="Footer navigation">
        <h3>Explore</h3>
        <ul class="footer-links">{explore}</ul>
      </nav>
      <div>
        <h3>Start here</h3>
        <ul class="footer-links">
          <li><a href="{href('register')}">Register for a Program</a></li>
          <li><a href="{href('spark-trybe')}">Join Spark Trybe</a></li>
          <li><a href="{href('blog')}">Writing Friday articles</a></li>
          <li><a href="{href('founder')}">Meet the Founder</a></li>
          <li><a href="{href('impact')}">Testimonials &amp; Impact</a></li>
          <li><a href="{href('contact')}">Contact &amp; partnerships</a></li>
          <li><a href="{href('admin')}">Admin (test mode)</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>&copy; WryteSpark Academy. All rights reserved.</span>
      <span><a href="{href('privacy')}">Privacy Policy</a> &middot; <a href="{href('terms')}">Terms of Use</a></span>
    </div>
  </div>
</footer>"""


def page_hero(eyebrow, title, lead, slim=False):
    return f"""<section class="page-hero{' slim' if slim else ''}"><div class="wrap">
<p class="eyebrow">{eyebrow}</p><h1>{title}</h1><p class="lead">{lead}</p>
</div></section>"""


def pillar_cards():
    cards = []
    for i, p in enumerate(PILLARS, 1):
        cards.append(f"""<article class="card img-card">
{img(p['image'], "card-img")}
<div class="card-body">
<p class="eyebrow">{i:02d} &middot; {p['kicker']}</p>
<h3>{p['name']}</h3><p>{p['short']}</p>
<p><a class="card-link" href="programs.html#{p['id']}">Explore {p['name']} &rarr;</a></p>
</div></article>""")
    return '<div class="grid cols-3">' + "".join(cards) + "</div>"


def value_cards():
    return '<div class="grid cols-3">' + "".join(
        f'<article class="card value-card"><h3>{name}</h3><p>{desc}</p></article>'
        for name, desc in VALUES) + "</div>"


def article_cards(articles=None):
    cards = []
    for a in (ARTICLES if articles is None else articles):
        search = html.escape(f"{a['title']} {a['category']} {a['excerpt']}".lower(), quote=True)
        cards.append(f"""<article class="card img-card blog-card" data-category="{a['category']}" data-search="{search}">
{img(a['image'], "card-img")}
<div class="card-body">
<p class="article-meta">{a['category']} &middot; {a['read']}</p>
<h3>{a['title']}</h3>
<p><a class="card-link" href="{a['slug']}.html">Read &rarr;</a></p>
</div></article>""")
    return "".join(cards)


def featured_card(a):
    search = html.escape(f"{a['title']} {a['category']} {a['excerpt']}".lower(), quote=True)
    return f"""<article class="card img-card blog-card featured-card" data-category="{a['category']}" data-search="{search}">
{img(a['image'], "card-img", eager=True)}
<div class="card-body">
<span class="badge">Featured &middot; Writing Friday</span>
<h3>{a['title']}</h3>
<p class="article-meta">{a['category']} &middot; {a['read']}</p>
<p><a class="card-link" href="{a['slug']}.html">Read the Article &rarr;</a></p>
</div></article>"""


def faq_block():
    items = "".join(
        f'<details class="faq"><summary>{q}</summary><p>{a}</p></details>' for q, a in FAQS)
    return f"""<section class="section tint" id="faq"><div class="wrap">
<div class="section-head"><p class="eyebrow">Questions</p><h2>Frequently asked questions</h2></div>
<div class="faq-layout">
<div class="faq-list">{items}</div>
<aside class="card img-card faq-help">
{img("community", "card-img")}
<div class="card-body">
<h3>Still have a question?</h3>
<p>Ask us directly &mdash; we would love to hear from you.</p>
<p><a class="btn small" href="contact.html">Contact Us</a></p>
</div></aside>
</div>
</div></section>"""


def cta_band(title="Your voice is worth developing. Your ideas are worth sharing.",
             text="Take the next step towards becoming a more intentional thinker, writer and communicator."):
    return f"""<section class="section"><div class="wrap">
<div class="cta-band"><p class="eyebrow">Begin</p><h2>{title}</h2><p>{text}</p>
<div class="btn-row">
<a class="btn light" href="register.html">Register for a Program</a>
<a class="btn secondary" href="spark-trybe.html">Join Spark Trybe</a>
</div></div></div></section>"""


def philosophy_band():
    return """<section class="section"><div class="wrap">
<div class="quote-band philosophy-band">
<p class="eyebrow">Our philosophy</p>
<h2>Before the writing comes the thinking. Beyond the writing comes the impact.</h2>
<p>WryteSpark Academy exists to raise individuals who do not merely consume information or put words
on paper, but who think independently, understand themselves, communicate intentionally, create
innovative ideas and use their voices to create meaningful change.</p>
<p>Writing is more than a skill. It is a foundation for clarity, confidence, leadership,
self-discovery and transformation.</p>
<p class="pull-line" style="color:#fff;margin-top:18px">Think. Write. Connect.</p>
<div class="btn-row">
<a class="btn light" href="register.html">Get Started</a>
<a class="btn secondary" href="spark-trybe.html">Join Spark Trybe</a>
</div>
</div></div></section>"""



def home_body():
    audience = ["Students finding their voice", "Aspiring writers", "Professionals",
                "Emerging leaders", "Young people", "Lifelong learners"]
    chips = "".join(f"<li>{a}</li>" for a in audience)
    return f"""
<section class="hero">
{img("hero", "hero-bg", eager=True)}
<div class="wrap">
<p class="eyebrow">Think &middot; Write &middot; Connect</p>
<h1>Don&rsquo;t just write words. Build a <span class="accent">voice</span> that matters.</h1>
<p class="lead">A growth-oriented learning organization helping you think critically, write
intentionally and communicate with confidence.</p>
<div class="btn-row">
<a class="btn" href="programs.html">Explore Our Programs</a>
<a class="btn secondary" href="spark-trybe.html">Join Spark Trybe</a>
</div>
<ul class="glass-chips">
<li>Practical training</li>
<li>Meaningful conversations</li>
<li>Discover your voice</li>
</ul>
</div>
</section>

<section class="section"><div class="wrap believe-grid">
<div>
<p class="eyebrow">01 &middot; What we believe</p>
<h2 class="believe-quote">Before the writing comes the thinking.<br>
Beyond the writing comes the <span class="accent">impact.</span></h2>
<p class="believe-sub">Developing your voice transforms how you learn, lead, connect and contribute.</p>
<div class="believe-tiles">
<div class="believe-tile"><span>01</span>Understand yourself</div>
<div class="believe-tile"><span>02</span>Organise your thoughts</div>
<div class="believe-tile"><span>03</span>Communicate your values</div>
<div class="believe-tile"><span>04</span>Create impact</div>
</div>
</div>
{img("about", "believe-img")}
</div></section>

<section class="section alt"><div class="wrap">
<div class="section-head"><p class="eyebrow">02 &middot; Our learning approach</p>
<h2>Think. Write. Connect.</h2></div>
{pillar_cards()}
<div class="btn-row">
<a class="btn secondary" href="about.html">Discover Our Learning Approach</a></div>
</div></section>

<section class="section"><div class="wrap split">
<div>
<p class="eyebrow">03 &middot; Who we are here for</p>
<h2>There is a place for you here.</h2>
<p class="lead">Whether you are a student finding your voice, an aspiring writer developing your
craft, a professional seeking clearer communication or an emerging leader ready to create value,
there is a place for you here.</p>
<ul class="chips">{chips}</ul>
</div>
{img("reading")}
</div></section>

<section class="section tint"><div class="wrap">
<div class="section-head"><p class="eyebrow">04 &middot; Explore opportunities</p>
<h2>Learn. Grow. Connect.</h2>
<p class="lead">Learn through practical programs, grow through community challenges and connect
through conversations that challenge you to become more.</p></div>
<div class="grid cols-3">
<article class="card img-card">{img("connect", "card-img")}<div class="card-body">
<span class="badge">Programs</span><h3>Practical programs</h3>
<p>Think, Write and Connect learning pathways.</p>
<p><a class="card-link" href="programs.html">View Programs &rarr;</a></p></div></article>
<article class="card img-card">{img("events", "card-img")}<div class="card-body">
<span class="badge blue">Events</span><h3>Workshops &amp; conversations</h3>
<p>Webinars, masterclasses and writing challenges.</p>
<p><a class="card-link" href="events.html">Explore Upcoming Events &rarr;</a></p></div></article>
<article class="card img-card">{img("community", "card-img")}<div class="card-body">
<span class="badge green">Community</span><h3>Spark Trybe</h3>
<p>Find your people. Develop your voice. Grow together.</p>
<p><a class="card-link" href="spark-trybe.html">Join the Community &rarr;</a></p></div></article>
</div>
</div></section>

<section class="section alt"><div class="wrap">
<div class="section-head"><p class="eyebrow">05 &middot; Resources</p>
<h2>Ideas worth thinking about. Lessons worth applying.</h2>
<p class="lead">Explore Writing Friday, practical guides and thoughtful articles on writing,
communication, critical thinking and personal growth.</p></div>
<div class="grid cols-3">{article_cards()}</div>
<div class="btn-row"><a class="btn secondary" href="blog.html#resources">Visit the Resource Centre</a></div>
</div></section>

<section class="section"><div class="wrap split">
<div>
<p class="eyebrow">06 &middot; Testimonials &amp; impact</p>
<h2>Growth you can see. Impact you can feel.</h2>
<p class="lead">Stories, transformations and verified impact from our programs and community &mdash;
published as they are confirmed.</p>
<div class="btn-row"><a class="btn secondary" href="impact.html">See Our Impact</a></div>
</div>
{img("community")}
</div></section>

<section class="section" style="padding-top:0"><div class="wrap">
<div class="cta-band"><p class="eyebrow">Begin</p>
<h2>Your voice is worth developing. Your ideas are worth sharing.</h2>
<p>Take the next step towards becoming a more intentional thinker, writer and communicator.</p>
<div class="btn-row"><a class="btn light" href="register.html">Get Started</a></div>
</div></div></section>
"""



def about_body():
    return f"""
{page_hero("About Us", "A growth-oriented learning organization",
  "Writing as a foundation for thinking, communication and transformation.")}
<section class="section"><div class="wrap split">
<div>
<p class="eyebrow">Who we are</p>
<h2>More than words on paper</h2>
<p class="lead">WryteSpark Academy is a growth-oriented learning organization founded on the belief
that writing is a foundation for thinking, communication and transformation.</p>
<p>We exist for individuals who want more than the ability to put words on paper. We help people
understand themselves, organize their ideas, discover their voices and communicate in ways that
create value.</p>
<p>Our learning experiences combine writing, critical thinking, personal development, communication
and community.</p>
<p>Because whether you are building a career, leading a team, sharing a story or creating something
new, your ability to think and communicate matters.</p>
<div class="btn-row"><a class="btn" href="programs.html">Explore Our Programs</a>
<a class="btn secondary" href="spark-trybe.html">Meet Spark Trybe</a></div>
</div>
{img("reading")}
</div></section>

<section class="section tint"><div class="wrap">
<div class="grid cols-2">
<article class="card"><p class="eyebrow">Our vision</p>
<p class="lead" style="color:var(--ink)">To raise a generation of critical thinkers, intentional
writers, and effective communicators who understand their voice, communicate with purpose, and create
meaningful impact in their communities and the world.</p></article>
<article class="card"><p class="eyebrow">Our mission</p>
<p class="lead" style="color:var(--ink)">To equip young people with the knowledge, practical skills,
tools, and supportive community needed to think critically, write intentionally, communicate
confidently, and thrive in an evolving digital world.</p></article>
</div>
</div></section>

<section class="section"><div class="wrap split">
{img("about")}
<div>
<p class="eyebrow">What makes us different</p>
<h2>Writing, connected to becoming</h2>
<p class="lead">At WryteSpark Academy, we do not teach writing as an isolated skill. We connect
writing to self-discovery, critical thinking, effective communication, leadership and innovation.</p>
<p>Our goal is not simply to help people become better writers. It is to help them become individuals
who can think clearly, express themselves meaningfully, develop innovative ideas and contribute value
wherever they find themselves.</p>
<p class="pull-line">Think. Write. Connect.</p>
</div>
</div></section>

<section class="section alt"><div class="wrap">
<div class="grid cols-2">
<div class="empty-state">
<p class="eyebrow" style="justify-content:center">Our story</p>
<h3>The WryteSpark story &mdash; coming soon</h3>
<p>The story behind WryteSpark Academy &mdash; what inspired its creation, the problem it seeks to
solve and the transformation it hopes to create &mdash; will be published here once provided by the
founder.</p>
</div>
<div class="empty-state">
<p class="eyebrow" style="justify-content:center">Meet the founder</p>
<h3>Founder profile &mdash; coming soon</h3>
<p>The founder&rsquo;s biography, photograph and introduction will appear here once approved.</p>
</div>
</div>
</div></section>

<section class="section"><div class="wrap">
<div class="section-head"><p class="eyebrow">Our core values</p>
<h2>What we stand for</h2></div>
{value_cards()}
<div class="btn-row">
<a class="btn secondary" href="impact.html">Testimonials &amp; Impact</a></div>
</div></section>
{philosophy_band()}
"""



def programs_body():
    cards, details = [], []
    for p in PILLARS:
        cards.append(f"""<article class="card img-card">
{img(p['image'], "card-img")}
<div class="card-body">
<span class="badge">Coming soon</span>
<p class="eyebrow">{p['name']} &middot; {p['kicker']}</p>
<h3>{p['name']} Pathway</h3><p>{p['detail']}</p>
<p><a class="btn small secondary" href="programs.html#{p['id']}">View Program</a>
<a class="btn small" href="register.html" data-preselect="{p['name']} Pathway">Register interest</a></p>
</div></article>""")
        outcomes = "".join(f"<li>{o}</li>" for o in p["outcomes"])
        topics = "".join(f"<li>{t}</li>" for t in p["topics"])
        details.append(f"""<section class="section" id="{p['id']}"><div class="wrap split">
{img(p['image'])}
<div>
<p class="eyebrow">{p['kicker']}</p>
<h2>{p['name']}</h2>
<p class="lead">{p['detail']}</p>
<ul class="check-list">{outcomes}</ul>
<ul class="chips" style="margin-top:16px">{topics}</ul>
<p style="margin-top:16px"><span class="badge">Coming soon</span></p>
<p class="hint">Level, format, curriculum, schedule, fee and registration deadline will be published
once confirmed. Certificate information will be stated on the program page where applicable.</p>
<div class="btn-row"><a class="btn" href="register.html" data-preselect="{p['name']} Pathway">Register your interest</a></div>
</div>
</div></section>""")
    return f"""
{page_hero("Our Programs", "Growth is not limited to one skill.",
  "Our programs are designed to help individuals develop the mindset, communication skills, "
  "confidence and connections needed to unlock their potential and create value.")}
<section class="section"><div class="wrap">
<div class="section-head"><p class="eyebrow">Our three learning pillars</p>
<h2>Think. Write. Connect.</h2></div>
<div class="grid cols-3">{''.join(cards)}</div>
<div id="custom-programs" class="grid cols-3" style="margin-top:20px"></div>
</div></section>
{''.join(details)}
<section class="section alt"><div class="wrap">
<div class="section-head"><p class="eyebrow">Free &amp; paid programs</p>
<h2>Learning opportunities for every stage</h2></div>
<div class="grid cols-2">
<article class="card"><span class="badge green">Free programs</span>
<h3>Start without a fee</h3>
<p>Free programs are open for direct registration once announced. Confirmed details appear on the
program page before registration opens.</p></article>
<article class="card"><span class="badge">Paid programs</span>
<h3>Go deeper</h3>
<p>For paid programs, the confirmed fee and payment instructions are provided through official
Academy channels only. No fee is charged on this test website.</p></article>
</div>
</div></section>
<section class="section tint"><div class="wrap narrow">
<p class="eyebrow">Not sure where to start?</p>
<h2>Start with your voice</h2>
<p class="lead">Finding direction? <strong>Think</strong>. Ideas you struggle to express?
<strong>Write</strong>. Ready to lead? <strong>Connect</strong>.</p>
<div class="btn-row"><a class="btn" href="register.html">Register for a Program</a>
<a class="btn secondary" href="contact.html">Ask a Question</a></div>
</div></section>
{faq_block()}
"""



def spark_body():
    experiences = ["Writing challenges", "Creative writing prompts",
                   "Personal development conversations", "Peer learning and engagement",
                   "Community showcases", "Constructive feedback",
                   "Networking and collaboration", "Learning opportunities",
                   "Meaningful discussions"]
    cards = "".join(
        f'<article class="card"><span class="badge green">Spark Trybe</span><h3>{e}</h3></article>'
        for e in experiences)
    return f"""
{page_hero("Spark Trybe", "Find your people. Develop your voice. Grow together.",
  "The community within WryteSpark Academy for writers, thinkers and individuals committed to "
  "intentional growth.")}
<section class="section"><div class="wrap split">
<div>
<p class="eyebrow">Community introduction</p>
<h2>A space to learn and become</h2>
<p class="lead">It is a space to learn, share ideas, explore perspectives and build the confidence
to express yourself.</p>
<p>Through challenges, conversations and meaningful connections, we encourage one another to think
deeply, write consistently and keep becoming.</p>
<div class="btn-row">
<a class="btn" href="register.html" data-community-join data-preselect="Spark Trybe Community">Join Spark Trybe</a>
<a class="btn secondary" href="blog.html">Read Writing Friday</a>
</div>
<p class="hint" id="community-link-note" style="margin-top:14px">
The official community link will be published here once confirmed.</p>
</div>
{img("community")}
</div></section>

<section class="section alt"><div class="wrap">
<div class="section-head"><p class="eyebrow">Inside the Trybe</p>
<h2>What happens within Spark Trybe?</h2></div>
<div class="grid cols-3">{cards}</div>
</div></section>

<section class="section tint"><div class="wrap split">
<div class="quote-band">
<p class="eyebrow">Our signature challenge</p>
<h2>The Spark Tribe Challenge</h2>
<p>An intentional writing challenge designed to encourage critical thinking, creativity,
self-expression, consistency and meaningful communication.</p>
<p>The challenge provides participants with opportunities to explore different perspectives,
experiment with different forms of writing and develop their unique voices.</p>
<p>Editions and dates will be announced here and on Events.</p>
</div>
{img("desk")}
</div></section>

<section class="section"><div class="wrap split">
<div>
<p class="eyebrow">Join the community</p>
<h2>Grow with people who understand your journey</h2>
<p class="lead">Growth becomes more meaningful when you have people who understand your journey and
challenge you to become better.</p>
<div class="btn-row">
<a class="btn" href="register.html" data-community-join data-preselect="Spark Trybe Community">Join Spark Trybe</a>
<a class="btn secondary" href="events.html">Explore Events</a>
</div>
</div>
<div>
<p class="eyebrow">Before you join</p>
<h2>The spirit of the Trybe</h2>
<ul class="check-list">
<li>Be kind &mdash; critique ideas, never people.</li>
<li>Share honestly; credit the work of others.</li>
<li>Encourage fellow members. Growth is shared.</li>
<li>Keep community conversations inside the community.</li>
<li>Show up consistently. Small effort builds voices.</li>
</ul>
<p class="hint" style="margin-top:14px">Approved community guidelines will be published before the link opens.</p>
</div>
</div></section>
"""



def events_body():
    cats = [
        ("Webinars", "Focused online learning sessions."),
        ("Panel Discussions", "Honest conversations with practitioners."),
        ("Workshops", "Practical, hands-on learning."),
        ("Masterclasses", "Deep dives that build real skill."),
        ("Writing Challenges", "Including the Spark Tribe Challenge."),
        ("Community Conversations", "Meaningful discussions inside Spark Trybe."),
        ("Training Sessions", "Structured learning for groups and teams."),
        ("Special Learning Events", "Occasions designed to spark growth."),
    ]
    cards = "".join(f'<article class="card"><span class="badge blue">{name}</span><p>{desc}</p></article>'
                    for name, desc in cats)
    past = ["Event highlights", "Approved photographs", "Event summaries",
            "Recordings, where available", "Participant feedback", "Key takeaways"]
    past_chips = "".join(f"<li>{x}</li>" for x in past)
    return f"""
{page_hero("Events", "Conversations that spark growth.",
  "Learning does not end in the classroom.")}
<section class="section" id="upcoming"><div class="wrap">
{img("events", "band-img")}
<div class="section-head" style="margin-top:30px"><p class="eyebrow">Upcoming events</p>
<h2>Learn, exchange ideas, connect</h2>
<p class="lead">At WryteSpark Academy, we create opportunities for individuals to learn, exchange
ideas, connect and explore meaningful conversations through events designed to inspire growth and
transformation.</p></div>
<div id="custom-events" class="grid cols-3"></div>
<div class="empty-state" id="events-empty">
<h3>Upcoming events will be announced here</h3>
<p>Dates, times, speakers, venues and registration deadlines appear here once confirmed.</p>
<div class="btn-row">
<a class="btn" href="events.html#upcoming">Explore Upcoming Events</a>
<a class="btn secondary" href="register.html" data-preselect="Events">Register for This Event</a>
<a class="btn secondary" href="spark-trybe.html">Join Spark Trybe</a></div>
</div>
</div></section>
<section class="section alt"><div class="wrap">
<div class="section-head"><p class="eyebrow">Types of events</p>
<h2>Ways we gather</h2></div>
<div class="grid cols-3">{cards}</div>
</div></section>
<section class="section"><div class="wrap split">
<div>
<p class="eyebrow">Past events</p>
<h2>Relive the moments</h2>
<p class="lead">Previous events will be documented here with highlights and takeaways, once approved
materials are available.</p>
<ul class="chips">{past_chips}</ul>
</div>
<div class="empty-state">
<h3>Past event archive &mdash; coming soon</h3>
<p>No past events are published yet. Approved photographs, summaries and recordings will appear here.</p>
</div>
</div></section>
<section class="section tint"><div class="wrap narrow">
<p class="eyebrow">Host or collaborate</p>
<h2>Bring WryteSpark to your community</h2>
<p class="lead">Speaking, training or collaboration? We would love to hear from you.</p>
<div class="btn-row"><a class="btn secondary" href="contact.html">Contact Us</a></div>
</div></section>
"""



def blog_body():
    categories = ["All", "Writing Friday", "Writing and Communication", "Personal Development",
                  "Critical Thinking", "Leadership and Influence", "Creativity and Innovation",
                  "Self-Discovery", "Community Stories", "Educational Resources"]
    # Writing Friday is the series every starter article belongs to; filter maps to all of them.
    filters = "".join(
        f'<button type="button" class="filter-btn" data-filter="{"All" if c == "Writing Friday" else c}" '
        f'aria-pressed="{"true" if c == "All" else "false"}">{c}</button>'
        for c in categories)
    resources = ["Writing guides", "Templates", "Journaling prompts", "Worksheets",
                 "Recommended books", "Downloadable educational materials", "Writing frameworks",
                 "Personal development resources", "Recommended learning tools"]
    resource_cards = "".join(f"""<article class="resource-tile"><span class="num">{i:02d}</span>
<h3>{r}</h3><span class="soon">Coming soon</span>
<button type="button" class="btn small ghost" disabled>Download Resource</button></article>"""
                             for i, r in enumerate(resources, 1))
    return f"""
{page_hero("Blog &amp; Resources", "Ideas worth thinking about. Lessons worth applying.",
  "Practical lessons on writing, thinking and intentional growth.", slim=True)}
<section class="section" style="padding-top:36px"><div class="wrap">
<div class="wf-banner">
<div class="inner">
<p class="eyebrow">Writing Friday</p>
<h2>Write with clarity, confidence and intention.</h2>
<p>Practical lessons and honest reflections, every week.</p>
<a class="btn small" href="blog.html#resources">Explore Resources</a>
</div>
{img("desk", "wf-img")}
</div>
<div class="blog-toolbar">
<div class="blog-search">
<label class="sr-only" for="blog-search">Search articles</label>
<input type="search" id="blog-search" name="blog-search" placeholder="Search articles&hellip;" autocomplete="off">
</div>
<div class="filter-row" role="group" aria-label="Filter articles by category">{filters}</div>
</div>
{featured_card(ARTICLES[0])}
<div class="grid cols-2" id="blog-grid">{article_cards(ARTICLES[1:])}</div>
<div id="custom-articles" class="grid cols-3" style="margin-top:18px"></div>
<div class="empty-state" id="blog-none" style="display:none;margin-top:18px">
<h3>No articles match</h3>
<p>Try a different word, or clear the filter.</p>
</div>
</div></section>
<section class="section tint" id="resources"><div class="wrap">
<div class="section-head"><p class="eyebrow">Resource centre</p>
<h2>Tools to help you grow</h2></div>
<div class="resource-grid">{resource_cards}</div>
</div></section>
"""


def article_body(a):
    others = [x for x in ARTICLES if x["slug"] != a["slug"]]
    other_cards = "".join(f"""<article class="card img-card blog-card" data-category="{x['category']}" data-search="">
{img(x['image'], "card-img")}
<div class="card-body">
<p class="article-meta">{x['category']} &middot; {x['read']}</p><h3>{x['title']}</h3>
<p><a class="card-link" href="{x['slug']}.html">Read &rarr;</a></p>
</div></article>""" for x in others)
    return f"""
{page_hero("Writing Friday", a["title"], a["excerpt"])}
<section class="section"><div class="wrap narrow">
<p class="article-meta">{a['series']} &middot; {a['category']} &middot; {a['read']} &middot; WryteSpark Academy</p>
{img(a['image'], "band-img article-hero-img", eager=True)}
<div class="prose">{a['body']}</div>
<div class="notice info"><strong>Keep growing:</strong> join <a href="spark-trybe.html">Spark Trybe</a>
or <a href="register.html">register your interest</a> in a program.</div>
<p><a href="blog.html">&larr; Back to Blog &amp; Resources</a></p>
</div></section>
<section class="section alt"><div class="wrap">
<div class="section-head"><p class="eyebrow">Keep reading</p><h2>More from Writing Friday</h2></div>
<div class="grid cols-2">{other_cards}</div>
</div></section>
"""



def founder_body():
    return f"""
{page_hero("Meet the Founder", "The story behind WryteSpark Academy",
  "Founder story and photograph coming soon.")}
<section class="section"><div class="wrap narrow">
<div class="card">
<span class="badge">Coming soon</span>
<h3>Meet the Founder</h3>
<p>This page is ready for the founder&rsquo;s story, photograph and message. Content will be added once provided.</p>
<div class="btn-row"><a class="btn secondary" href="about.html">About the Academy</a>
<a class="btn" href="contact.html">Contact Us</a></div>
</div>
</div></section>
"""

def impact_body():
    areas = [
        ("Participant Testimonials", "Words from participants, shared with permission."),
        ("Success Stories", "Journeys of growth through our programs and community."),
        ("Participants Trained", "Verified training numbers, published once confirmed."),
        ("Programs Completed", "Completed cohorts and learning experiences."),
        ("Community Growth", "How Spark Trybe is growing and connecting."),
        ("Writing Transformations", "Before-and-after growth in voice and clarity."),
        ("Participant Achievements", "Milestones worth celebrating, with permission."),
        ("Before-and-After Writing Samples", "Real writing samples, published only with permission."),
        ("Impact Reports", "Documented transformation across the Academy."),
    ]
    cards = "".join(f"""<article class="card"><span class="badge">Coming soon</span>
<h3>{name}</h3><p>{desc}</p></article>""" for name, desc in areas)
    return f"""
{page_hero("Testimonials &amp; Impact", "Growth you can see. Impact you can feel.",
  "Documenting the transformation created through WryteSpark Academy&rsquo;s programs, challenges "
  "and learning experiences.")}
<section class="section"><div class="wrap">
{img("community", "band-img")}
<div class="notice info" style="margin-top:24px"><strong>Genuine and verified only.</strong>
All testimonials, statistics and participant stories must be genuine and verified before publication.
Nothing on this page is invented &mdash; each section fills in as approved stories and figures are
confirmed.</div>
<div class="section-head" style="margin-top:28px"><p class="eyebrow">What will live here</p>
<h2>Transformation, documented</h2></div>
<div class="grid cols-3">{cards}</div>
</div></section>
<section class="section tint"><div class="wrap narrow">
<p class="eyebrow">Your story matters</p>
<h2>Be part of the impact</h2>
<p class="lead">Join a program or the Spark Trybe community, grow your voice, and one day your story
could encourage someone else to begin.</p>
<div class="btn-row"><a class="btn" href="register.html">Register for a Program</a>
<a class="btn secondary" href="contact.html">Share Your Story</a></div>
</div></section>
{philosophy_band()}
"""


def register_body():
    return """
""" + page_hero("Register", "Register for a Program",
  "Tell us what you want to grow in. Be first to hear when your program opens.") + """
<section class="section"><div class="wrap split">
<div>
<p class="eyebrow">Before you register</p>
<h2>Your next step starts here</h2>
<p class="lead">Think, Write and Connect pathways are being prepared. Register now to receive
confirmed details first.</p>
<ul class="check-list">
<li>Free and paid programs, listed with confirmed details.</li>
<li>Payment instructions only through official Academy channels.</li>
<li>Your details are used only for your registration.</li>
</ul>
<img class="split-img" data-img="desk" src="images/desk.jpg" alt="A notebook, pen and coffee on a writer&rsquo;s desk" loading="lazy" decoding="async" style="margin-top:20px">
<div class="notice test"><strong>Test mode:</strong> this preview is for testing. Submissions are saved
only on this device &mdash; email confirmations and payments are not connected yet.</div>
</div>
<div class="form-card">
<div class="notice error" id="registration-closed" style="display:none" role="alert">
<strong>Registration is currently closed.</strong> Please check back soon, or contact the Academy.</div>
<div class="notice success" id="register-success" style="display:none" role="status">
<strong>You&rsquo;re registered!</strong> Thank you for choosing to grow with WryteSpark Academy.
Please check your email for the next steps. <em>(Test mode: no email is sent yet; your submission was
saved on this device only.)</em></div>
<form id="register-form" data-validate novalidate>
<div class="field"><label for="reg-name">Full name *</label>
<input type="text" id="reg-name" name="full-name" autocomplete="name" required>
<p class="error-text">Please enter your full name.</p></div>
<div class="field"><label for="reg-email">Email address *</label>
<input type="email" id="reg-email" name="email" autocomplete="email" required>
<p class="error-text">Please enter a valid email address.</p></div>
<div class="field"><label for="reg-phone">Phone / WhatsApp number *</label>
<input type="tel" id="reg-phone" name="phone" autocomplete="tel" required>
<p class="error-text">Please enter a valid phone or WhatsApp number.</p></div>
<div class="field"><label for="reg-location">Location (city / country) *</label>
<input type="text" id="reg-location" name="location" autocomplete="address-level2" required>
<p class="error-text">Please tell us where you are based.</p></div>
<div class="field"><label for="reg-category">I am a&hellip; *</label>
<select id="reg-category" name="category" required>
<option value="">Choose one</option>
<option>Student</option><option>Aspiring writer</option><option>Young professional</option>
<option>Emerging leader</option><option>Entrepreneur</option><option>Content creator</option>
<option>Lifelong learner</option><option>Other</option>
</select><p class="error-text">Please choose the option closest to you.</p></div>
<div class="field"><label for="reg-program">Program / pathway *</label>
<select id="reg-program" name="program" required>
<option value="">Choose a program</option>
<option>Think Pathway</option><option>Write Pathway</option><option>Connect Pathway</option>
<option>Spark Trybe Community</option><option>Events</option><option>Not sure yet</option>
</select><p class="error-text">Please choose a program or pathway.</p></div>
<div class="field"><label id="program-type-label">Program type</label>
<div class="radio-row" role="radiogroup" aria-labelledby="program-type-label">
<label class="radio-pill"><input type="radio" name="program-type" value="Free program" checked>Free program</label>
<label class="radio-pill"><input type="radio" name="program-type" value="Paid program">Paid program</label>
<label class="radio-pill"><input type="radio" name="program-type" value="Not sure">Not sure</label>
</div></div>
<div class="notice info" id="paid-note" style="display:none">For paid programs, the confirmed fee and
payment instructions will be sent by the Academy through official channels. No payment is taken on this
test page.</div>
<div class="field"><label for="reg-reason">Why do you want to join? *</label>
<textarea id="reg-reason" name="reason" required placeholder="Tell us your goal in a few sentences&hellip;"></textarea>
<p class="error-text">Please tell us briefly why you want to join.</p></div>
<div class="field"><div class="check-field">
<input type="checkbox" id="reg-consent" name="consent" required>
<label for="reg-consent" style="font-weight:600">I consent to WryteSpark Academy storing my details to
manage my registration and contact me about its programs. *</label>
</div><p class="error-text">Please give your consent so we can process your registration.</p></div>
<button class="btn" type="submit" id="reg-submit" style="width:100%">Register for a Program</button>
<p class="hint" style="color:var(--muted);font-size:.88rem;margin-top:12px">Test mode: saved on this
device only. Email and payment are not connected yet.</p>
</form>
</div>
</div></section>
"""



def contact_body():
    areas = ["General enquiries", "Program registration and support", "Training invitations",
             "Speaking engagements", "Partnerships and collaborations", "Community enquiries",
             "Sponsorship opportunities"]
    chips = "".join(f"<li>{a}</li>" for a in areas)
    options = "".join(f"<option>{a}</option>" for a in areas)
    channels = ["Email", "WhatsApp", "LinkedIn", "Instagram", "Facebook"]
    contact_list = "".join(
        f'<li><span class="who">{c}</span><span class="pending">To be provided</span></li>'
        for c in channels)
    return f"""
{page_hero("Contact Us", "Let&rsquo;s start a meaningful conversation.",
  "Have a question, an idea, a partnership proposal or an opportunity to collaborate? "
  "We would love to hear from you.")}
<section class="section"><div class="wrap split">
<div>
<p class="eyebrow">Areas of enquiry</p>
<h2>How can we help?</h2>
<img class="split-img" data-img="reading" src="images/reading.jpg" alt="A young woman reading and writing with focus" loading="lazy" decoding="async">
<ul class="chips" style="margin-top:18px">{chips}</ul>
<div class="card" style="margin-top:20px">
<h3>Official contact information</h3>
<ul class="contact-list">{contact_list}</ul>
<p class="hint" style="margin-top:10px">Official channels will be published here once confirmed.
Until then, please use the form.</p>
</div>
<p style="margin-top:16px">Looking for answers first? <a href="programs.html#faq">Read our FAQs</a>.</p>
</div>
<div class="form-card">
<div class="notice success" id="contact-success" style="display:none" role="status">
<strong>Message received.</strong> Thank you for reaching out to WryteSpark Academy.
<em>(Test mode: saved on this device only; email is not connected yet.)</em></div>
<form id="contact-form" data-validate novalidate>
<div class="field"><label for="contact-name">Full name *</label>
<input type="text" id="contact-name" name="name" autocomplete="name" required>
<p class="error-text">Please enter your full name.</p></div>
<div class="field"><label for="contact-email">Email address *</label>
<input type="email" id="contact-email" name="email" autocomplete="email" required>
<p class="error-text">Please enter a valid email address.</p></div>
<div class="field"><label for="contact-type">Type of enquiry *</label>
<select id="contact-type" name="enquiry-type" required>
<option value="">Choose one</option>
{options}
</select><p class="error-text">Please choose an enquiry type.</p></div>
<div class="field"><label for="contact-subject">Subject *</label>
<input type="text" id="contact-subject" name="subject" required>
<p class="error-text">Please add a subject.</p></div>
<div class="field"><label for="contact-message">Message *</label>
<textarea id="contact-message" name="message" required placeholder="Write your message&hellip;"></textarea>
<p class="error-text">Please write your message.</p></div>
<button class="btn" type="submit" style="width:100%">Send Message</button>
<p class="hint" style="color:var(--muted);font-size:.88rem;margin-top:12px">Test mode: saved on this
device only. Email is not connected yet.</p>
</form>
</div>
</div></section>
"""


def privacy_body():
    return """
""" + page_hero("Legal", "Privacy Policy",
  "How WryteSpark Academy handles your information. Draft for review before launch.") + """
<section class="section"><div class="wrap narrow prose">
<div class="notice test"><strong>Draft:</strong> this page is a working draft. It should receive
appropriate legal review and be approved by the Academy before the website launches.</div>
<h2>What we collect</h2>
<p>When you register for a program or contact us, we collect the details you provide: your name, email
address, phone/WhatsApp number, location, participant category, program choice and the reason you give
for joining.</p>
<h2>Why we collect it</h2>
<p>We use your information to manage your registration, communicate program details, respond to
enquiries and improve our learning experiences. We do not sell your personal information.</p>
<h2>Consent</h2>
<p>Registration requires your consent to store and use your details for the purposes above. You may
withdraw consent by contacting the Academy, subject to any records we must keep by law.</p>
<h2>Sharing</h2>
<p>Your information is shared only with authorised Academy administrators and, where necessary, service
providers who help us run programs (for example email or payment providers once connected), under
appropriate safeguards.</p>
<h2>Security</h2>
<p>The live website will use HTTPS, protected administrative access and responsible data handling.
Participant records are accessible only to authorised administrators.</p>
<h2>Your rights</h2>
<p>You may request access to, correction of, or deletion of your personal information by contacting the
Academy through the <a href="contact.html">Contact page</a>.</p>
<h2>Test version note</h2>
<p>In this test version, form submissions are stored only in your own browser on your device. Nothing
is sent to the Academy or any third party.</p>
</div></section>
"""


def terms_body():
    return """
""" + page_hero("Legal", "Terms of Use",
  "The terms for using the WryteSpark Academy website. Draft for review before launch.") + """
<section class="section"><div class="wrap narrow prose">
<div class="notice test"><strong>Draft:</strong> this page is a working draft. Registration terms,
refund/cancellation policy and certificate policy will be added only after the Academy confirms them,
and the page should receive appropriate legal review before launch.</div>
<h2>About this website</h2>
<p>This website presents WryteSpark Academy, its programs, community, events and resources. Content is
provided for information and learning.</p>
<h2>Programs and registration</h2>
<p>Program details &mdash; including curriculum, schedule, format and any fee &mdash; are confirmed on
each program page before registration opens. Registering your interest does not guarantee a place in a
program.</p>
<h2>Payments</h2>
<p>Where a program is paid, the confirmed fee and payment instructions will be provided through
official Academy channels. Do not make payments to unverified accounts or individuals.</p>
<h2>Community conduct</h2>
<p>Members of Spark Trybe are expected to follow the community guidelines published on the
<a href="spark-trybe.html">Spark Trybe page</a>. The Academy may remove members who repeatedly violate them.</p>
<h2>Content</h2>
<p>Articles and resources on this website belong to WryteSpark Academy or their credited authors.
You may share links to them; please do not republish full content without permission.</p>
<h2>Changes</h2>
<p>These terms may be updated as the Academy grows. The version published on this page applies.</p>
</div></section>
"""


def admin_body():
    return """
""" + page_hero("Admin", "Admin Dashboard (Test Mode)",
  "Preview how registrations, messages and content will be managed.") + """
<section class="section"><div class="wrap" id="admin-root">
<div class="notice test"><strong>Test mode &mdash; on this device only.</strong> This dashboard reads
submissions saved in this browser. There is no login and no server yet: real admin access, email
notifications and payments need a backend/CMS, which is a launch decision for the Academy. Do not store
real participant data here.</div>

<div class="admin-stats">
<div class="stat"><span class="num" id="stat-regs">0</span><span class="lbl">Registrations</span></div>
<div class="stat"><span class="num" id="stat-msgs">0</span><span class="lbl">Messages</span></div>
<div class="stat"><span class="num" id="stat-custom">0</span><span class="lbl">Added content</span></div>
<div class="stat"><span class="num" id="stat-reg-state">Open</span><span class="lbl">Registration</span></div>
</div>

<h2>Registrations</h2>
<div class="admin-tools">
<button type="button" class="btn small" id="export-csv">Export registrations (CSV)</button>
<button type="button" class="btn small secondary" id="toggle-registration">Close registration</button>
<button type="button" class="btn small danger" id="clear-test-data">Clear all test data</button>
</div>
<div class="table-wrap"><table>
<thead><tr><th>Participant</th><th>Program</th><th>Category</th><th>Payment status</th><th>Submitted</th><th></th></tr></thead>
<tbody id="reg-table-body"></tbody>
</table></div>

<h2 style="margin-top:36px">Contact messages</h2>
<ul class="record-list" id="msg-list"></ul>

<h2 style="margin-top:36px">Community link</h2>
<div class="form-card" style="margin-bottom:34px">
<div class="notice success" id="community-link-saved" style="display:none" role="status">Community link saved on this device. The Join Spark Trybe button now opens it.</div>
<div class="field"><label for="community-link-input">Spark Trybe invitation link</label>
<input type="url" id="community-link-input" placeholder="Paste the approved community link here">
<p class="hint">Placeholder until the Academy confirms the official link. In the live site this is edited in the CMS without rebuilding the page.</p></div>
<button type="button" class="btn small" id="save-community-link">Save community link</button>
</div>

<h2>Content you added (test CMS)</h2>
<ul class="record-list" id="custom-list"></ul>

<div class="grid cols-3" style="margin-top:26px">
<div class="form-card">
<h3>Add a program</h3>
<div class="notice success" id="add-program-done" style="display:none" role="status">Program added. See it on the Programs page.</div>
<form id="add-program-form" data-validate novalidate>
<div class="field"><label for="ap-title">Program title *</label>
<input type="text" id="ap-title" name="title" required><p class="error-text">Please add a title.</p></div>
<div class="field"><label for="ap-category">Category *</label>
<select id="ap-category" name="category" required><option value="">Choose</option>
<option>Think</option><option>Write</option><option>Connect</option><option>General</option></select>
<p class="error-text">Please choose a category.</p></div>
<div class="field"><label for="ap-desc">Short description *</label>
<textarea id="ap-desc" name="description" required></textarea><p class="error-text">Please add a description.</p></div>
<button class="btn small" type="submit">Add program</button>
</form></div>

<div class="form-card">
<h3>Add an event</h3>
<div class="notice success" id="add-event-done" style="display:none" role="status">Event added. See it on the Events page.</div>
<form id="add-event-form" data-validate novalidate>
<div class="field"><label for="ae-title">Event title *</label>
<input type="text" id="ae-title" name="title" required><p class="error-text">Please add a title.</p></div>
<div class="field"><label for="ae-category">Category *</label>
<select id="ae-category" name="category" required><option value="">Choose</option>
<option>Webinar</option><option>Panel Discussion</option><option>Workshop</option>
<option>Masterclass</option><option>Writing Challenge</option>
<option>Community Conversation</option><option>Training Session</option>
<option>Special Learning Event</option></select>
<p class="error-text">Please choose a category.</p></div>
<div class="field"><label for="ae-when">Date / time / venue</label>
<input type="text" id="ae-when" name="when" placeholder="e.g. To be announced"></div>
<div class="field"><label for="ae-desc">Description *</label>
<textarea id="ae-desc" name="description" required></textarea><p class="error-text">Please add a description.</p></div>
<button class="btn small" type="submit">Add event</button>
</form></div>

<div class="form-card">
<h3>Publish an article</h3>
<div class="notice success" id="add-article-done" style="display:none" role="status">Article added. See it on the Blog page.</div>
<form id="add-article-form" data-validate novalidate>
<div class="field"><label for="aa-title">Article title *</label>
<input type="text" id="aa-title" name="title" required><p class="error-text">Please add a title.</p></div>
<div class="field"><label for="aa-category">Category *</label>
<select id="aa-category" name="category" required><option value="">Choose</option>
<option>Writing Friday</option><option>Writing and Communication</option>
<option>Personal Development</option><option>Critical Thinking</option>
<option>Leadership and Influence</option><option>Creativity and Innovation</option>
<option>Self-Discovery</option><option>Community Stories</option>
<option>Educational Resources</option></select>
<p class="error-text">Please choose a category.</p></div>
<div class="field"><label for="aa-excerpt">Short excerpt *</label>
<textarea id="aa-excerpt" name="excerpt" required></textarea><p class="error-text">Please add an excerpt.</p></div>
<div class="field"><label for="aa-body">Article text *</label>
<textarea id="aa-body" name="body" required placeholder="Separate paragraphs with a blank line."></textarea>
<p class="error-text">Please add the article text.</p></div>
<button class="btn small" type="submit">Publish article</button>
</form></div>
</div>

<div class="notice info" style="margin-top:26px"><strong>What the live version adds:</strong> secure
admin login with roles, a real participant database, automatic email confirmations, payment tracking,
backups and analytics. Those need hosting/backend, email service and payment provider decisions &mdash;
see README.md.</div>
</div></section>
"""


ORG_LD = {
    "@context": "https://schema.org",
    "@type": "EducationalOrganization",
    "name": SITE,
    "slogan": TAGLINE,
    "description": "A growth-oriented learning organization that uses writing, critical thinking and "
                   "effective communication as foundations for self-discovery, personal development, "
                   "professional growth, leadership and innovation.",
}

PAGES = [
    ("index", "WryteSpark Academy | Think. Write. Connect.",
     "WryteSpark Academy helps individuals think critically, write intentionally and communicate with "
     "confidence. Explore programs, Spark Trybe community and Writing Friday.",
     home_body, "index", ORG_LD),
    ("about", "About Us | WryteSpark Academy",
     "WryteSpark Academy is a growth-oriented learning organization built on writing, critical thinking "
     "and communication. Our vision, mission and core values.",
     about_body, "about", ORG_LD),
    ("founder", "Meet the Founder | WryteSpark Academy",
     "Meet the founder of WryteSpark Academy. Founder story and photograph coming soon.",
     founder_body, "", ORG_LD),
    ("programs", "Our Programs | WryteSpark Academy",
     "Think, Write and Connect learning pathways at WryteSpark Academy. Register your interest in "
     "programs for critical thinking, writing, communication and leadership.",
     programs_body, "programs", ORG_LD),
    ("spark-trybe", "Spark Trybe Community | WryteSpark Academy",
     "Spark Trybe is the WryteSpark Academy community for writers and thinkers: challenges, "
     "conversations, Writing Friday and the Spark Tribe Challenge.",
     spark_body, "spark-trybe", ORG_LD),
    ("events", "Events | WryteSpark Academy",
     "Webinars, workshops, masterclasses, panel discussions and writing challenges at WryteSpark Academy.",
     events_body, "events", ORG_LD),
    ("blog", "Blog & Resources — Writing Friday | WryteSpark Academy",
     "Writing Friday: practical articles on writing, critical thinking, communication and intentional growth.",
     blog_body, "blog", ORG_LD),
    ("impact", "Testimonials & Impact | WryteSpark Academy",
     "Growth you can see. Impact you can feel. Verified testimonials, stories and impact from "
     "WryteSpark Academy programs and the Spark Trybe community.",
     impact_body, "", ORG_LD),
    ("contact", "Contact Us | WryteSpark Academy",
     "Contact WryteSpark Academy for general enquiries, class support, partnerships and speaking or "
     "training invitations.",
     contact_body, "contact", ORG_LD),
    ("register", "Register for a Program | WryteSpark Academy",
     "Register your interest in WryteSpark Academy Think, Write and Connect programs and the Spark Trybe community.",
     register_body, "", ORG_LD),
    ("privacy", "Privacy Policy | WryteSpark Academy",
     "How WryteSpark Academy collects, uses and protects your information.",
     privacy_body, "", ORG_LD),
    ("terms", "Terms of Use | WryteSpark Academy",
     "Terms for using the WryteSpark Academy website, programs and community.",
     terms_body, "", ORG_LD),
    ("admin", "Admin Dashboard (Test Mode) | WryteSpark Academy",
     "Test-mode admin dashboard for WryteSpark Academy registrations, messages and content.",
     admin_body, "", None),
]

for _a in ARTICLES:
    PAGES.append((
        _a["slug"], f"{_a['title']} | Writing Friday",
        _a["excerpt"], (lambda a: lambda: article_body(a))(_a), "blog",
        {"@context": "https://schema.org", "@type": "Article", "headline": _a["title"],
         "description": _a["excerpt"], "author": {"@type": "Organization", "name": SITE},
         "publisher": {"@type": "Organization", "name": SITE}},
    ))

FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E"
           "%3Crect width='64' height='64' rx='14' fill='%230a2a5c'/%3E"
           "%3Cpath d='M32 8 L38 26 L56 32 L38 38 L32 56 L26 38 L8 32 L26 26 Z' fill='%23f26d1d'/%3E%3C/svg%3E")


def head(title, desc, ld=None, inline_css=False, noindex=False):
    style = f"<style>{css_text(embed_fonts=True)}</style>" if inline_css else '<link rel="stylesheet" href="styles.css?v=5">'
    robots = '<meta name="robots" content="noindex,nofollow">' if noindex else '<meta name="robots" content="index,follow">'
    ld_tag = ""
    if ld:
        ld_tag = '<script type="application/ld+json">' + json.dumps(ld) + "</script>"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc, quote=True)}">
{robots}
<meta name="theme-color" content="#0a2a5c">
<link rel="icon" href="{FAVICON}">
<meta property="og:site_name" content="WryteSpark Academy">
<meta property="og:type" content="website">
<meta property="og:title" content="{html.escape(title, quote=True)}">
<meta property="og:description" content="{html.escape(desc, quote=True)}">
<meta name="twitter:card" content="summary">
<meta name="twitter:title" content="{html.escape(title, quote=True)}">
<meta name="twitter:description" content="{html.escape(desc, quote=True)}">
{ld_tag}
{style}
</head>"""


def render_static(slug, title, desc, body_fn, active, ld):
    return (head(title, desc, ld, noindex=(slug == "admin"))
            + "\n<body>\n" + header(active)
            + '\n<main id="main">\n' + body_fn() + "\n</main>\n"
            + footer()
            + '\n<script src="app.js?v=5" defer></script>\n</body>\n</html>\n')


LINK_RE = re.compile(r'href="([a-z0-9-]+)\.html(?:#([a-z0-9-]+))?"')


def preview_links(markup):
    def repl(m):
        slug, anchor = m.group(1), m.group(2)
        route = "home" if slug == "index" else slug
        extra = f' data-scrollto="{anchor}"' if anchor else ""
        return f'href="#/{route}"{extra}'
    return LINK_RE.sub(repl, markup)


PLACEHOLDER = "data:image/gif;base64,R0lGODlhAQABAAAAACw="


def embed_images(markup):
    # Each photo is embedded once (image_data_script); JS assigns by data-img.
    return re.sub(r'src="images/[a-z-]+\.jpg"', f'src="{PLACEHOLDER}"', markup)


def image_data_script():
    data = {name: "data:image/jpeg;base64," + base64.b64encode(
        (ROOT / "images" / f"{name}.jpg").read_bytes()).decode() for name in IMAGES}
    return "<script>window.__WS_IMGS=" + json.dumps(data) + ";</script>"


def render_preview():
    sections = []
    for slug, title, desc, body_fn, active, ld in PAGES:
        route = "home" if slug == "index" else slug
        body = embed_images(preview_links(body_fn()))
        sections.append(
            f'<section class="page" data-route="{route}" data-title="{html.escape(title, quote=True)}" '
            f'aria-label="{html.escape(title, quote=True)}">{body}</section>')
    return (head("WryteSpark Academy — Test Preview | Think. Write. Connect.",
                 "Test preview of the WryteSpark Academy website. Tap through every page before launch.",
                 ORG_LD, inline_css=True, noindex=True)
            + '\n<body>\n<div id="main-content" tabindex="-1"></div>\n'
            + header("", preview=True)
            + "\n<main>\n" + "\n".join(sections) + "\n</main>\n"
            + footer(preview=True)
            + "\n" + image_data_script() + "\n<script>" + JS + "</script>\n</body>\n</html>\n")



# --- GitHub export -----------------------------------------------------------
# Text-only copy of the site for a snapshot push that cannot carry binary
# files: Montserrat is inlined into styles.css and every photo is inlined
# into the HTML as a base64 data URI, so no page references images/ or
# fonts/. preview.html is omitted (index.html is the site). Regenerated on
# every `python3 build.py` run from the original folder (with images/ and
# fonts/ present); do not edit github-export/ by hand.

def image_data_uri(name):
    return "data:image/jpeg;base64," + base64.b64encode(
        (ROOT / "images" / f"{name}.jpg").read_bytes()).decode()


def inline_image_refs(markup):
    return re.sub(r'src="images/([a-z-]+)\.jpg"',
                  lambda m: f'src="{image_data_uri(m.group(1))}"', markup)


EXPORT_README = """# WryteSpark Academy — Website (founder review version)

**Think. Write. Connect.**

The WryteSpark Academy website, prepared for the founder to review through a
GitHub Pages link. This repository (name: `wrytespark`) holds a **text-only
export**: the Montserrat font and the photos are inlined as data URIs inside
`styles.css` and the HTML pages, so the site works standalone on GitHub
Pages with no separate binary files. `index.html` is the homepage;
`preview.html` is not included because it only duplicates the site in one
test file.

> Spelling note: the Academy brief uses **WryteSpark Academy** and
> **Spark Trybe** (signature: **Spark Tribe Challenge**), so the site uses
> those spellings everywhere. Confirm the official spelling across all
> Academy channels before launch.

## How to view

Open the GitHub Pages link for this repository
(Settings > Pages > deploy from branch, root folder, if it is not on yet).
Tap through: Home, About, Programs, Spark Trybe, Events, Blog (search +
filter work), the three Writing Friday articles, Testimonials & Impact,
Contact, Register, Privacy, Terms, and Admin (footer link).

## What's real vs test-mode

**Real now:** all public pages and copy from the brief, Think/Write/Connect
program pathways, Spark Trybe + Spark Tribe Challenge + Writing Friday,
Testimonials & Impact (verified-only placeholders), three original articles
with search/filter across the nine blog categories, form validation,
registration open/closed toggle, CSV export, add program/event/article
workflow.

**Test-mode only (on-device, localStorage):** form submissions, the admin
dashboard, the community link and added content are saved only in the
browser on that device. There is **no login, no server, no email and no
payment** yet — the pages say so plainly. Real admin access needs a
backend/CMS; email confirmations need an email service; paid programs need
a payment provider.

**Deliberately not invented:** testimonials, participant numbers, fees,
dates/schedules, facilitator names, founder story/photo, official
email/social/WhatsApp links, refund/certificate policies. Where the brief
had no confirmed content, the site shows honest "coming soon / to be
confirmed" states.

## Still needed before launch (placeholders)

1. Official spelling confirmation (WryteSpark / Spark Trybe, all channels).
2. Logo (a simple spark mark is the placeholder) and final colours/type.
3. Founder story, biography and approved photo for the About page.
4. Launch programs: titles, curriculum, level, format, schedule/duration,
   fees, facilitators, registration deadlines, free vs paid.
5. Official contact details (email, WhatsApp, LinkedIn, Instagram,
   Facebook — shown as "To be provided") and the Spark Trybe community link.
6. Domain name (then update `sitemap.xml` / `robots.txt` placeholders).
7. Payment provider + refund/cancellation/certificate policies.
8. Email service for registration confirmations and notifications.
9. Backend/CMS hosting for real admin login and the participant database,
   and who manages registrations, content, enquiries and payments.
10. Approved testimonials, success stories, event photos and verified
    impact figures (genuine and verified only, with permission).
11. Legal review of the Privacy Policy / Terms drafts.
12. Launch year / participant target year confirmation.
13. Resource Centre downloads (guides, templates, prompts, worksheets,
    books, frameworks) — download buttons stay "coming soon" until then.
14. Approved past-event materials for the Events archive.

Photos are **stock placeholders** (free-licence Pexels/Unsplash) until
authentic, approved Academy photographs are supplied; people pictured are
not Academy participants or the founder. Montserrat is used under the SIL
Open Font License 1.1.

## Rebuilding

This export is generated — do not edit it by hand. In the original project
folder (the one containing `images/` and `fonts/` alongside `build.py`):

```sh
python3 build.py
```

That rebuilds the multi-page site, `preview.html`, and this text-only
`github-export/` folder from the shared templates in `build.py`. Push the
contents of `github-export/` to this repository to update the Pages site.
"""


def build_github_export():
    export = ROOT / "github-export"
    export.mkdir(exist_ok=True)
    for old in export.iterdir():  # clear stale files from previous exports
        if old.is_file():
            old.unlink()
    for slug, title, desc, body_fn, active, ld in PAGES:
        page = inline_image_refs(render_static(slug, title, desc, body_fn, active, ld))
        (export / f"{slug}.html").write_text(page, encoding="utf-8")
    (export / "styles.css").write_text(
        css_text(embed_fonts=True).strip() + "\n", encoding="utf-8")
    # Admin-added articles fall back to the desk photo; inline it too.
    app_js = JS.replace('"images/desk.jpg"', json.dumps(image_data_uri("desk")))
    (export / "app.js").write_text(app_js.strip() + "\n", encoding="utf-8")
    for name in ("sitemap.xml", "robots.txt"):
        (export / name).write_text((ROOT / name).read_text(encoding="utf-8"),
                                   encoding="utf-8")
    (export / ".nojekyll").write_text("", encoding="utf-8")
    (export / "README.md").write_text(EXPORT_README, encoding="utf-8")
    (export / "build.py").write_text(
        Path(__file__).read_text(encoding="utf-8"), encoding="utf-8")
    total = sum(p.stat().st_size for p in export.iterdir() if p.is_file())
    return total



README = """# WryteSpark Academy — Website (founder review version)

**Think. Write. Connect.**

The WryteSpark Academy website, built from the Academy's content brief.
This is the version prepared for the founder to review through a GitHub Pages link.
Ibrahim approves the test version first, then it is pushed to GitHub for founder review —
it is not the final public launch yet.

> Spelling note: Ibrahim's brief uses **WryteSpark Academy** and **Spark Trybe** (with the signature
> **Spark Tribe Challenge**), so the site uses those spellings everywhere. The uploaded Word document
> used the "Write" spelling / "Spark Tribe". Confirm the official spelling across all Academy channels before launch.

## How to review

1. Open **`preview.html`** on your phone. It is one self-contained file — no internet needed.
2. Tap through everything: Home, About, Programs, Spark Trybe, Events, Blog (search + filter work),
   the three Writing Friday articles, Testimonials & Impact, Contact, Register, Privacy, Terms.
3. Try the **Register** form and **Contact** form — submit a test entry. You should see the
   confirmation message. (Test mode: saved on your device only, no email is sent.)
4. Open the **Admin** page (in the preview, go to the `#/admin` route; in the multi-page site,
   `admin.html`). Your test registration/message should appear there. Try:
   - Export registrations (CSV)
   - Delete a record
   - Close/open registration, then check the Register page
   - Save a community link, then check the Join Spark Trybe button
   - Add a program / event / article, then find it on the Programs / Events / Blog pages

## What's in this folder

| File | What it is |
|---|---|
| `preview.html` | **The test version** — whole site in one file, hash routing |
| `index.html` … `admin.html` | Multi-page static site, ready for GitHub Pages (founder review link) |
| `article-*.html` | Three original Writing Friday starter articles |
| `styles.css`, `app.js` | Shared design + behaviour (no frameworks, works offline) |
| `fonts/` | Montserrat variable font (400–800, latin + latin-ext) + OFL licence; embedded in `preview.html` |
| `images/` | Stock placeholder photos (see credits below); embedded in `preview.html` |
| `sitemap.xml`, `robots.txt` | SEO basics (replace the placeholder domain before launch) |
| `build.py` | Zero-dependency generator: `python3 build.py` rebuilds everything from shared templates |
| `github-export/` | **Text-only copy for GitHub** — font + photos inlined as data URIs, no binary files; push this folder's contents to the `wrytespark` repository |

## GitHub Pages (founder review link)

Push the contents of **`github-export/`** to the `wrytespark` repository and enable GitHub Pages
(Settings > Pages > deploy from branch, root folder). The export is text-only (Montserrat and
the photos are inlined as data URIs), so it can go up through a text snapshot push, and
`index.html` at its root works from a project subpath like `username.github.io/wrytespark/`
as well as a custom domain. A `.nojekyll` file is included so GitHub serves the files exactly
as they are. `preview.html` is left out of the export; it only duplicates the site as one
test file. Re-run `python3 build.py` here to regenerate the export after any change.

## What's real vs test-mode

**Real now:** all public pages and copy from the brief, Think/Write/Connect program pathways,
Spark Trybe + Spark Tribe Challenge + Writing Friday, a Testimonials & Impact page (verified-only
placeholders), three original articles with search/filter across the nine blog categories,
form validation, registration open/closed toggle, CSV export, add program/event/article workflow.

**Test-mode only (on-device, localStorage):** form submissions, admin dashboard, community link,
added content. There is **no login, no server, no email, no payment** yet — the UI says so plainly.
Real admin access needs a backend/CMS; email confirmations need an email service; paid programs need a
payment provider. Those are launch decisions (below), not things to fake.

**Deliberately not invented:** testimonials, participant numbers, fees, dates/schedules, facilitator
names, founder story/photo, official email/social/WhatsApp links, refund/certificate policies.
Where the brief had no confirmed content, the site shows honest "coming soon / to be confirmed" states.

## Decisions Ibrahim / the Academy must supply before launch

1. **Official spelling** — WryteSpark vs the "Write" spelling; Spark Trybe vs Spark Tribe (all channels).
2. **Logo** (a simple spark mark is used as a placeholder) and final brand colours/typography.
3. **Founder story, biography and approved photo** for the About page.
4. **Launch programs** — titles, curriculum, level, format, schedule/duration, fees, facilitators,
   registration deadlines, free vs paid.
5. **Official contact details** — email, WhatsApp, LinkedIn, Instagram, Facebook (shown as
   "To be provided" on the Contact page) and the WhatsApp/Spark Trybe community link.
6. **Domain name** (then update `sitemap.xml`, `robots.txt` and add canonical/OG URLs).
7. **Payment provider** for paid programs + refund/cancellation/certificate policies.
8. **Email service** for registration confirmations and notifications.
9. **Backend/CMS hosting** for real admin login, participant database, backups and analytics —
   and who manages registrations, content, enquiries and payments after launch.
10. **Approved testimonials, success stories, event photos and verified impact figures** for the
    Testimonials & Impact page (genuine and verified only, with permission for names/photos/work).
11. **Legal review** of Privacy Policy / Terms drafts.
12. **Launch year / participant target year** confirmation (the brief flagged this as unsettled).
13. **Resource Centre downloads** — writing guides, templates, journaling prompts, worksheets,
    recommended books and frameworks to upload (download buttons stay "coming soon" until then).
14. **Founder story/profile** for About (placeholder shown) and approved past-event materials
    (highlights, photos, summaries, recordings, feedback, takeaways) for the Events archive.

## Image credits (stock placeholders)

Photos are **stock placeholders** until Ibrahim supplies authentic, approved Academy photographs.
People pictured are **not** Academy participants or the founder. Replace them before launch.
Free-licence stock (Pexels / Unsplash licences — free to use, attribution not required but recorded here):

| File | Subject | Source |
|---|---|---|
| `images/hero.jpg` | Students learning together | Pexels photo 10614241 — https://images.pexels.com/photos/10614241/pexels-photo-10614241.jpeg (found via https://jivoice.com/cultivating-critical-thinking-7-ultimate-strategies-to-empower/) |
| `images/about.jpg` | Woman writing in a notebook | Pavel Danilyuk on Pexels (photo 7120916) — https://wpmedia.heragenda.com/2026/01/04133621/pexels-pavel-danilyuk-7120916-scaled.jpg |
| `images/think.jpg` | Journaling close-up | Marcos Paulo Prado on Unsplash — https://community.thriveglobal.com/wp-content/uploads/2020/08/marcos-paulo-prado-tcyW6Im5Uug-unsplash.jpg |
| `images/write.jpg` | Woman writing in a notebook | Mikhail Nilov on Pexels (photo 9159405) — https://www.abcoffrance.com/wp-content/uploads/2026/05/pexels-mikhail-nilov-9159405.jpg |
| `images/connect.jpg` | Young professionals collaborating | Monstera on Pexels (photo 9490623) — https://www.aua.ac.ke/wp-content/uploads/2021/10/pexels-monstera-9490623-scaled.jpg |
| `images/community.jpg` | Community workshop gathering | Matheus Bertelli on Pexels (photo 3856027) — https://www.eastliberty.org/wp-content/uploads/2021/10/pexels-matheus-bertelli-3856027-1000x1000.jpg |
| `images/events.jpg` | Speaker and audience | Pexels photo 2608517 — https://images.pexels.com/photos/2608517/pexels-photo-2608517.jpeg |
| `images/desk.jpg` | Writer's desk | Pexels photo 5827785 — https://images.pexels.com/photos/5827785/pexels-photo-5827785.jpeg |
| `images/reading.jpg` | Reading and writing | Vlada Karpovich on Pexels (photo 4050344) — https://therebelchick.com/wp-content/uploads/2023/03/pexels-vlada-karpovich-4050344-scaled.webp |

Images were resized/compressed for the web (max ~1000px wide, ~20–95 KB each).

## After approval

Only when Ibrahim approves: push the multi-page site to GitHub (GitHub Pages can host it as-is),
connect the domain, then connect backend/email/payment in that order.
"""


def main():
    for slug, title, desc, body_fn, active, ld in PAGES:
        (ROOT / f"{slug}.html").write_text(
            render_static(slug, title, desc, body_fn, active, ld), encoding="utf-8")
    (ROOT / "styles.css").write_text(css_text().strip() + "\n", encoding="utf-8")
    (ROOT / "app.js").write_text(JS.strip() + "\n", encoding="utf-8")
    (ROOT / "preview.html").write_text(render_preview(), encoding="utf-8")

    urls = "\n".join(
        f"  <url><loc>https://YOUR-DOMAIN.example/{'' if slug == 'index' else slug + '.html'}</loc></url>"
        for slug, *_ in PAGES if slug != "admin")
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        "<!-- Replace YOUR-DOMAIN.example with the confirmed Academy domain before launch. -->\n"
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + urls + "\n</urlset>\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(
        "User-agent: *\nAllow: /\nDisallow: /admin.html\n\n"
        "# Replace with the confirmed domain before launch:\n"
        "# Sitemap: https://YOUR-DOMAIN.example/sitemap.xml\n", encoding="utf-8")
    (ROOT / "README.md").write_text(README, encoding="utf-8")
    (ROOT / ".nojekyll").write_text("", encoding="utf-8")  # GitHub Pages: serve files as-is
    export_bytes = build_github_export()
    preview_kb = (ROOT / "preview.html").stat().st_size / 1024
    print(f"Built {len(PAGES)} pages + preview.html ({preview_kb:.0f} KB) in {ROOT}")
    print(f"GitHub export: github-export/ ({export_bytes / 1024 / 1024:.2f} MiB, text-only)")


if __name__ == "__main__":
    main()
