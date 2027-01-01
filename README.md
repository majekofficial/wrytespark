# WryteSpark Academy — Website (founder review version)

**Think. Write. Connect.**

The WryteSpark Academy website, live on Netlify (main link https://wrytespark.netlify.app), code stored on GitHub. This repository (name: `wrytespark`) holds a **text-only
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
Contact, Register, Privacy and Terms.

## What's real now

**Real now:** all public pages and copy from the brief, Think/Write/Connect
program pathways, Spark Trybe + Spark Tribe Challenge + Writing Friday,
Testimonials & Impact (verified-only placeholders), three original articles
with search/filter across the nine blog categories, and form validation.
Contact + Registration submit through **Netlify Forms** on the main link
(https://wrytespark.netlify.app); submissions appear in the Netlify
dashboard and can notify wrytesparkacademy@gmail.com. On GitHub Pages /
local preview the forms cannot submit and show the brand email instead.
No payment is taken on the site yet.

**Deliberately not invented:** testimonials, participant numbers, fees,
dates/schedules, facilitator names, founder story/photo, official social/WhatsApp links, refund/certificate policies. Where the brief
had no confirmed content, the site shows honest "coming soon / to be
confirmed" states.

## Still needed before launch (placeholders)

1. Official spelling confirmation (WryteSpark / Spark Trybe, all channels).
2. Logo (a simple spark mark is the placeholder) and final colours/type.
3. Founder story, biography and approved photo for the About page.
4. Launch programs: titles, curriculum, level, format, schedule/duration,
   fees, facilitators, registration deadlines, free vs paid.
5. Official WhatsApp, LinkedIn, Instagram and Facebook links (shown as
   "Coming soon"; brand email wrytesparkacademy@gmail.com is live) and the
   Spark Trybe community link.
6. Domain name (then update `sitemap.xml` / `robots.txt` placeholders).
7. Payment provider + refund/cancellation/certificate policies.
8. Enable Netlify form email notifications to wrytesparkacademy@gmail.com.
9. Who manages Netlify form submissions, content, enquiries and payments.
10. Approved testimonials, success stories, event photos and verified
    impact figures (genuine and verified only, with permission).
11. Legal review of the Privacy Policy / Terms drafts.
12. Launch year / participant target year confirmation.
13. Resource Centre downloads (guides, templates, prompts, worksheets,
    books, frameworks) — labelled "Coming soon" until then.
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
