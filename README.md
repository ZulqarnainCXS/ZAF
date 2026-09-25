# ZAF Academy website

Twenty-one static HTML pages, retaining the original cream and green design.
Twenty new articles each contain at least 500 words, counted from their article paragraphs only.
The current generated counts are in content/word-counts.json.

## Sections

Programmes, IGCSE, O Level, A Level, courses, mathematics, physics, chemistry,
biology, English, tuition, online tuition, hybrid learning, admissions, about,
blog and four study articles, plus the original homepage.

Subject pages are enquiry guides. Exact subject availability, syllabus coverage,
fees, faculty, schedules and the physical teaching location need academy confirmation.

## Update the site

Edit content/pages.json for article content. Edit content/home-template.txt for the
homepage and its original design. Shared layout additions are in build.py.
Run python build.py from this directory to regenerate the HTML, CSS, JavaScript,
sitemap and word-count report. No third-party build packages are required.

## Preview

Run python -m http.server 8080 and open http://localhost:8080.

## Publish

In repository Settings → Pages select Deploy from a branch, main, / (root), Save.
The site URL is https://zulqarnaincxs.github.io/ZAF/.
If Pages already uses main, the new commit will trigger its normal deployment.

## Enquiries

WhatsApp: +92 333 9199236. The homepage and admissions forms prepare a WhatsApp
message. Visitors review and send it inside WhatsApp. No form data is stored by
this website. The site does not provide account registration or online payment.

## Verification

Article length, HTML links and fragments, heading and ID checks, menu behaviour,
and WhatsApp message preparation are checked during this update.
Visual browser verification was unavailable because the browser binary download failed.
