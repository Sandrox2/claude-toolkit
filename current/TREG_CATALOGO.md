# Catalogo treg completo | Created: 2026-10-28 | Generato: 2026-12-18 | Owner: Alessandro Napoli

> **Cos'è.** Indice generato di tutto il catalogo treg: 121 piattaforme, 1303 funzioni. Per ogni funzione lo strumento da chiamare (quello instradato `treg.*` se c'è, se no il più economico) e il prezzo a listino. **Non si legge tutto: si cerca** (`grep -i linkedin`, `grep -i email`). La scelta ragionata per Lemons, con le prove, è in `TREG.md` §2: si parte da lì. ★ = piattaforme che usiamo.
> Prima di chiamare: `catalog_get <id>` per parametri e prezzo vero (quelli instradati fanno pagare anche i fornitori che mancano). Rigenerare con `python3 ~/ceo-vault/_system/tools/treg_catalogo.py` se il file ha più di 30 giorni o un id non risponde.

## ★ Open web & SEO data (`web`, SEO/AEO)

- `web.agent.run` — Run an asynchronous browser agent toward a goal → `tinyfish.web.agent.run` $8/step
- `web.anchors.list` — List the anchor texts used → `treg.web.anchors.list` $0.000179 (+6 altri)
- `web.answer` — Answer a question from live web research, with cited sources → `crawl4ai.web.answer` $0.00215 (+7 altri)
- `web.answer.research` — Research a question across multiple web sources → `you.web.research` $0.05 (+2 altri)
- `web.backlinks.competitors` — Find domains with overlapping backlinks → `dataforseo.web.backlinks.competitors` $0.024 (+1 altri)
- `web.backlinks.intersect` — Find link gaps across several targets → `moz.web.backlinks.intersect` $0.033335/quota_row
- `web.backlinks.list` — List individual backlinks to a target → `treg.web.backlinks.list` $0.000179 (+6 altri)
- `web.backlinks.status` — Check if specific sites link to a target → `moz.web.backlinks.status` $0.013334/quota_row
- `web.backlinks.summary` — Backlink profile of a domain or URL → `treg.web.backlinks.summary` $0.013334 (+6 altri)
- `web.crawl` — Crawl a website and extract its pages → `treg.web.crawl` $0.00038 (+9 altri)
- `web.domain.disposable` — Is a domain disposable or a free webmail host → `tomba.web.domain.disposable` gratis
- `web.extract` — Extract clean content from web pages → `treg.web.extract` $0.00038 (+21 altri)
- `web.extract.advanced` — Fetch rendered web content with browser controls → `litescrape.web.fetch.post` $0.00015
- `web.extract.batch` — Scrape a bounded list of web pages → `crawl4ai.web.extract.batch` $0.0095 (+1 altri)
- `web.extract.structured` — Extract typed JSON from one web page → `treg.web.extract.structured` $0.00176 (+3 altri)
- `web.feed.read` — Any RSS or Atom feed → `crawl4ai.web.feed.read` $0.00015
- `web.global.top_domains` — Most-linked domains on the web (index-wide) → `moz.web.global.top_domains` $0.006667/quota_row
- `web.global.top_pages` — Most-linked pages on the web (index-wide) → `moz.web.global.top_pages` $0.006667/quota_row
- `web.index.metadata` — Link index id & freshness → `moz.web.index.metadata` $0.006667/quota_row
- `web.linking_domains.list` — List the referring domains → `seranking.web.linking_domains.list` $0.000179/domain (+5 altri)
- `web.map` — Discover the URLs on a website → `treg.web.map` $0.00095 (+8 altri)
- `web.monitor.activity` — A web-page monitor's checks and changes → `scrapegraphai.web.monitor.activity` gratis (+1 altri)
- `web.monitor.budget.add` — Add budget for page monitors that run after the call → `crawl4ai.watch.budget.add` $0.001/credit
- `web.monitor.budget.get` — Read the budget left for page monitors → `crawl4ai.watch.budget.get` gratis
- `web.monitor.changes` — Read new changes from page monitors → `crawl4ai.watch.changes` gratis
- `web.monitor.create` — Start a scheduled web-page change monitor → `crawl4ai.watch.create` gratis (+1 altri)
- `web.monitor.delete` — Delete a web-page change monitor → `scrapegraphai.web.monitor.delete` gratis (+1 altri)
- `web.monitor.get` — Read one web-page change monitor → `scrapegraphai.web.monitor.get` gratis (+1 altri)
- `web.monitor.list` — List web-page change monitors → `scrapegraphai.web.monitor.list` gratis (+1 altri)
- `web.monitor.pause` — Pause a scheduled web-page monitor → `scrapegraphai.web.monitor.pause` gratis
- `web.monitor.resume` — Resume a scheduled web-page monitor → `scrapegraphai.web.monitor.resume` gratis
- `web.monitor.update` — Change a web-page change monitor → `scrapegraphai.web.monitor.update` gratis (+1 altri)
- `web.monitor.version` — Read one version of a watched page → `crawl4ai.watch.version` gratis
- `web.page.audit` — Run an on-page audit of a URL → `dataforseo.web.page.audit` $0.00015/page
- `web.places.description` — Get descriptions for temporary Brave place identifiers → `bravesearch.places.description` $0.005
- `web.places.detail` — Get details for temporary Brave place identifiers → `bravesearch.places.detail` $0.005
- `web.places.search` — Find geographic places by query and location → `bravesearch.places.search` $0.005
- `web.research` — Search and synthesize web research for a question → `limadata.web.research` $0.006
- `web.scrape.job.cancel` — Cancel a queued or running scraping job → `mapsdata.web.scrape.job.cancel` gratis
- `web.scrape.job.results` — Download a finished job's records → `apify.web.scrape.job.results` gratis (+1 altri)
- `web.scrape.job.start` — Start a scraping job over many URLs → `crawl4ai.web.scrape.job.start` $0.19 (+2 altri)
- `web.scrape.structured` — Scrape a URL into structured records → `diffbot.extract-analyze` $0.002392/page (+1 altri)
- `web.screenshot` — Capture a rendered web page image → `anyapi.web.screenshot` $0.00174 (+4 altri)
- `web.screenshot.advanced` — Capture a web screenshot with browser controls → `litescrape.web.screenshot.post` $0.00015
- `web.search` — Search the open web by meaning or keyword → `treg.web.search` $0.00089 (+29 altri)
- `web.search.broad` — Search the open web through generated subqueries for multiple angles of one question → `octen.web.search.broad` $0.005/riga
- `web.search.context` — Find ranked, extracted passages for LLM grounding → `bravesearch.web.search.context` $0.005
- `web.search.deep` — Deep multi-query web search with reasoning → `exa.web.search.deep` $0.012
- `web.search.images` — Find images across the web → `bravesearch.web.search.images` $0.005
- `web.search.news` — Search recent news articles by topic → `treg.web.search.news` $0.00099 (+7 altri)
- `web.search.podcasts` — Search podcast episodes by what was said, with full transcripts → `exa.web.search.podcasts` $0.1
- `web.search.publications` — Search research papers and publications → `treg.web.search.publications` $0.00099 (+2 altri)
- `web.search.videos` — Find videos across the web → `bravesearch.web.search.videos` $0.005
- `web.site.top_pages` — A site's highest-authority pages → `serpstat.web.site.top_pages` $0.0005/page (+2 altri)
- `web.trending` — Read current developer trends → `search1api.web.trending` $0.001
- `web.unblock` — Fetch a page behind bot protection → `spidercloud.web.unblock` ?
- `web.url.metrics` — Authority metrics for a URL or domain → `treg.web.url.metrics` $0.002685 (+4 altri)

## ★ LinkedIn (`linkedin`, Social)

- `linkedin.ad.detail` — Get an ad's creative & targeting → `harvestapi.linkedin.ads.get` $0.0016 (+1 altri)
- `linkedin.comment.reactions` — Get reactions to a LinkedIn comment → `harvestapi.linkedin.comment.reactions` $0.004
- `linkedin.comment.replies` — Get replies to a LinkedIn comment → `harvestapi.linkedin.post.comment_replies` $0.004
- `linkedin.company.followers` — List a company page's LinkedIn followers → `leadsforge.linkedin.company.followers.search` $1225/riga
- `linkedin.company.followers.filters` — List the accepted values for a company-followers filter → `leadsforge.linkedin.company.followers.filters.countries` gratis (+4 altri)
- `linkedin.company.followers.job.list` — List your async company-followers jobs → `leadsforge.linkedin.company.followers.job.list` gratis
- `linkedin.company.followers.job.results` — Fetch an async company-followers job's results → `leadsforge.linkedin.company.followers.job.results` gratis
- `linkedin.company.from_domain` — Find a company's LinkedIn page from its domain → `limadata.companies.linkedin.find` $0.02
- `linkedin.company.people` — List a company's employees → `justoneapi.linkedin-get-company-employees-v1` $0.02952 (+1 altri)
- `linkedin.company.picture` — Get a cached company profile picture. → `enrichlayer.company.profile-picture` gratis
- `linkedin.company.posts` — List a company's recent posts → `treg.linkedin.company.posts` $0.00188 (+3 altri)
- `linkedin.company.profile` — Get a company's public profile → `treg.linkedin.company.profile` $0.00099 (+7 altri)
- `linkedin.group.detail` — Get a LinkedIn group → `harvestapi.linkedin.group.get` $0.002
- `linkedin.job.detail` — Get a job posting's details → `harvestapi.linkedin.job.get` $0.001 (+2 altri)
- `linkedin.job.profile` — Get a job profile by URL. → `enrichlayer.jobs.profile` $0.2
- `linkedin.jobs.search` — Search job postings using company and role filters. → `enrichlayer.jobs.search` $0.2
- `linkedin.post.comments` — List a post's comments → `treg.linkedin.post.comments` $0.00135 (+5 altri)
- `linkedin.post.detail` — Get a post's content & stats → `treg.linkedin.post.detail` $0.001 (+4 altri)
- `linkedin.post.engagement` — List a post's comments and reactions together → `fetchinio.linkedin.post.engagement` $0.003
- `linkedin.post.reactions` — List a post's reactions → `treg.linkedin.post.reactions` $0.0015 (+3 altri)
- `linkedin.profile.from_email` — Find a person's LinkedIn profile from their email address → `village.people.from_email.stored` gratis (+4 altri)
- `linkedin.profile.picture` — Get a cached person profile picture. → `enrichlayer.person.profile-picture` gratis
- `linkedin.profile.search` — Find professional profiles by name and company → `moltsets.linkedin.profile.search` $0.01/riga
- `linkedin.school.profile` — Get a school profile. → `enrichlayer.school.profile` $0.1
- `linkedin.search.ads` — Search publicly running ads → `harvestapi.linkedin.ads.search` $0.0016 (+3 altri)
- `linkedin.search.companies` — Search LinkedIn companies → `harvestapi.linkedin.company.search` $0.004
- `linkedin.search.groups` — Search LinkedIn groups → `harvestapi.linkedin.group.search` $0.002
- `linkedin.search.jobs` — Search job postings by keyword → `crawl4ai.linkedin.search.jobs` $0.00045 (+5 altri)
- `linkedin.search.locations` — Find LinkedIn location IDs → `harvestapi.linkedin.geo.search` gratis
- `linkedin.search.people` — Search people by name or keyword → `treg.linkedin.search.people` $0.0036 (+3 altri)
- `linkedin.search.posts` — Search posts by keyword → `treg.linkedin.search.posts` $0.00188 (+4 altri)
- `linkedin.search.services` — Search LinkedIn service providers → `harvestapi.linkedin.service.search` $0.004
- `linkedin.user.comments` — List comments a member has made → `harvestapi.linkedin.user.comments` $0.004
- `linkedin.user.post.create` — Publish a post to your feed → `linkedin.linkedin.user.post.create` gratis
- `linkedin.user.posts` — List a member's recent posts → `treg.linkedin.user.posts` $0.00099 (+6 altri)
- `linkedin.user.profile` — Get a member's profile → `treg.linkedin.user.profile` $0.00099 (+13 altri)
- `linkedin.user.reactions` — List posts a member reacted to → `fetchinio.linkedin.user.reactions` $0.0015 (+1 altri)

## ★ People & contact data (`people`, Enrichment)

- `people.address.verify` — Validate and normalize a US postal address → `trestleiq.people.address.verify` $0.01
- `people.audience.email_hash` — Get a person's emails as hashes ready for ad platform audiences — LinkedIn Matched Audiences, Meta Custom Audiences, Google Customer Match → `moltsets.people.audiences.hashes` $0.01/riga (+4 altri)
- `people.audience.resolve` — Resolve a person to advertising audience identifiers → `limadata.people.audience.resolve` $0.06
- `people.audiences.maid` — Convert an email to mobile advertising IDs → `moltsets.people.audiences.maid` $0.01/riga
- `people.connection_rank` — Sort the people you name by how strongly you are connected to them → `village.people.connection_rank` $0.01/riga
- `people.contact.get` — Get a person's contact information → `millionphones.people.contact.get` $0.075 (+2 altri)
- `people.contact.verify` — Verify that supplied contact details are consistent and reachable → `millionphones.people.contact.verify` $0.0075 (+1 altri)
- `people.decision_makers` — Rank a company's decision-makers → `anymailfinder.people.decision_makers` $0.04 (+1 altri)
- `people.email.content.spam_check` — Score email copy for spam triggers → `orbisearch.people.email.content.spam_check` gratis
- `people.email.disposable` — Check whether an email domain is disposable. → `enrichlayer.email.disposable-check` gratis
- `people.email.find` — Get, find or look up a person's work email address from their name, company domain or LinkedIn profile → `treg.people.email.find` $0.00099 (+48 altri)
- `people.email.find.personal` — Find a person's personal email address → `treg.people.email.find.personal` $0.005 (+13 altri)
- `people.email.hash` — Hash an email address (SHA-256, SHA-1, MD5) after normalizing it → `datalegion.people.email.hash` gratis
- `people.email.personal.availability` — Check personal email availability for a LinkedIn profile → `contactout.people.personal_email.available` gratis
- `people.email.report_bad` — Report an email that bounced after being returned as valid → `anymailfinder.report.bad-email` gratis
- `people.email.sources` — Where on the web an email address was seen → `tomba.people.email.sources` ?
- `people.email.verify` — Check an email address you ALREADY have is real and deliverable — not for finding one → `treg.people.email.verify` $0.00075 (+24 altri)
- `people.email.work.availability` — Check work email availability for a LinkedIn profile → `contactout.people.work_email.available` gratis
- `people.employees.search` — Search employees at named companies → `limadata.people.employees.search` $0.002/riga
- `people.enrich` — Fill in a person's profile from a LinkedIn URL or other identifier you already hold — job title, employer, seniority, location → `treg.people.enrich` $0.000855 (+69 altri)
- `people.enrich.bulk` — Start or inspect a batch of person enrichments → `contactout.people.contact.batch` $65/None (+4 altri)
- `people.enrich.job.list` — List your async people-enrichment jobs → `leadsforge.people.enrich.job.list` gratis
- `people.enrich.job.results` — Fetch an async people-enrichment job's results → `leadsforge.people.enrich.job.results` gratis
- `people.enrich.verified` — Enrich one person and require verified email data → `dropleads.people.enrich.verified` $0.0036
- `people.github.to_linkedin` — Resolve a GitHub username to a LinkedIn profile → `fiber-ai.people.github.to_linkedin.poll` gratis (+1 altri)
- `people.identifiers.clean` — Normalize emails, phones and names into the form enrichment matches on → `datalegion.people.identifiers.clean` gratis
- `people.identifiers.validate` — Check person or company identifiers for mistakes before enrichment → `datalegion.people.identifiers.validate` gratis
- `people.identity.from_email` — Resolve an email address to social profiles → `descovo.people.identity.from_email` $0.0396 (+1 altri)
- `people.identity.resolve` — Resolve an email or profile to linked identities → `treg.people.identity.resolve` $0.0396 (+8 altri)
- `people.intro_paths` — Find the warm path to a person: who on your team, or which mutual connection, can introduce you, ranked by connection strength → `village.people.intro_paths` $0.1
- `people.investment_deals` — List funding rounds involving an individual investor → `fundable.people.deals` $0.06/riga
- `people.job.results` — Collect the finished rows of a contact-data job → `icypeas.bulk.results.read` gratis
- `people.job.start` — Verify or find emails for a whole list in one bulk job — up to 5,000 addresses or names at once instead of one call each → `contactout.people.email.verify.batch` $0.01/riga (+1 altri)
- `people.lists.upsert` — Create or update a temporary exclusion list → `aiark.lists.upsert` gratis
- `people.lookalike` — Find contacts similar to seed profiles → `lusha.contacts-lookalike` $0.02496/riga
- `people.organization_contacts` — Find contacts at an organization by domain or role → `getleadsio.people.colleagues` $0.000855/riga (+1 altri)
- `people.personality.analyze` — Generate DISC, OCEAN and outreach guidance for a profile → `aiark.people.personality.analyze` $0.021068
- `people.phone.availability` — Check phone availability for a LinkedIn profile → `contactout.people.phone.available` gratis
- `people.phone.find` — Find someone's phone number → `treg.people.phone.find` $0.001 (+33 altri)
- `people.phone.find.personal` — Find personal phone numbers for a social profile. → `enrichlayer.contacts.personal-phone` $0.1/riga
- `people.phone.live` — Check whether a phone number is live on its network → `hlrlookup.people.phone.verify` $0.013216
- `people.phone.network` — Find the network that currently serves a phone number, including whether it was ported → `hlrlookup.people.phone.network` $0.003304
- `people.phone.verify` — Validate and format a phone number → `hlrlookup.people.phone.validate` gratis (+3 altri)
- `people.positions.autocomplete` — Autocomplete job titles for people search → `companyenrich.positions.autocomplete` gratis
- `people.preview` — Preview masked people-search results for a flat page price → `aiark.people.preview` $0.005267/page
- `people.profile.from_phone` — Find social profiles from a contact phone number → `descovo.people.profile.from_phone` $0.0594 (+2 altri)
- `people.profile.lookup` — Resolve a person profile from name and company. → `enrichlayer.person.lookup` $0.2
- `people.profile.url` — Find a person's professional profile URL from their name and company → `icypeas.people.profile.url` $0.019 (+1 altri)
- `people.qualify` — Evaluate a lead against qualification criteria → `sixtyfour.people.qualify.start` $0.15
- `people.role.lookup` — Find a person in a role at a company. → `enrichlayer.company.role.lookup` $0.3
- `people.search` — Find people by role, company or location — lead lists and prospects (sales leads) → `treg.people.search` da gratis (+58 altri)
- `people.search.autocomplete` — Suggest valid people-search filter values as you type → `oceanio.people.autocomplete.job_titles` $0.0081 (+2 altri)
- `people.search.count` — Count the people a search would return, before paying for rows → `companyenrich.people.search.count` gratis (+10 altri)
- `people.search.filters` — List the accepted values for a people-search filter → `crustdata.people.autocomplete` gratis (+7 altri)
- `people.search.natural_language` — Search people or companies from a natural-language sentence → `datalegion.people.search.natural_language.base` $0.01/riga (+5 altri)
- `people.signals` — Track job changes & promotions → `datagma.people.job-change.detect` $0.02258/riga (+2 altri)

## ★ Company data (`companies`, Enrichment)

- `companies.acquisitions` — List acquisitions made by a company → `aviato.companies.acquisitions` $0.02
- `companies.acquisitions.feed` — Browse recent company acquisition announcements → `getleadsio.companies.acquisitions.feed` $0.000855/riga
- `companies.ai_adoption.detail` — See how far a company has adopted AI: overall level, momentum and five areas → `firmable.companies.ai_adoption.detail` $0.25 (+1 altri)
- `companies.autocomplete` — Autocomplete a company by partial domain or name → `companyenrich.companies.autocomplete` gratis
- `companies.brand.assets` — Logos, brand colors and imagery for a company domain → `branddev.brand.retrieve-simplified` $0.02534
- `companies.brand.fonts` — Detect the fonts a company's website uses → `branddev.brand.fonts` $0.01267
- `companies.brand.styleguide` — Extract a site's design system — colors, type scale, spacing, components → `branddev.brand.styleguide` $0.02534
- `companies.businesses.search` — Search physical business locations. → `openmart.businesses.search` $0.0298/credit
- `companies.businesses.search.ids` — Search and return only provider business IDs. → `openmart.businesses.search.ids` ?
- `companies.buying_intents` — Find technologies indicated by a company's recent job postings → `theirstack.companies.buying_intents` $0.06
- `companies.connection_rank` — Sort the companies you name by how strongly you are connected to people there → `village.companies.connection_rank` $0.01/riga
- `companies.connections` — Partners, customers, vendors and investors a company is linked to → `predictleads.companies.connections` $0.04
- `companies.coverage.check` — Check which domains the provider already has data for → `oceanio.companies.warmup` gratis
- `companies.decision.detail` — Answer a yes/no question about one company or person, with a confidence → `firmable.companies.decision.detail` $0.0625 (+1 altri)
- `companies.deny-rules.check` — Check private company-account deny rules. → `openmart.deny-rules.check` gratis
- `companies.deny-rules.create` — Add private company-account deny rules. → `openmart.deny-rules.create` gratis
- `companies.deny-rules.delete` — Delete private company-account deny rules. → `openmart.deny-rules.delete` gratis
- `companies.domain.find` — Find a company's website domain from its name → `hunter.domain-finder` gratis
- `companies.email_domain.find` — Find the domain a company uses for work email → `blitzapi.companies.linkedin-to-domain` $0.001/riga
- `companies.email_pattern` — Find a company's work-email format → `thecompaniesapi.companies.email_pattern` $0.0019 (+2 altri)
- `companies.emails.count` — Count the emails known for a domain, by department & seniority → `anymailfinder.companies.emails.count` gratis (+1 altri)
- `companies.emails.list` — List every work email found on a company domain → `tomba.companies.emails.list` $0.0089 (+1 altri)
- `companies.emails.locations` — Where a domain's contacts are, by country → `tomba.companies.emails.locations` gratis
- `companies.emails.role` — Find a company's role-based email addresses (contact@, support@, info@) → `icypeas.companies.emails.role` $0.019
- `companies.employees` — List a company's employees → `aviato.companies.employees` $0.005
- `companies.employees.count` — Get employee counts for a company. → `enrichlayer.company.employees.count` $0.1
- `companies.employees.distribution` — Count a company's employees by country or department → `blitzapi.companies.employees.by-country` $0.001/riga (+1 altri)
- `companies.employees.list` — List employees of a company with cursor pagination. → `enrichlayer.company.employees.list` $0.3/employee
- `companies.employees.search` — Search employees of one company by job title or keyword. → `enrichlayer.company.employees.search` ?
- `companies.enrich` — Enrich a company from its domain or name → `treg.companies.enrich` $0.00074 (+60 altri)
- `companies.enrich.bulk.start` — Queue a bulk company-enrichment job → `companyenrich.companies.enrich.bulk.start` $0.0588/riga
- `companies.export.start` — Queue a large company-search export → `companyenrich.companies.search.async.start` $0.098/riga
- `companies.filings` — List a company's filings and documents at the official register → `corpoapi.companies.filings` $0.05
- `companies.financials` — Get the financial statements a company filed at its register → `corpoapi.companies.financials` $0.05
- `companies.founders` — List a company's founders → `aviato.companies.founders` $0.01
- `companies.funding` — A company's funding rounds & financing events → `predictleads.companies.financing_events` $0.04 (+1 altri)
- `companies.funding.detail` — Get one funding round by ID → `fundable.deals.get` $0.06
- `companies.funding.feed` — Browse the latest funding rounds across all companies → `getleadsio.companies.funding.feed` $0.000855/riga (+2 altri)
- `companies.funding_round.investors` — List investors in one funding round → `fundable.deals.investors` $0.06
- `companies.funding_rounds` — List a company's funding rounds → `aviato.companies.funding_rounds` $0.01
- `companies.geo.cities` — Look up cities usable as location filters → `companyenrich.geo.cities.search` gratis
- `companies.geo.countries` — Look up countries usable as location filters → `companyenrich.geo.countries.search` gratis (+1 altri)
- `companies.geo.regions` — List world regions usable as location filters → `companyenrich.geo.regions` gratis
- `companies.geo.states` — Look up states or provinces usable as location filters → `companyenrich.geo.states.search` gratis
- `companies.headcount_trend` — Headcount growth over time & by department → `companyenrich.companies.workforce` $0.0098 (+1 altri)
- `companies.id.resolve` — Resolve a numeric company ID to its public identifier. → `enrichlayer.company.lookup-id` gratis
- `companies.identify.ip` — Identify companies associated with an IP address → `moltsets.companies.identify.ip` $0.01/riga
- `companies.industries.list` — List the industry taxonomy with NAICS codes → `companyenrich.industries.list` gratis
- `companies.industry.resolve` — Map free text to industry codes → `fundable.industries.resolve` gratis (+1 altri)
- `companies.intelligence_brief` — Retrieve an account intelligence brief → `sumble.organizations.intelligence_brief` $0.5
- `companies.intro_paths` — Find the warm path into a company: the people there you can reach and who can introduce you, ranked by connection strength → `village.companies.intro_paths` $0.1
- `companies.intro_paths.check` — Check whether you have a warm path into a company before paying for the full paths → `village.companies.intro_paths.check` $0.02
- `companies.investments` — List investments received by a company → `aviato.companies.investments` $0.01
- `companies.investors.deals` — List an investor's investments → `fundable.investors.deals` $0.06/riga
- `companies.investors.enrich` — Get an investor firm's profile and funding statistics → `fundable.investors.get` $0.06
- `companies.investors.portfolio` — Browse portfolio companies listed by VCs, accelerators and incubators → `predictleads.portfolio_companies` $0.04/riga
- `companies.investors.search` — Find investor firms by identity, location or portfolio activity → `fundable.investors.resolve` $0.01 (+1 altri)
- `companies.jobs` — A company's open job postings → `treg.companies.jobs` da gratis (+10 altri)
- `companies.jobs.departments` — A company's job-board departments, each with its open jobs → `greenhouse.companies.jobs.departments` gratis
- `companies.jobs.detail` — Get one job posting by ID → `greenhouse.companies.jobs.detail` gratis (+6 altri)
- `companies.jobs.expired` — List job postings that closed since a date → `hirebase.jobs.expired` gratis
- `companies.jobs.new` — New job postings for a saved search since the last check → `hirebase.jobs.new` $0.0015/riga (+1 altri)
- `companies.jobs.offices` — A company's job-board offices, each with its open jobs → `greenhouse.companies.jobs.offices` gratis
- `companies.jobs.search` — Search indexed job listings across companies → `treg.companies.jobs.search` $1.6e-05 (+16 altri)
- `companies.jobs.search.count` — Count job postings that match a search → `forager.jobs.search.count` gratis (+3 altri)
- `companies.keywords.autocomplete` — Autocomplete company-description keywords → `companyenrich.keywords.autocomplete` gratis
- `companies.launch_posts` — Latest startup-platform launch and hiring posts → `predictleads.startup_platform_posts` $0.04/riga
- `companies.linkedin.find` — Resolve a company's website domain to its LinkedIn page → `blitzapi.companies.domain-to-linkedin` $0.001/riga
- `companies.location.resolve` — Map location names to filter values → `fundable.locations.resolve` gratis
- `companies.lookalike.filters` — List the accepted values for a company-lookalike filter → `leadsforge.companies.lookalike.filters.departments` gratis (+3 altri)
- `companies.lookup` — Retrieve company records by provider identifier. → `openmart.businesses.lookup.google-place` $0.0298/credit (+1 altri)
- `companies.news` — Recent news & signals about a company → `treg.companies.news` $0.01 (+4 altri)
- `companies.news.detail` — Get one company news event by ID → `predictleads.news.detail` $0.04
- `companies.news.feed` — Browse the latest company news events across all companies → `predictleads.news.discover` $0.04/riga
- `companies.officers` — List a company's directors and officers from the official register → `corpoapi.companies.officers` $0.05
- `companies.outbound_investments` — List investments made by a company → `aviato.companies.outbound_investments` $0.01
- `companies.owners` — List a company's shareholders and beneficial owners (UBOs) → `corpoapi.companies.owners` $0.05
- `companies.ownership.graph` — Walk a company's ownership chain upstream to its ultimate owners → `corpoapi.companies.ownership.graph` $0.05
- `companies.phone.find` — Find a company's phone number from its domain → `tomba.companies.phone.find` $0.0089
- `companies.products` — List the products and services a company sells → `branddev.brand.ai.products` $0.02534 (+1 altri)
- `companies.products.detail` — Get one company product by ID → `predictleads.products.detail` $0.04
- `companies.products.feed` — Browse the latest products across all companies → `predictleads.products.discover` $0.04/riga
- `companies.profile.url` — Find a company's professional profile URL from its name or domain → `icypeas.companies.profile.url` $0.019
- `companies.registry.coverage` — List which countries' registers a source covers, and what each publishes → `corpoapi.companies.registry.coverage` gratis
- `companies.registry.profile` — Get a company's official register record: legal name, number, status, address and legal form → `corpoapi.companies.registry.profile` $0.05
- `companies.registry.search` — Find a company in an official business register by name or registration number → `corpoapi.companies.registry.search` gratis
- `companies.repositories` — Public code repositories a company publishes → `predictleads.companies.github_repositories` $0.04
- `companies.reviews` — Read employee reviews of a company → `akta.companies.reviews` $0.0015/review (+1 altri)
- `companies.search` — Search companies by industry, size or tech — account lists for lead generation → `treg.companies.search` da gratis (+51 altri)
- `companies.search.autocomplete` — Suggest valid company-search filter values as you type → `oceanio.companies.autocomplete` $0.0081 (+1 altri)
- `companies.search.count` — Count the companies a search would return, before paying for rows → `companyenrich.companies.search.count` gratis (+7 altri)
- `companies.search.fields` — List the industries, technologies and regions you can filter on → `oceanio.companies.data_fields` gratis
- `companies.search.filters` — List the accepted values for a company-search filter → `crustdata.companies.autocomplete` gratis
- `companies.search.natural_language` — Search companies from a plain-English description → `datalegion.companies.search.natural_language.base` $0.01/riga (+2 altri)
- `companies.search.results` — Read the results of a completed async company-search job → `findymail.intellimatch.data` gratis
- `companies.search.status` — Check the progress of an async company-search job → `findymail.intellimatch.status` gratis
- `companies.sec_filings` — A company's SEC filings → `predictleads.companies.sec_filings` $0.04
- `companies.sec_filings.detail` — Get one SEC filing by ID → `predictleads.sec_filings.detail` $0.04
- `companies.segment.attribute` — Assign new companies to an existing segment → `oceanio.companies.segment.attribute` ?
- `companies.segment.feedback` — Mark companies as good or poor fit for a segmentation → `oceanio.companies.segment.mark_domains` gratis
- `companies.segment.results` — Read a finished segmentation's segments → `oceanio.companies.segment.get` gratis
- `companies.segment.start` — Cluster a list of companies into ICP segments → `oceanio.companies.segment.create` gratis
- `companies.signals` — Buying and intent signals detected for companies → `findymail.signals` gratis
- `companies.similar` — Find companies similar to a seed company or domain → `treg.companies.similar` $0.0089 (+7 altri)
- `companies.teams.search` — Find and enrich teams within organizations → `sumble.teams` $0.01/riga
- `companies.tech_stack` — Get the technologies a company uses → `hirebase.companies.tech_stack` $0.005/riga (+7 altri)
- `companies.tech_stack.detection` — Get the full evidence for one technology detection → `predictleads.technologies.detection_detail` $0.04
- `companies.tech_stack.taxonomy` — Look up exact technology names in a provider's tech-detection taxonomy → `findymail.technologies.search` gratis
- `companies.tech_stack.users` — Find companies that use a given technology → `predictleads.technologies.users` $0.04/riga
- `companies.technologies` — List technologies observed in a company's job postings → `theirstack.companies.technologies` $0.06
- `companies.technologies.autocomplete` — Autocomplete technology-stack names → `companyenrich.technologies.autocomplete` gratis
- `companies.technologies.detail` — Get one tracked technology by ID or name → `predictleads.technologies.detail` $0.12
- `companies.technologies.list` — Browse the catalog of tracked technologies → `predictleads.technologies.list` $0.12/riga
- `companies.transaction.identify` — Identify the company behind a card or bank transaction descriptor → `branddev.brand.transaction-identifier` $0.02534
- `companies.vat.verify` — Check that an EU VAT number is valid, and whose it is → `corpoapi.companies.vat.verify` $0.05
- `companies.verify` — Check a company's name, number and status against the official register (KYB) → `corpoapi.companies.verify` $0.05
- `companies.website.extract` — Extract named, caller-defined datapoints from a company's website → `branddev.brand.ai.query` $0.02534
- `companies.website.screenshot` — Capture a screenshot of a company's website → `branddev.brand.screenshot` $0.002534
- `companies.website_evolution` — Pages appearing on and disappearing from a company's website → `predictleads.companies.website_evolution` $0.04

## ★ Google Keyword Data (`google`, SEO/AEO)

- `google.ads.transparency` — Ads an advertiser is running right now → `adyntel.google.ads.transparency` $0.011/page (+1 altri)
- `google.domain.ad_history` — Ads a domain has run over time → `spyfu.google.domain.ad_history` $0.003/riga
- `google.domain.competitors` — Find a domain's keyword competitors → `spyfu.google.domain.competitors` $0.0002/riga (+4 altri)
- `google.domain.overview` — A domain's traffic, keywords & ad spend → `spyfu.google.domain.overview` $0.001/riga (+3 altri)
- `google.domain.paid_keywords` — Keywords a domain bids on, with CPC → `spyfu.google.domain.paid_keywords` $0.002/riga (+1 altri)
- `google.domain.ranked_keywords` — Keywords a domain already ranks for → `serpstat.google.domain.ranked_keywords` $0.0005/keyword (+4 altri)
- `google.keywords.ideas` — Get related keyword ideas → `treg.google.keywords.ideas` $0.00099 (+7 altri)
- `google.keywords.trends` — Keyword popularity over time (Google Trends or a trends index) → `treg.google.keywords.trends` $0.0012 (+2 altri)
- `google.keywords.volume` — Keyword volume, CPC & competition → `treg.google.keywords.volume` $0.00179 (+5 altri)
- `google.maps.contributor_reviews` — List the reviews written by a Google Maps contributor → `litescrape.google.maps.contributor_reviews` $0.00015
- `google.maps.photo_metadata` — Get place and contributor details for a Google Maps photo → `litescrape.google.maps.photo_metadata` $0.00015
- `google.maps.popular_times` — Check how busy a Google Maps place is now → `litescrape.google.maps.popular_times` $0.00015
- `google.maps.posts` — Read public posts from a Google Maps business → `litescrape.google.maps.posts` $0.00015
- `google.maps.rank` — Get a business's Google Maps rank for a keyword at one coordinate → `localfalcon.google.maps.rank` $0.0064
- `google.maps.rank_grid` — Scan a business's Google Maps rank for a keyword across a geo-grid → `localfalcon.google.maps.rank_grid` $1.44
- `google.maps.reviews` — List the Google Maps reviews of a place → `treg.google.maps.reviews` $0.00014 (+3 altri)
- `google.serp.ads` — Find sponsored ads on a Google results page → `litescrape.google.serp.ads` $0.00015
- `google.serp.ai_mode` — Get Google AI Mode results for a keyword → `crawl4ai.google.serp.ai_mode` $0.00015 (+4 altri)
- `google.serp.ai_overview` — Get the AI Overview panel Google shows above a search result → `litescrape.google.serp.ai_overview` $0.00015 (+1 altri)
- `google.serp.autocomplete` — Get Google query autocomplete suggestions → `serper.google.serp.autocomplete` $0.001
- `google.serp.images` — Get Google Images results for a keyword → `serper.google.serp.images` $0.002
- `google.serp.lens` — Run a Google Lens reverse-image search from a public image URL → `serper.google.serp.lens` $0.003
- `google.serp.local` — Get Google Local Finder (local pack) results for a keyword → `treg.google.serp.local` $0.002 (+4 altri)
- `google.serp.maps` — Get Google Maps results for a keyword and location → `treg.google.serp.maps` $0.00028 (+10 altri)
- `google.serp.news` — Get Google News results for a keyword → `treg.google.serp.news` $0.00014 (+7 altri)
- `google.serp.organic` — Get organic search results for a keyword → `treg.google.serp.organic` $0.00048 (+12 altri)
- `google.serp.patents` — Get Google Patents results for a query → `serper.google.serp.patents` $0.001
- `google.serp.reviews` — Get Google place reviews by Google place identifier → `serper.google.serp.reviews` $0.001
- `google.serp.scholar` — Get Google Scholar publications for a query → `treg.google.serp.scholar` $0.00099 (+2 altri)
- `google.serp.shopping` — Get Google Shopping results for a keyword → `crawl4ai.google.serp.shopping` $0.00015 (+2 altri)
- `google.serp.videos` — Get Google Videos results for a keyword → `serper.google.serp.videos` $0.001
- `google.shopping.product` — Get merchant offers and details for a Google Shopping product → `litescrape.google.shopping.product` $0.00015

## ★ Academic literature (`research`, Research & public data)

- `research.deep` — Run cited asynchronous research → `valyu.research.deep` $15 (+1 altri)
- `research.papers.search` — Search scholarly publications and preprints → `valyu.research.papers.search` $0.05
- `research.search.papers` — Search arXiv papers → `crawl4ai.research.search.papers` $0.00015

## ★ Health & biomedical (`health`, Research & public data)

- `health.references.search` — Search medicine labels and global health data → `valyu.health.references.search` $0.03
- `health.trials.search` — Search clinical studies → `valyu.health.trials.search` $0.05

## ★ Meta Ads (Facebook & Instagram) (`meta-ads`, Advertising)

- `meta-ads.accounts` — List the ad accounts you can access → `meta-ads.accounts` gratis
- `meta-ads.campaigns` — List campaigns with status & budget → `meta-ads.campaigns` gratis
- `meta-ads.insights` — Spend, impressions, clicks & conversions → `meta-ads.insights` gratis
- `meta-ads.library.advertiser` — Ads a specific Page is running now → `treg.meta-ads.library.advertiser` $0.0012 (+5 altri)
- `meta-ads.library.eu_reach` — EU reach, audience & declared targeting → `meta-ad-library.meta-ads.library.eu_reach` gratis
- `meta-ads.library.political` — Political ads, who paid & spend range → `meta-ad-library.meta-ads.library.political` gratis
- `meta-ads.library.search` — Search publicly running ads → `treg.meta-ads.library.search` $0.0015 (+5 altri)

## ★ Google Ads (`google-ads`, Advertising)

- `google-ads.account.assets` — List account-level assets → `google-ads.gaql-customer-asset` gratis
- `google-ads.account.budget` — Get account-level budget limits → `google-ads.gaql-account-budget` gratis
- `google-ads.account.changes` — Track recent account changes → `google-ads.gaql-change-event` gratis (+1 altri)
- `google-ads.account.details` — Get account details & metrics → `google-ads.gaql-customer` gratis
- `google-ads.accounts` — List the ad accounts you can reach → `google-ads.accounts` gratis
- `google-ads.adgroup.audience_performance` — Get audience performance by ad group → `google-ads.gaql-ad-group-audience-view` gratis
- `google-ads.adgroup.targeting` — List ad group targeting & bids → `google-ads.gaql-ad-group-criterion` gratis
- `google-ads.adgroups.performance` — Get ad group performance metrics → `google-ads.gaql-ad-group` gratis
- `google-ads.ads.performance` — Get individual ad performance → `google-ads.gaql-ad-group-ad` gratis
- `google-ads.assets` — List assets & their usage → `google-ads.gaql-asset` gratis
- `google-ads.assets.performance` — Get per-asset ad performance → `google-ads.gaql-ad-group-ad-asset-view` gratis
- `google-ads.audiences` — List defined audiences → `google-ads.gaql-audience` gratis
- `google-ads.bidding_strategies` — Get portfolio bidding strategies → `google-ads.gaql-bidding-strategy` gratis
- `google-ads.billing` — Get billing setup & payments → `google-ads.gaql-billing-setup` gratis
- `google-ads.budget.update` — Change a campaign's daily budget → `google-ads.budget.update` gratis
- `google-ads.budgets.list` — List campaign budgets → `google-ads.gaql-campaign-budget` gratis
- `google-ads.campaign.assets` — List assets attached to campaigns → `google-ads.gaql-campaign-asset` gratis
- `google-ads.campaign.audience_performance` — Get audience performance by campaign → `google-ads.gaql-campaign-audience-view` gratis
- `google-ads.campaign.targeting` — List campaign-level targeting → `google-ads.gaql-campaign-criterion` gratis
- `google-ads.campaigns.performance` — Get campaign performance metrics → `google-ads.gaql-campaign` gratis
- `google-ads.clicks` — Get individual click data → `google-ads.gaql-click-view` gratis
- `google-ads.conversions.actions` — List conversion action settings → `google-ads.gaql-conversion-action` gratis
- `google-ads.interests.taxonomy` — List interest & affinity categories → `google-ads.gaql-user-interest` gratis
- `google-ads.keywords.performance` — Get keyword performance metrics → `google-ads.gaql-keyword-view` gratis
- `google-ads.mcc.accounts` — List accounts under a manager → `google-ads.gaql-customer-client` gratis
- `google-ads.performance.age` — Get performance by age bracket → `google-ads.gaql-age-range-view` gratis
- `google-ads.performance.gender` — Get performance by gender → `google-ads.gaql-gender-view` gratis
- `google-ads.performance.geographic` — Get performance by triggering location → `google-ads.gaql-geographic-view` gratis
- `google-ads.performance.income` — Get performance by household income → `google-ads.gaql-income-range-view` gratis
- `google-ads.performance.landing_page` — Get performance by landing page → `google-ads.gaql-landing-page-view` gratis
- `google-ads.performance.location_targeting` — Get performance by targeted location → `google-ads.gaql-location-view` gratis
- `google-ads.performance.parental_status` — Get performance by parental status → `google-ads.gaql-parental-status-view` gratis
- `google-ads.performance.schedule` — Get performance by day & hour → `google-ads.gaql-ad-schedule-view` gratis
- `google-ads.performance.topic` — Get Display topic performance → `google-ads.gaql-topic-view` gratis
- `google-ads.performance.user_location` — Get performance by user location → `google-ads.gaql-user-location-view` gratis
- `google-ads.performance_max.asset_groups` — Get Performance Max asset groups → `google-ads.gaql-asset-group` gratis
- `google-ads.placements.detail` — List exact placement URLs & apps → `google-ads.gaql-detail-placement-view` gratis
- `google-ads.placements.managed` — Get performance of chosen placements → `google-ads.gaql-managed-placement-view` gratis
- `google-ads.query` — Query your own account with GAQL → `google-ads.query` gratis
- `google-ads.recommendations` — Get optimization recommendations → `google-ads.gaql-recommendation` gratis
- `google-ads.remarketing_lists` — Get remarketing & customer-match lists → `google-ads.gaql-user-list` gratis
- `google-ads.search_terms` — Get triggering search terms → `google-ads.gaql-search-term-view` gratis
- `google-ads.search_terms.paid_organic` — Get paid & organic search terms → `google-ads.gaql-paid-organic-search-term-view` gratis
- `google-ads.shopping.performance` — Get Shopping performance by product → `google-ads.gaql-shopping-performance-view` gratis

## ★ X (Twitter) (`x`, Social)

- `x.article.detail` — Read a long-form X Article → `getxapi.x.article.detail` $0.00033
- `x.article.draft.create` — Create a draft article → `x.article-create-draft` $0.005
- `x.article.publish` — Publish a draft article → `x.article-publish` $0.005
- `x.bookmark_folder.create` — Create a bookmark folder → `x.create-users-bookmark-folder` $0.005
- `x.broadcast.chat.send` — Send a chat message to a live broadcast → `x.send-broadcast-chat` $0.005
- `x.broadcast.create` — Schedule a live broadcast → `x.create-scheduled-broadcast` $0.005
- `x.broadcast.delete` — Delete a scheduled broadcast → `x.delete-scheduled-broadcast` $0.005
- `x.broadcast.detail` — Get a scheduled broadcast's details → `x.get-scheduled-broadcast` $0.005/post
- `x.broadcast.go_live` — Start a scheduled broadcast live → `x.go-live-scheduled-broadcast` $0.005
- `x.broadcast.list` — List scheduled broadcasts → `x.list-scheduled-broadcasts` $0.005/post
- `x.broadcast.update` — Update a scheduled broadcast → `x.update-scheduled-broadcast` $0.015
- `x.chat.conversation.detail` — Get a chat conversation's details → `x.get-chat-conversation` $0.005/post
- `x.chat.conversation.events` — List a chat conversation's events → `x.get-chat-conversation-events` $0.01/riga
- `x.chat.conversations.list` — List your chat conversations → `x.get-chat-conversations` $0.005/post
- `x.chat.group.create` — Create a group chat conversation → `x.create-chat-conversation` $0.015
- `x.chat.group.initialize` — Initialize an encrypted chat group → `x.initialize-chat-group` $0.015
- `x.chat.group.members.add` — Add members to a chat group → `x.add-chat-group-members` $0.015
- `x.chat.media.download` — Download chat media → `x.chat-media-download` $0.005/post
- `x.chat.message.delete` — Delete chat messages → `x.delete-chat-messages` $0.015
- `x.chat.message.send` — Send a chat message → `x.send-chat-message` $0.015
- `x.community.detail` — Get a community's details → `getxapi.x.community.detail` $0.00033 (+2 altri)
- `x.community.posts` — List a community's posts → `scrapecreators.v1-twitter-community-tweets` $0.00188
- `x.community.search` — Search communities by keyword → `x.search-communities` $0.005/riga
- `x.community_notes.create` — Write a community note → `x.create-community-notes` $0.005
- `x.community_notes.delete` — Delete a community note → `x.delete-community-notes` $0.005
- `x.community_notes.eligible_posts` — Search posts eligible for community notes → `x.search-eligible-posts` $0.005/riga
- `x.community_notes.evaluate` — Rate a community note's helpfulness → `x.evaluate-community-notes` $0.005
- `x.community_notes.search_written` — Search community notes you've written → `x.search-community-notes-written` $0.005/riga
- `x.dm.conversation.create` — Start a new DM conversation → `x.create-direct-messages-conversation` $0.015
- `x.dm.event.delete` — Delete a direct message → `x.delete-direct-messages-events` $0.01
- `x.dm.event.detail` — Get a direct message event's details → `x.get-direct-messages-events-by-id` $0.01/riga
- `x.dm.events.list` — List your direct message events → `x.get-direct-messages-events` $0.01/riga (+2 altri)
- `x.dm.media.download` — Download DM media → `x.dm-conversations-media-download` $0.01/riga
- `x.dm.message.send` — Send a direct message → `x.create-direct-messages-by-conversation-id` $0.015 (+1 altri)
- `x.list.create` — Create a list → `x.create-lists` $0.01
- `x.list.delete` — Delete a list → `x.delete-lists` $0.005
- `x.list.detail` — Get a list's details → `x.get-lists-by-id` $0.005/riga
- `x.list.follow` — Follow a list → `x.follow-list` $0.005 (+1 altri)
- `x.list.followers` — List a list's followers → `x.get-lists-followers` $0.01/user
- `x.list.member.add` — Add a member to a list → `x.add-lists-member` $0.005
- `x.list.member.remove` — Remove a member from a list → `x.remove-lists-member-by-user-id` $0.005
- `x.list.members` — List a list's members → `getxapi.x.list.members` $0.00033 (+1 altri)
- `x.list.pin` — Pin a list → `x.pin-list` $0.005 (+1 altri)
- `x.list.posts` — List a list's posts → `x.get-lists-posts` $0.005/post
- `x.list.update` — Update a list → `x.update-lists` $0.005
- `x.media.analytics` — Get media view & engagement analytics → `x.get-media-analytics` $0.005/post
- `x.media.detail` — Get media details by key → `x.get-media-by-media-key` $0.005/post (+1 altri)
- `x.news.detail` — Get a news story's details → `x.get-news` $0.005/riga
- `x.post.analytics` — Get a post's private engagement analytics → `x.get-posts-analytics` $0.005/post
- `x.post.batch` — Get up to 100 posts by id in one call → `getxapi.x.post.batch` $0.00066
- `x.post.bookmark.add` — Bookmark a post → `x.create-users-bookmark` $0.005
- `x.post.bookmark.remove` — Remove a post from your bookmarks → `x.delete-users-bookmark` $0.005
- `x.post.comments` — List a post's comments → `treg.x.post.comments` $0.0005 (+6 altri)
- `x.post.counts` — Count posts matching a search query → `x.get-posts-counts-recent` $0.005 (+1 altri)
- `x.post.create` — Publish a post to your account → `x.x.post.create` $0.015
- `x.post.delete` — Delete a post → `x.delete-posts` $0.01
- `x.post.detail` — Get a post's content & stats → `getxapi.x.post.detail` $0.00033 (+5 altri)
- `x.post.like` — Like a post → `x.unlike-post` $0.01 (+1 altri)
- `x.post.likers` — List who liked a post → `x.get-posts-liking-users` $0.01/user
- `x.post.quotes` — List a post's quote posts → `x.get-posts-quoted-posts` $0.005/post
- `x.post.reply` — Reply to a post or continue your thread → `x.x.post.reply` $0.015
- `x.post.reply.hide` — Hide a reply to your post → `x.hide-posts-reply` $0.005
- `x.post.repost` — Repost a post → `x.unrepost-post` $0.01 (+1 altri)
- `x.post.reposters` — List who reposted a post → `getxapi.x.post.reposters` $0.00033 (+3 altri)
- `x.post.stream` — Stream posts matching filter rules in real time → `x.stream-posts` $0.005/post
- `x.post.thread` — Get a post's whole self-thread in order → `getxapi.x.post.thread` $0.00165
- `x.post.transcript` — Get a video post's transcript → `scrapecreators.v1-twitter-tweet-transcript` $0.00188
- `x.search.news` — Search news stories by keyword → `x.search-news` $0.005/riga
- `x.search.posts` — Search posts by keyword → `treg.x.search.posts` $0.00075 (+7 altri)
- `x.search.spaces` — Search Spaces by keyword → `x.search-spaces` $0.005/riga
- `x.search.users` — Search users by keyword → `getxapi.x.search.users` $0.00033 (+1 altri)
- `x.space.by_creator` — List a creator's Spaces → `x.get-spaces-by-creator-ids` $0.005/riga
- `x.space.detail` — Get a Space's details → `getxapi.x.space.detail` $0.00033 (+2 altri)
- `x.space.posts` — List posts shared in a Space → `x.get-spaces-posts` $0.005/post
- `x.space.ticket_buyers` — List a Space's ticket buyers → `x.get-spaces-buyers` $0.01/user
- `x.trending.locations` — List the places trends are available for → `getxapi.x.trending.locations` $0.00033
- `x.trending.personalized` — Get your personalized trending topics → `x.get-trends-personalized-trends` $0.01
- `x.trending.topics` — List trending topics → `getxapi.x.trending.topics` $0.00033 (+2 altri)
- `x.user.about` — Get an account's about page: country, signup and username history → `getxapi.x.user.about` $0.00033
- `x.user.affiliates` — List a user's affiliated accounts → `getxapi.x.user.affiliates` $0.00033 (+1 altri)
- `x.user.blocking` — List accounts you've blocked → `x.get-users-blocking` $0.001/riga
- `x.user.bookmark_folders` — List your bookmark folders → `x.get-users-bookmark-folders` $0.005/post
- `x.user.bookmarks` — List a user's bookmarked posts → `x.get-users-bookmarks` $0.005/post (+1 altri)
- `x.user.dm.block` — Block a user from messaging you → `x.block-users-dms` $0.01 (+1 altri)
- `x.user.follow` — Follow a user → `x.unfollow-user` $0.01 (+1 altri)
- `x.user.follow_check` — Check whether one account follows another → `getxapi.x.user.follow_check` $0.00033
- `x.user.followed_lists` — List lists a user follows → `x.get-users-followed-lists` $0.005/riga
- `x.user.followers` — List a user's followers → `getxapi.x.user.followers` $0.00033 (+3 altri)
- `x.user.followers.verified` — List a user's verified followers → `getxapi.x.user.followers.verified` $0.00033
- `x.user.following` — List accounts a user follows → `getxapi.x.user.following` $0.00033 (+3 altri)
- `x.user.liked_posts` — List posts a user has liked → `x.get-users-liked-posts` $0.005/post
- `x.user.list_memberships` — List the lists a user belongs to → `x.get-users-list-memberships` $0.005/riga
- `x.user.media` — List a user's media posts → `getxapi.x.user.media` $0.00033 (+1 altri)
- `x.user.mentions` — List posts mentioning a user → `x.get-users-mentions` $0.005/post
- `x.user.mute` — Mute a user → `x.unmute-user` $0.005 (+1 altri)
- `x.user.muting` — List accounts you've muted → `x.get-users-muting` $0.001/riga
- `x.user.owned_lists` — List lists a user owns → `x.get-users-owned-lists` $0.005/riga
- `x.user.pinned_lists` — List a user's pinned lists → `x.get-users-pinned-lists` $0.005/riga
- `x.user.posts` — List a user's recent posts → `treg.x.user.posts` $0.00033 (+9 altri)
- `x.user.profile` — Get a user's public profile → `treg.x.user.profile` $0.00019 (+13 altri)
- `x.user.replies` — List a user's replies to others → `tikhub.x.twitter-web-fetch-user-tweet-replies` $0.001
- `x.user.reposts_of_me` — List reposts of your posts → `x.get-users-reposts-of-me` $0.005/post
- `x.user.status` — Check whether an account is alive, suspended or gone → `getxapi.x.user.status` $0.00033
- `x.user.timeline` — Get your home timeline → `getxapi.x.user.timeline` $0.00099 (+1 altri)

## ★ Reddit (`reddit`, Social)

- `reddit.comment.replies` — List a comment's replies → `tikhub.x.reddit-app-fetch-comment-replies` $0.001
- `reddit.feed.games` — Browse the games feed → `tikhub.x.reddit-app-fetch-games-feed` $0.001
- `reddit.feed.news` — Browse the news feed → `tikhub.x.reddit-app-fetch-news-feed` $0.001
- `reddit.feed.popular` — Browse the popular front-page feed → `tikhub.x.reddit-app-fetch-popular-feed` $0.001
- `reddit.post.comments` — List a post's comments → `crawl4ai.reddit.post.comments` $0.0009 (+4 altri)
- `reddit.post.detail` — Get a post's content & stats → `treg.reddit.post.detail` $0.001 (+5 altri)
- `reddit.search.posts` — Search posts by keyword → `treg.reddit.search.posts` $0.0009 (+4 altri)
- `reddit.search.subreddits` — Search subreddits by name → `tikhub.x.reddit-app-fetch-search-typeahead` $0.001
- `reddit.search.trending` — Get trending search topics → `tikhub.x.reddit-app-fetch-trending-searches` $0.001
- `reddit.subreddit.info` — Get a subreddit's profile & stats → `tikhub.x.reddit-app-fetch-subreddit-info` $0.001 (+1 altri)
- `reddit.subreddit.posts` — List a subreddit's posts → `treg.reddit.subreddit.posts` $0.0009 (+3 altri)
- `reddit.user.comments` — List a user's recent comments → `tikhub.x.reddit-app-fetch-user-comments` $0.001
- `reddit.user.posts` — List a user's recent posts → `crawl4ai.reddit.user.posts` $0.0009 (+1 altri)
- `reddit.user.profile` — Get a user's public profile → `tikhub.x.reddit-app-fetch-user-profile` $0.001

## ★ YouTube (`youtube`, Social)

- `youtube.channel.posts` — List a channel's community posts → `tikhub.x.youtube-web-v2-get-channel-community-posts` $0.001 (+1 altri)
- `youtube.channel.profile` — A channel's profile & lifetime stats → `treg.youtube.channel.profile` $0.00094 (+6 altri)
- `youtube.channel.shorts` — List a channel's Shorts → `tikhub.x.youtube-web-get-channel-short-videos` $0.001 (+2 altri)
- `youtube.channel.videos` — List a channel's videos → `treg.youtube.channel.videos` $0.0009 (+6 altri)
- `youtube.comment.replies` — List replies to a comment → `scrapecreators.v1-youtube-video-comment-replies` $0.00188 (+1 altri)
- `youtube.post.comments` — List a community post's comments → `tikhub.x.youtube-web-v2-get-post-comments` $0.001
- `youtube.post.detail` — Get a community post's content & stats → `tikhub.x.youtube-web-v2-get-post-detail` $0.001 (+1 altri)
- `youtube.search.channels` — Search channels by keyword → `tikhub.x.youtube-web-search-channel` $0.001 (+1 altri)
- `youtube.search.shorts` — Search Shorts by keyword → `tikhub.x.youtube-web-v2-get-shorts-search` $0.001 (+1 altri)
- `youtube.search.suggestions` — Get keyword search suggestions → `tikhub.x.youtube-web-v2-get-search-suggestions` $0.001
- `youtube.search.videos` — Search videos by keyword → `treg.youtube.search.videos` $0.00095 (+8 altri)
- `youtube.trending.videos` — List trending videos → `scrapecreators.v1-youtube-shorts-trending` $0.00188
- `youtube.video.captions` — Get a video's captions → `crawl4ai.youtube.video.captions` $0.00165 (+2 altri)
- `youtube.video.comments` — List a video's comments → `treg.youtube.video.comments` $0.0009 (+6 altri)
- `youtube.video.detail` — Get a video's metadata & stats → `treg.youtube.video.detail` $0.00099 (+7 altri)
- `youtube.video.related` — List videos related to a video → `tikhub.x.youtube-web-get-relate-video` $0.001 (+1 altri)
- `youtube.video.streams` — Get a video's playable stream URLs → `tikhub.x.youtube-web-v2-get-signed-stream-url` $0.001 (+2 altri)
- `youtube.video.thumbnail.set` — Set a video's custom thumbnail → `youtube.youtube.video.thumbnail.set` gratis
- `youtube.video.upload` — Upload a video to your channel → `youtube.youtube.video.upload` gratis

## ★ Apple App Store (`app-store`, Reviews & Apps)

- `app-store.app.detail` — One app on Apple's App Store → `crawl4ai.app-store.app.detail` $0.00015
- `app-store.product` — Get details of an App Store product → `litescrape.app_store.product` $0.00015
- `app-store.reviews` — List reviews for an App Store product → `litescrape.app_store.reviews` $0.00015
- `app-store.search.apps` — Search apps by keyword → `crawl4ai.app-store.search.apps` $0.00015 (+2 altri)

## ★ Google Play (`google-play`, Reviews & Apps)

- `google-play.app.detail` — One app on Google Play → `crawl4ai.google-play.app.detail` $0.00015
- `google-play.product` — Get details of a Google Play product → `litescrape.google_play.product` $0.00015
- `google-play.reviews` — List reviews for a Google Play product → `litescrape.google_play.reviews` $0.00015
- `google-play.search.apps` — Search apps by keyword → `litescrape.google_play.search.apps` $0.00015 (+1 altri)
- `google-play.search.books` — Search or browse Google Play books → `litescrape.google_play.search.books` $0.00015
- `google-play.search.games` — Search or browse Google Play games → `litescrape.google_play.search.games` $0.00015
- `google-play.search.movies` — Search or browse Google Play movies → `litescrape.google_play.search.movies` $0.00015

## ★ Trustpilot (`trustpilot`, Reviews & Apps)

- `trustpilot.business.reviews` — List a business's reviews → `crawl4ai.trustpilot.business.reviews` $0.00135 (+2 altri)
- `trustpilot.search.businesses` — Search business profiles by keyword → `dataforseo.x.business-data-trustpilot-search-task-post` $0.0015

## ★ Glassdoor (`glassdoor`, Reviews & Apps)

- `glassdoor.company.reviews` — Reviews of a company on Glassdoor → `crawl4ai.glassdoor.company.reviews` $0.00015
- `glassdoor.search.jobs` — Jobs on Glassdoor for a search → `crawl4ai.glassdoor.search.jobs` $0.00099

## ★ Crunchbase (`crunchbase`, Enrichment)

- `crunchbase.company.profile` — One company on Crunchbase → `crawl4ai.crunchbase.company.profile` $0.00064

## ★ AI Visibility / AEO (`ai-search`, SEO/AEO)

- `ai-search.brave.answer` — Get Brave's AI answer → `serpapi.brave-ai-mode` $0.015
- `ai-search.chatgpt.answer` — Get a ChatGPT answer → `dataforseo.x.ai-optimization-chat-gpt-llm-responses-live` $0.0292488
- `ai-search.chatgpt.scrape` — Scrape a live ChatGPT answer page for a keyword → `treg.ai-search.chatgpt.scrape` $0.0028 (+3 altri)
- `ai-search.chatgpt.scrape.task` — Queue a live ChatGPT answer scrape and read it when it is ready → `cloro.ai-search.chatgpt.scrape.task` $0.002
- `ai-search.chatgpt.shopping` — Scrape the shopping cards and sponsored ads on a live ChatGPT answer → `cloro.ai-search.chatgpt.shopping` $0.0036
- `ai-search.claude.answer` — Get a Claude answer → `dataforseo.x.ai-optimization-claude-llm-responses-live` $0.0245
- `ai-search.doubao.answer` — Get a Doubao answer → `justoneapi.llm-doubao-answer-v1` ?
- `ai-search.gemini.answer` — Get a Gemini answer → `dataforseo.x.ai-optimization-gemini-llm-responses-live` $0.036256
- `ai-search.gemini.scrape` — Scrape a live Gemini answer page for a keyword → `treg.ai-search.gemini.scrape` $0.0024 (+2 altri)
- `ai-search.keywords.volume` — Get AI-tool search volume for keywords → `dataforseo.x.ai-optimization-ai-keyword-data-keywords-search-volume-live` $0.0102
- `ai-search.mentions.historical` — Get monthly history of brand mentions → `dataforseo.x.ai-optimization-llm-mentions-historical-live` $0.101
- `ai-search.mentions.multi_target` — Compare mention metrics across targets → `dataforseo.x.ai-optimization-llm-mentions-multi-target-metrics-live` $0.104
- `ai-search.mentions.search` — Search individual AI answer mentions → `dataforseo.x.ai-optimization-llm-mentions-search-mentions-live` $0.103
- `ai-search.mentions.summary` — Aggregate mention metrics for a target → `dataforseo.x.ai-optimization-llm-mentions-target-metrics-lite-live` $0.101 (+1 altri)
- `ai-search.mentions.timeseries_delta` — Get mention change between two dates → `dataforseo.x.ai-optimization-llm-mentions-timeseries-delta-live` $0.105
- `ai-search.mentions.timeseries_new_lost` — List new and lost mentions over time → `dataforseo.x.ai-optimization-llm-mentions-timeseries-new-lost-live` $0.105
- `ai-search.mentions.top_brand_categories` — List top mentioned brand categories → `dataforseo.x.ai-optimization-llm-mentions-top-mentioned-brand-categories-lite-live` $0.103 (+1 altri)
- `ai-search.mentions.top_brands` — List top mentioned brands → `dataforseo.x.ai-optimization-llm-mentions-top-mentioned-brands-lite-live` $0.103 (+1 altri)
- `ai-search.mentions.top_domains` — List top mentioned domains → `dataforseo.x.ai-optimization-llm-mentions-top-mentioned-domains-lite-live` $0.103 (+1 altri)
- `ai-search.mentions.top_pages` — List top mentioned pages → `dataforseo.x.ai-optimization-llm-mentions-top-mentioned-pages-lite-live` $0.103 (+1 altri)
- `ai-search.meta_ai.scrape` — Scrape a live Meta AI answer page for a keyword → `cloro.ai-search.meta_ai.scrape` $0.0024
- `ai-search.perplexity.answer` — Get a Perplexity answer → `dataforseo.x.ai-optimization-perplexity-llm-responses-live` $0.005861

## ★ Image generation (`image-gen`, AI generation)

- `image-gen.flux-schnell.from_text` — Generate images with FLUX Schnell → `replicate.image-gen.flux-schnell` $0.012/None
- `image-gen.gemini-3-1-flash-image.generate` — Gemini 3.1 Flash Image (Nano Banana 2) → `google-ai.image-gen.gemini-3-1-flash-image` $0.165/None
- `image-gen.gemini-3-1-flash-lite-image.generate` — Gemini 3.1 Flash Lite Image (Nano Banana 2 Lite) → `google-ai.image-gen.gemini-3-1-flash-lite-image` $0.04/None
- `image-gen.gemini-3-pro-image.generate` — Gemini 3 Pro Image → `reapi.image-gen.gemini-3-pro-image` $0.034/None (+3 altri)
- `image-gen.gemini-nano-banana-2-1.generate` — Nano Banana 2.1 → `replicate.image-gen.nano-banana-2-1` $0.1135/None (+1 altri)
- `image-gen.gemini-nano-banana-3.generate` — Nano Banana 3 → `google-ai.image-gen.gemini-nano-banana-3` $0.4/None
- `image-gen.gpt-image-2-5.generate` — GPT Image 2.5 → `piapi.image-gen.gpt-image-2-5` $0.161/None (+3 altri)
- `image-gen.gpt-image-2.generate` — GPT Image 2 → `reapi.image-gen.gpt-image-2` $0.081/None (+2 altri)
- `image-gen.image-01.from_text` — Generate images with MiniMax image-01 → `minimax.image-gen.from_text` $0.0315/None

## ★ Video generation (`video-gen`, AI generation)

- `video-gen.h3.generate` — Generate an H3 (Hailuo 3) video from text, optionally with first/last frame images → `minimax.video-gen.h3.generate` $1.96/None
- `video-gen.hailuo.from_image` — Animate an image into a Hailuo video → `minimax.video-gen.from_image` $0.56/None
- `video-gen.hailuo.from_text` — Generate a Hailuo video from a text prompt → `minimax.video-gen.from_text` $0.56/None
- `video-gen.seedance-1-lite.from_text` — Generate a Seedance 1 Lite video from text or an image → `replicate.video-gen.seedance-1-lite` $0.864/None
- `video-gen.seedance-2-5-unrestricted.generate` — Seedance 2.5 (Less Restriction) → `reapi.video-gen.seedance-2-5.unrestricted` $13.87/None (+1 altri)
- `video-gen.seedance-2-5.generate` — Seedance 2.5 → `openrouter.video-gen.seedance-2-5` $6.94/None (+2 altri)
- `video-gen.veo-3-1-fast.generate` — Generate a Veo 3.1 Fast video from text, optionally from a starting image → `replicate.video-gen.veo-3.1-fast` $1.2/None
- `video-gen.wan-3-0.from_image` — Animate an image into a Wan 3.0 video → `openrouter.video-gen.wan-3-0.from_image` $6/None
- `video-gen.wan-3-0.from_text` — Generate a Wan 3.0 video from a text prompt → `openrouter.video-gen.wan-3-0.from_text` $6/None

## ★ Voice generation (`voice-gen`, AI generation)

- `voice-gen.fishaudio.s2-1-pro.generate` — Generate speech with Fish Audio S2.1 Pro → `fishaudio.tts.s2-1-pro` $1.5e-05/utf8_byte
- `voice-gen.gemini-3-8-flash-lite-tts.generate` — Gemini 3.8 Flash-Lite TTS → `google-ai.voice-gen.gemini-3-8-flash-lite-tts` $0.035
- `voice-gen.gemini-3-8-flash-tts.generate` — Gemini 3.8 Flash TTS → `google-ai.voice-gen.gemini-3-8-flash-tts` $0.05
- `voice-gen.speech-2-8-hd.generate` — MiniMax Speech 2.8 HD → `minimax.voice-gen.speech-2-8-hd` $0.0001/character
- `voice-gen.speech-2-8-turbo.generate` — MiniMax Speech 2.8 Turbo → `minimax.voice-gen.speech-2-8-turbo` $6e-05/character

## AI judgment (`ai-judge`, AI generation)

- `ai-judge.decide` — Judge evidence: a label with probabilities, a rubric score, or a yes/no probability → `openrouter.ai-judge.decide` $0.0005 (+2 altri)

## Music generation (`music-gen`, AI generation)

- `music-gen.lyria-3-5.generate` — Lyria 3.5 (full song) → `google-ai.music-gen.lyria-3-5` $0.08
- `music-gen.lyria-3-clip.generate` — Lyria 3 Clip (30-second clip) → `google-ai.music-gen.lyria-3-clip` $0.04

## Video understanding (`video-understand`, AI generation)

- `video-understand.gemini-3-8-flash.generate` — Gemini 3.8 Flash (video understanding) → `google-ai.video-understand.gemini-3-8-flash` $0.1

## Cross-platform ads & advertiser intelligence (`ads`, Advertising)

- `ads.advertiser.compare` — Compare two advertisers' positioning and presence → `upspring.ads.advertiser.compare` $0.3725
- `ads.advertiser.detail` — Get one advertiser's brief, including spend and traffic tiers → `upspring.ads.advertiser.detail` $0.3725
- `ads.advertiser.request` — Request an advertiser by id and learn whether it is ready or still refreshing → `upspring.ads.advertiser.request` gratis
- `ads.advertiser.resolve` — Resolve one advertiser from a website domain → `upspring.ads.advertiser.resolve` $0.3725
- `ads.advertiser.search` — List or filter advertisers by spend and traffic tiers, growth, and how they sell → `upspring.ads.advertiser.search` $0.0745
- `ads.advertiser.similar` — Find lookalike advertisers by customers or by profile → `upspring.ads.advertiser.similar` $0.0745
- `ads.detail` — Get one ad's processed detail → `upspring.ads.detail` $0.2235
- `ads.landing_page.detail` — Get one landing page's detail → `upspring.ads.landing_page.detail` $0.2235
- `ads.landing_page.list` — List landing pages that ads send traffic to → `upspring.ads.landing_page.list` $0.0745
- `ads.landing_page.list.by_advertiser` — List one advertiser's landing pages → `upspring.ads.landing_page.list.by_advertiser` $0.0745
- `ads.search` — Search or list live ads across platforms, with processed ad text → `upspring.ads.search` $0.0745
- `ads.similar` — Find ads similar to one ad, from the same advertiser and from others in the vertical → `upspring.ads.similar` $0.0745
- `ads.taxonomy.categories` — Get one vertical's categories and dimension vocabularies → `upspring.ads.taxonomy.categories` gratis
- `ads.taxonomy.verticals` — List verticals and categories used as filters → `upspring.ads.taxonomy.verticals` gratis

## Xingtu — Douyin's creator marketplace (influencer rates, audience data) (`douyin-xingtu`, Advertising)

- `douyin-xingtu.activities` — Browse IP marketing activities → `tikhub.x.douyin-xingtu-v2-get-ip-activity-detail` $0.001 (+1 altri)
- `douyin-xingtu.creator.audience` — Get a creator's audience & follower demographics → `justoneapi.douyin-xingtu-gwdata-sp-author-audience-distribution-v1` $0.02214 (+1 altri)
- `douyin-xingtu.creator.channel_stats` — Get a creator's per-channel stats → `justoneapi.douyin-xingtu-gwauthor-get-author-platform-channel-info-v2-v1` $0.02214
- `douyin-xingtu.creator.comment_keywords` — List a creator's top comment keywords → `justoneapi.douyin-xingtu-gwdata-get-author-hot-comment-tokens-v1` $0.02214
- `douyin-xingtu.creator.commerce_seeding` — Get a creator's commerce-seeding baseline → `justoneapi.douyin-xingtu-gwaggregator-get-author-commerce-seed-base-info-v1` $0.02214
- `douyin-xingtu.creator.commerce_spread` — Get a creator's commerce spread metrics → `justoneapi.douyin-xingtu-gwaggregator-get-author-commerce-spread-info-v1` $0.02214
- `douyin-xingtu.creator.content_keywords` — List a creator's top content keywords → `justoneapi.douyin-xingtu-gwgauthor-get-author-content-hot-keywords-v1` $0.02214
- `douyin-xingtu.creator.contract_stats` — Get a creator's contract baseline stats → `justoneapi.douyin-xingtu-gwaggregator-get-author-contract-base-info` $0.02214
- `douyin-xingtu.creator.conversion` — Get a creator's conversion analysis → `justoneapi.douyin-xingtu-gwdata-sp-get-author-convert-ability-v1` $0.02214
- `douyin-xingtu.creator.conversion_items` — List a creator's converting videos & products → `justoneapi.douyin-xingtu-gwdata-sp-get-author-convert-videos-or-products-v1` $0.02214
- `douyin-xingtu.creator.cost_performance` — Get a creator's cost-performance metrics → `justoneapi.douyin-xingtu-gwdata-sp-author-cp-info-v1` $0.02214
- `douyin-xingtu.creator.follower_trend` — Get a creator's daily follower trend → `justoneapi.douyin-xingtu-gwdata-sp-get-author-daily-fans-v1` $0.02214
- `douyin-xingtu.creator.funnel` — Get a creator's marketing-funnel metrics → `justoneapi.douyin-xingtu-gwdata-sp-author-link-struct-v1` $0.02214 (+1 altri)
- `douyin-xingtu.creator.keywords` — Get a creator's hot content & comment keywords → `tikhub.x.douyin-xingtu-v2-get-author-content-hot-keywords` $0.001 (+1 altri)
- `douyin-xingtu.creator.live_audience` — Get a creator's live watch distribution → `justoneapi.douyin-xingtu-gwaggregator-get-author-live-watch-distribution-v1` $0.02214
- `douyin-xingtu.creator.live_stats` — Get a creator's live-stream statistics → `justoneapi.douyin-xingtu-gwaggregator-get-author-live-statistics-v1` $0.02214
- `douyin-xingtu.creator.order_experience` — Get a creator's order-experience record → `justoneapi.douyin-xingtu-gwaggregator-get-author-order-experience-v1` $0.02214
- `douyin-xingtu.creator.pricing` — Get a creator's ad rates → `justoneapi.douyin-xingtu-gwauthor-get-author-marketing-info-v1` $0.02214
- `douyin-xingtu.creator.profile` — Get a creator's marketplace profile → `tikhub.x.douyin-xingtu-v2-get-author-local-info` $0.001 (+6 altri)
- `douyin-xingtu.creator.spread` — Get a creator's content spread metrics → `justoneapi.douyin-xingtu-gwdata-sp-get-author-spread-info-v1` $0.0738
- `douyin-xingtu.creator.tags` — Get a creator's content tags → `justoneapi.douyin-xingtu-gwaggregator-get-author-tags-v1` $0.02214
- `douyin-xingtu.creator.touchpoints` — Get audience touchpoint distribution → `justoneapi.douyin-xingtu-gwdata-sp-author-touch-distribution-v1` $0.02214
- `douyin-xingtu.creator.video_distribution` — Get a creator's video content mix → `justoneapi.douyin-xingtu-gwdata-sp-author-video-distribution-v1` $0.02214
- `douyin-xingtu.creator.videos` — List a creator's videos → `tikhub.x.douyin-xingtu-v2-get-author-show-items` $0.001 (+3 altri)
- `douyin-xingtu.rankings` — Browse creator ranking boards → `tikhub.x.douyin-xingtu-v2-get-playlet-actor-rank-catalog` $0.001 (+3 altri)
- `douyin-xingtu.search.creators` — Search creators by keyword & filters → `justoneapi.douyin-xingtu-gwgsearch-search-for-author-square-v1` $0.0738
- `douyin-xingtu.trends.content_guide` — Get content trend guidance → `tikhub.x.douyin-xingtu-v2-get-content-trend-guide` $0.001
- `douyin-xingtu.video.report` — Get a sponsored video's performance report → `justoneapi.douyin-xingtu-gwdata-sp-item-report-detail-v1` $0.02214 (+2 altri)

## Google Tag Manager (`google-tag-manager`, Advertising)

- `google-tag-manager.accounts` — List the Tag Manager accounts you can access → `google-tag-manager.accounts` gratis
- `google-tag-manager.containers` — List containers in an account → `google-tag-manager.containers` gratis
- `google-tag-manager.live_version` — Inspect a container's live version → `google-tag-manager.live-version` gratis
- `google-tag-manager.tags` — List tags in a workspace → `google-tag-manager.tags` gratis
- `google-tag-manager.version.create` — Create a version from a workspace → `google-tag-manager.version-create` gratis
- `google-tag-manager.version.publish` — Publish a container version → `google-tag-manager.version-publish` gratis
- `google-tag-manager.workspace.sync` — Sync a workspace with the latest container version → `google-tag-manager.workspace-sync` gratis
- `google-tag-manager.workspaces` — List workspaces in a container → `google-tag-manager.workspaces` gratis

## Microsoft Advertising (Bing Ads) (`microsoft-ads`, Advertising)

- `microsoft-ads.adgroups` — List ad groups with bids & status → `microsoft-ads.adgroups` gratis
- `microsoft-ads.ads` — List ads with headlines & URLs → `microsoft-ads.ads` gratis
- `microsoft-ads.keywords` — List keywords with match types & bids → `microsoft-ads.keywords` gratis
- `microsoft-ads.query` — Query your campaigns & performance → `microsoft-ads.query` gratis

## Pinterest Ads (`pinterest-ads`, Advertising)

- `pinterest-ads.accounts` — List the ad accounts you can access → `pinterest-ads.accounts` gratis
- `pinterest-ads.adgroups` — List ad groups with budgets & targeting → `pinterest-ads.adgroups` gratis
- `pinterest-ads.ads` — List ads with their promoted Pins → `pinterest-ads.ads` gratis
- `pinterest-ads.campaign.analytics` — Spend & performance per campaign → `pinterest-ads.campaign.analytics` gratis
- `pinterest-ads.campaigns` — List campaigns with objective & budget → `pinterest-ads.campaigns` gratis
- `pinterest-ads.query` — Query your campaigns & analytics → `pinterest-ads.query` gratis

## QQ Huxuan — Tencent's creator marketplace (`qq-huxuan`, Advertising)

- `qq-huxuan.channels_creator.profile` — Get a Video Account creator's profile → `justoneapi.qq-huxuan-cgi-bin-advertiser-finder-publisher-detail-v1` $0.04428
- `qq-huxuan.channels_creator.search` — Search Video Account creators → `justoneapi.qq-huxuan-cgi-bin-advertiser-finder-publisher-search-v1` $0.0738
- `qq-huxuan.channels_creator.videos` — List a Video Account creator's videos → `justoneapi.qq-huxuan-cgi-bin-advertiser-finder-publisher-get-finder-video-show-v1` $0.0738
- `qq-huxuan.mp_creator.articles` — List an Official Account creator's articles → `justoneapi.qq-huxuan-cgi-bin-advertiser-mp-publisher-get-user-articles-v1` $0.0738
- `qq-huxuan.mp_creator.profile` — Get an Official Account creator's profile → `justoneapi.qq-huxuan-cgi-bin-advertiser-mp-publisher-detail-v1` $0.04428
- `qq-huxuan.mp_creator.search` — Search Official Account creators → `justoneapi.qq-huxuan-cgi-bin-advertiser-mp-publisher-search-v1` $0.0738

## Snapchat Ads (`snapchat-ads`, Advertising)

- `snapchat-ads.accounts` — List the ad accounts you can access → `snapchat-ads.accounts` gratis
- `snapchat-ads.ads` — List ads with their creatives → `snapchat-ads.ads` gratis
- `snapchat-ads.campaign.stats` — Spend, impressions & swipes per campaign → `snapchat-ads.campaign.stats` gratis
- `snapchat-ads.campaigns` — List campaigns with status & budget → `snapchat-ads.campaigns` gratis
- `snapchat-ads.organizations` — List the organizations you belong to → `snapchat-ads.organizations` gratis
- `snapchat-ads.query` — Query your campaigns & stats → `snapchat-ads.query` gratis

## TikTok Ads (`tiktok-ads`, Advertising)

- `tiktok-ads.accounts` — List the ad accounts you can access → `tiktok-ads.accounts` gratis
- `tiktok-ads.adgroups` — List ad groups with targeting & bids → `tiktok-ads.adgroups` gratis
- `tiktok-ads.ads` — List ads with creatives & landing pages → `tiktok-ads.ads` gratis
- `tiktok-ads.campaigns` — List campaigns with objective & budget → `tiktok-ads.campaigns` gratis
- `tiktok-ads.library.ad.analytics` — Get engagement analytics for a public ad → `tikhub.x.tiktok-ads-get-ad-interactive-analysis` $0.001 (+2 altri)
- `tiktok-ads.library.ad.detail` — Get a public ad's full detail → `tikhub.x.tiktok-ads-get-ads-detail` $0.001 (+1 altri)
- `tiktok-ads.library.search` — Search publicly running ads by advertiser → `tikhub.x.tiktok-ads-search-ads` $0.001 (+3 altri)
- `tiktok-ads.library.top_ads` — Browse top-performing public ads → `tikhub.x.tiktok-ads-get-recommended-ads` $0.001 (+1 altri)
- `tiktok-ads.query` — Query your campaigns & reporting → `tiktok-ads.query` gratis

## UGC clips (`ugc`, Advertising)

- `ugc.clip.detail` — Get a UGC clip's details & price → `dansugc.ugc.clip.detail` gratis
- `ugc.clips.purchase` — License UGC clips and get their download links → `dansugc.ugc.clips.purchase` $11/item
- `ugc.clips.search` — Search licensable UGC clips → `dansugc.ugc.clips.search` gratis

## Pugongying — Xiaohongshu's creator marketplace (`xiaohongshu-pugongying`, Advertising)

- `xiaohongshu-pugongying.creator.audience` — Get a creator's audience demographics → `tikhub.x.xiaohongshu-pgy-get-blogger-fans-profile` $0.02 (+2 altri)
- `xiaohongshu-pugongying.creator.cost_effectiveness` — Get a creator's cost-effectiveness analysis → `justoneapi.xiaohongshu-pgysolar-kol-datav2-costeffective-v1` $0.02214
- `xiaohongshu-pugongying.creator.fans_history` — Get a creator's follower growth history → `tikhub.x.xiaohongshu-pgy-get-blogger-fans-history` $0.02 (+1 altri)
- `xiaohongshu-pugongying.creator.fans_summary` — Get a creator's fan growth rate & engagement summary → `tikhub.x.xiaohongshu-pgy-get-blogger-fans-summary` $0.02
- `xiaohongshu-pugongying.creator.notes` — List a creator's notes → `tikhub.x.xiaohongshu-pgy-get-blogger-notes` $0.02 (+2 altri)
- `xiaohongshu-pugongying.creator.performance` — Get a creator's note performance metrics → `tikhub.x.xiaohongshu-pgy-get-blogger-core-data` $0.02 (+5 altri)
- `xiaohongshu-pugongying.creator.profile` — Get a creator's profile & pricing → `tikhub.x.xiaohongshu-pgy-get-blogger-detail` $0.02 (+1 altri)
- `xiaohongshu-pugongying.creator.similar` — Find creators similar to one → `justoneapi.xiaohongshu-pgysolar-kol-get-similar-kol-v1` $0.02214
- `xiaohongshu-pugongying.creator.tags` — List a creator's content & feature tags → `justoneapi.xiaohongshu-pgysolar-kol-datav2-kolcontenttags-v1` $0.02214 (+1 altri)
- `xiaohongshu-pugongying.note.detail` — Get a note's marketplace stats → `tikhub.x.xiaohongshu-pgy-get-note-detail` $0.02 (+1 altri)
- `xiaohongshu-pugongying.search.creators` — Search creators with marketplace filters → `tikhub.x.xiaohongshu-pgy-get-blogger-list` $0.02 (+1 altri)
- `xiaohongshu-pugongying.search.notes` — Search marketplace notes by keyword → `justoneapi.xiaohongshu-pgypgy-content-square-search-note-v2-v1` $0.02214

## Hacker News (`hackernews`, Community)

- `hackernews.jobs.hiring` — Hacker News: who is hiring, by keyword → `crawl4ai.hackernews.jobs.hiring` $0.00015
- `hackernews.search.stories` — Search Hacker News → `crawl4ai.hackernews.search.stories` $0.00099
- `hackernews.stories.front` — Hacker News: front page stories → `crawl4ai.hackernews.stories.front` $0.00099

## Indeed (`indeed`, Community)

- `indeed.search.jobs` — Indeed job search results → `crawl4ai.indeed.search.jobs` $0.00165

## Product Hunt (`producthunt`, Community)

- `producthunt.launches.today` — Product Hunt: today's launches → `crawl4ai.producthunt.launches.today` $0.00099
- `producthunt.launches.today_detailed` — Product Hunt: today's launches, enriched from each product page → `crawl4ai.producthunt.launches.today_detailed` $0.00099
- `producthunt.product.detail` — Product Hunt: one product → `crawl4ai.producthunt.product.detail` $0.00099

## Remote OK (`remoteok`, Community)

- `remoteok.search.jobs` — Remote jobs from Remote OK → `crawl4ai.remoteok.search.jobs` $0.00099

## Slack (`slack`, Community)

- `slack.channel.info` — Get a channel's topic & member count → `slack.slack.channel.info` gratis
- `slack.channels.list` — List your workspace's channels → `slack.slack.channels.list` gratis
- `slack.message.send` — Post a message to a channel → `slack.slack.message.send` gratis
- `slack.messages.history` — Read a channel's recent messages → `slack.slack.messages.history` gratis
- `slack.reaction.add` — React to a message with an emoji → `slack.slack.reaction.add` gratis
- `slack.thread.replies` — Read a thread's replies → `slack.slack.thread.replies` gratis
- `slack.user.profile` — Get a member's profile → `slack.slack.user.profile` gratis
- `slack.users.list` — List your workspace's members → `slack.slack.users.list` gratis

## Telegram (`telegram`, Community)

- `telegram.channel.info` — Get a channel's profile & stats → `tikhub.x.telegram-web-fetch-channel-info` $0.001 (+1 altri)
- `telegram.channel.posts` — List a channel's recent posts → `crawl4ai.telegram.channel.posts` $0.0009 (+1 altri)
- `telegram.channel.search` — Search a channel's posts by keyword → `tikhub.x.telegram-web-fetch-channel-search` $0.001
- `telegram.channel.similar` — Find channels similar to a given channel → `tikhub.x.telegram-web-fetch-similar-channels` $0.001
- `telegram.post.comments` — List a post's comments → `tikhub.x.telegram-web-fetch-post-comments` $0.001
- `telegram.post.detail` — Get a post's content & stats → `tikhub.x.telegram-web-fetch-post-detail` $0.001

## We Work Remotely (`weworkremotely`, Community)

- `weworkremotely.search.jobs` — Remote jobs from We Work Remotely → `crawl4ai.weworkremotely.search.jobs` $0.00074

## GitHub (`github`, Developer)

- `github.repo.files` — Files of a GitHub repository → `crawl4ai.github.repo.files` $0.00099
- `github.repo.issues` — Issues of a GitHub repository → `crawl4ai.github.repo.issues` $0.00099
- `github.repo.profile` — Get a repository's public metadata → `crawl4ai.github.repo.profile` $0.00165 (+1 altri)
- `github.trending.developers` — List trending developers → `scrapecreators.v1-github-trending-developers` $0.00188
- `github.trending.repositories` — List trending repositories → `crawl4ai.github.trending.repositories` $0.00165 (+1 altri)
- `github.user.activity` — Get a user's contribution activity → `scrapecreators.v1-github-user-activity` $0.00188
- `github.user.contributions` — Get a user's contribution graph → `scrapecreators.v1-github-user-contributions` $0.00188
- `github.user.followers` — List a user's followers → `scrapecreators.v1-github-user-followers` $0.00188
- `github.user.following` — List accounts a user follows → `scrapecreators.v1-github-user-following` $0.00188
- `github.user.profile` — Get a user's public profile → `scrapecreators.v1-github-user` $0.00188
- `github.user.pull_requests` — Search a user's pull requests → `scrapecreators.v1-github-user-pull-requests` $0.00188
- `github.user.repos` — List a user's public repositories → `scrapecreators.v1-github-user-repositories` $0.00188

## Package registries (`packages`, Developer)

- `packages.package.info` — Facts about a package (npm, PyPI, crates.io) → `crawl4ai.packages.package.info` $0.00099

## Stack Overflow (`stackoverflow`, Developer)

- `stackoverflow.search.questions` — Stack Overflow questions by tag → `crawl4ai.stackoverflow.search.questions` $0.00099

## 1688 (Alibaba wholesale) (`1688`, E-commerce)

- `1688.item.detail` — Get a wholesale listing's detail → `justoneapi.1688-get-item-detail-v1` $0.01476
- `1688.search.items` — Search wholesale listings by keyword → `justoneapi.1688-search-item-list-v1` $0.01476

## Amazon (`amazon`, E-commerce)

- `amazon.bestsellers.list` — List best sellers in a category → `justoneapi.amazon-get-best-sellers-v1` $0.01476
- `amazon.product.detail` — Get a product's detail by ASIN → `treg.amazon.product.detail` $0.00146 (+4 altri)
- `amazon.product.reviews` — Reviews of an Amazon product → `treg.amazon.product.reviews` $0.00015 (+1 altri)
- `amazon.product.sellers` — List the sellers offering a product by ASIN → `dataforseo.x.merchant-amazon-sellers-live-advanced` $0.0033
- `amazon.product.variants` — List every ASIN variation of a product → `dataforseo.x.merchant-amazon-asin-live-advanced` $0.005
- `amazon.search.products` — Search products by keyword → `treg.amazon.search.products` $0.0135 (+3 altri)

## Beike / Lianjia (Chinese property listings) (`beike`, E-commerce)

- `beike.community.list` — List residential communities → `justoneapi.beike-community-list-v1` ?
- `beike.listing.detail` — Get a resale listing's detail → `justoneapi.beike-ershoufang-detail-v1` ?
- `beike.listing.list` — List resale housing listings → `justoneapi.beike-get-ershoufang-list-v1` ?

## Dewu / Poizon (`dewu`, E-commerce)

- `dewu.search.items` — Search products by keyword → `justoneapi.dewu-search-item-list-v1` ?

## Douyin e-commerce (product and shop data) (`douyin-shop`, E-commerce)

- `douyin-shop.item.comments` — List a product's customer comments → `justoneapi.douyin-ec-get-item-comments-v1` $0.01476
- `douyin-shop.item.detail` — Get a product's details & sales stats → `justoneapi.douyin-ec-get-item-detail-v2` $0.01476
- `douyin-shop.item.skus` — List a product's SKUs & prices → `justoneapi.douyin-ec-get-item-sku-info-v1` $0.02952
- `douyin-shop.search.items` — Search products by keyword → `justoneapi.douyin-ec-search-item-list-v1` $0.02214
- `douyin-shop.shop.items` — List a shop's products → `justoneapi.douyin-ec-get-shop-item-list-v1` $0.01476

## eBay (`ebay`, E-commerce)

- `ebay.product.detail` — Get a product's detail by product ID → `crawl4ai.ebay.product.detail` $0.00135 (+2 altri)
- `ebay.search.products` — Search products by keyword → `serpapi.ebay-search` $0.015

## Etsy (`etsy`, E-commerce)

- `etsy.search.products` — Etsy search results → `crawl4ai.etsy.search.products` $0.00099

## Home Depot (`home-depot`, E-commerce)

- `home-depot.products.search` — Search Home Depot products by keyword → `serpapi.home-depot-search` $0.015

## JD.com (`jd`, E-commerce)

- `jd.item.comments` — List a product's customer reviews → `justoneapi.jd-get-item-comments-v2` $0.02214 (+1 altri)
- `jd.item.detail` — Get a product's details & stats → `justoneapi.jd-get-item-detail-v1` $0.02952
- `jd.item.price` — Get a product's current price → `justoneapi.jd-get-item-price-v1` $0.017712
- `jd.search.items` — Search products by keyword → `justoneapi.jd-search-item-list-v1` $0.02214 (+1 altri)

## Lazada (`lazada`, E-commerce)

- `lazada.search.products` — Search Lazada products by keyword across Southeast Asia (SG, MY, VN, TH, PH, ID) → `apify.lazada.search.products` $0.005/riga

## Shopify stores (`shopify`, E-commerce)

- `shopify.store.products` — Products of a Shopify store → `crawl4ai.shopify.store.products` $0.00079

## Steam (`steam`, E-commerce)

- `steam.app.detail` — A Steam game's price, reviews and facts → `crawl4ai.steam.app.detail` $0.00099

## Taobao / Tmall (`taobao`, E-commerce)

- `taobao.item.detail` — Get a product's details & prices → `justoneapi.taobao-get-item-detail-v5` $0.02214 (+4 altri)
- `taobao.item.feed` — List a product's social feed → `justoneapi.taobao-get-social-feed-v1` $0.02214
- `taobao.search.items` — Search products by keyword → `justoneapi.taobao-search-item-list-v1` $0.02214
- `taobao.shop.items` — List a shop's products → `justoneapi.taobao-get-shop-item-list-v1` $0.02214 (+1 altri)

## TikTok Shop (`tiktok-shop`, E-commerce)

- `tiktok-shop.categories` — List product categories → `tikhub.x.tiktok-shop-web-fetch-products-category-list` $0.001
- `tiktok-shop.category.products` — List products in a category → `tikhub.x.tiktok-shop-web-fetch-products-by-category-id` $0.001
- `tiktok-shop.product.detail` — Get a product's full detail → `crawl4ai.tiktok-shop.product.detail` $0.0009 (+3 altri)
- `tiktok-shop.product.reviews` — List a product's reviews → `tikhub.x.tiktok-shop-web-fetch-product-reviews-v2` $0.001 (+1 altri)
- `tiktok-shop.search.products` — Search products by keyword → `tikhub.x.tiktok-shop-web-fetch-search-products-list` $0.001 (+4 altri)
- `tiktok-shop.shop.products` — List a shop's products → `tikhub.x.tiktok-shop-web-fetch-seller-products-list` $0.001 (+2 altri)

## Walmart (`walmart`, E-commerce)

- `walmart.product.detail` — Get a product's detail by ID → `crawl4ai.walmart.product.detail` $0.00135 (+2 altri)
- `walmart.product.reviews` — List a product's reviews → `brightdata.walmart-reviews` $0.0015/riga
- `walmart.search.products` — Search products by keyword → `serpapi.walmart-search` $0.015
- `walmart.seller.profile` — One Walmart Marketplace seller → `crawl4ai.walmart.seller.profile` $0.00099

## Xianyu / Goofish (Alibaba second-hand) (`xianyu`, E-commerce)

- `xianyu.item.detail` — Get a second-hand listing's detail → `justoneapi.xianyu-get-item-detail-v1` $0.02952
- `xianyu.search.items` — Search second-hand listings by keyword → `justoneapi.xianyu-search-item-list-v1` $0.02952

## Zillow (`zillow`, E-commerce)

- `zillow.property.detail` — One Zillow home → `crawl4ai.zillow.property.detail` $0.00229

## Creators & influencers (`creators`, Enrichment)

- `creators.analytics` — Get a creator's performance analytics and audience → `influencersclub.creators.enrich.analytics` $0.4784 (+1 altri)
- `creators.audience.overlap` — Compare audience overlap between creators → `influencersclub.creators.audience.overlap` $0.598
- `creators.enrich.by_email` — Find the creator behind an email address → `influencersclub.creators.enrich.email` $0.0299
- `creators.lookalike` — Find creators similar to a reference creator → `leewou.creators.lookalike` $0.007/riga (+1 altri)
- `creators.post.details` — Get one post's data, comments or transcript → `leewou.creators.post.details` $0.014 (+3 altri)
- `creators.posts` — List a creator's recent posts with engagement → `influencersclub.creators.posts` $0.01794
- `creators.profile` — Get a creator's profile, contacts and stats → `influencersclub.creators.enrich.raw` $0.01794 (+4 altri)
- `creators.search` — Find influencers & creators by niche, country, followers & engagement on Instagram, TikTok, YouTube → `leewou.creators.search` $0.007/riga (+2 altri)
- `creators.socials.connected` — List a creator's accounts on other platforms → `scrapecreators.creators.socials.connected` $0.0188 (+1 altri)

## Jobs & salaries (`jobs`, Enrichment)

- `jobs.match` — Find open jobs that match a resume or candidate profile → `hirebase.jobs.match` $0.0015/riga
- `jobs.salary.benchmark` — Salary range for a job title in a place, from posted pay → `treg.jobs.salary.benchmark` $0.00588 (+3 altri)

## Crypto Market Data (`crypto`, Market data)

- `crypto.coin.profile` — Full profile and market stats for one coin → `coingecko.coins.get` ?
- `crypto.exchanges.list` — Crypto exchanges with volume and trust score → `coingecko.exchanges` ?
- `crypto.market.global` — Global crypto market statistics → `coingecko.global` ?
- `crypto.market.rankings` — Top coins by market cap, with market data → `crawl4ai.crypto.market.rankings` $0.00025 (+1 altri)
- `crypto.market.trending` — Coins trending right now → `coingecko.search.trending` ?
- `crypto.price.currencies` — Quote currencies you can price against → `coingecko.simple.supported-currencies` ?
- `crypto.price.current` — Live crypto prices in any currency → `coingecko.simple.price` ?
- `crypto.price.history` — Historical prices and volumes for a coin → `tiingo.crypto.prices` gratis (+2 altri)
- `crypto.price.ohlc` — OHLC candles for a coin → `coingecko.coins.ohlc` ?
- `crypto.search` — Search coins, exchanges and categories → `valyu.crypto.search` $0.06 (+1 altri)

## Other market data (`markets`, Market data)

- `markets.forex.search` — Search foreign-exchange data → `valyu.markets.forex.search` $0.06
- `markets.monitor.search` — Search commodities and market movers → `valyu.markets.monitor.search` $0.12
- `markets.predictions.search` — Search prediction-market events → `valyu.markets.predictions.search` $0.05

## Stock Market Data (`stocks`, Market data)

- `stocks.actions.dividends` — Dividend history → `marketstack.dividends` $0.003996/target
- `stocks.actions.splits` — Stock split history → `marketstack.splits` $0.003996/target
- `stocks.company.news` — News for a specific company → `finnhub.company.news` gratis (+1 altri)
- `stocks.company.profile` — Company profile behind a ticker → `finnhub.company.profile` gratis (+4 altri)
- `stocks.earnings.list` — List company earnings → `financialdatasets.earnings` $0.02
- `stocks.eod.history` — End-of-day price history for a ticker → `treg.stocks.eod.history` da gratis (+7 altri)
- `stocks.eod.latest` — Latest end-of-day prices → `marketstack.eod.latest` $0.003996/target (+1 altri)
- `stocks.exchanges.list` — Stock exchange directory → `marketstack.exchanges` $0.003996 (+1 altri)
- `stocks.filings.list` — List SEC filings → `financialdatasets.filings` $0.02
- `stocks.filings.search` — Search SEC filings → `valyu.stocks.filings.search` $0.12
- `stocks.financials.all` — Get standardized company financial statements → `financialdatasets.financials` $0.02
- `stocks.financials.balance-sheets` — Get company balance sheets → `financialdatasets.financials.balance-sheets` $0.02
- `stocks.financials.cash-flow-statements` — Get company cash-flow statements → `financialdatasets.financials.cash-flow-statements` $0.02
- `stocks.financials.income-statements` — Get company income statements → `financialdatasets.financials.income-statements` $0.02
- `stocks.financials.segments` — Get company financial-statement segments → `financialdatasets.financials.income-statements.segments` $0.02
- `stocks.fundamentals.metrics` — Fundamental metrics and ratios for a ticker → `finnhub.metrics.basic` gratis (+2 altri)
- `stocks.index-funds.holdings` — Get ETF and index-fund holdings and weights → `financialdatasets.index-funds` $0.02
- `stocks.insider-trades.list` — List insider trades → `financialdatasets.insider-trades` $0.02
- `stocks.insiders.search` — Search insider transactions → `valyu.stocks.insiders.search` $0.12
- `stocks.institutional-holdings.list` — List institutional holdings → `financialdatasets.institutional-holdings` $0.02
- `stocks.intraday` — Intraday prices for a ticker → `marketstack.intraday` $0.003996/target
- `stocks.ipos.list` — List IPO and registration filings → `financialdatasets.ipos` $0.16
- `stocks.kpi.guidance` — Get company KPI guidance → `financialdatasets.kpi.guidance` $0.16
- `stocks.kpi.metrics` — Get company operating KPIs → `financialdatasets.kpi.metrics` $0.16
- `stocks.kpi.non-gaap` — Get company non-GAAP metrics → `financialdatasets.kpi.non-gaap` $0.16
- `stocks.macro.interest-rates` — Get major central-bank interest rates → `financialdatasets.macro.interest-rates` $0.02
- `stocks.market.status` — Is the market open right now → `polygon.market.status` ?
- `stocks.quote.live` — Current quote for a ticker (live or delayed per plan) → `treg.stocks.quote.live` da gratis (+7 altri)
- `stocks.research` — Research a financial question with cited sources → `you.finance.research` $0.11 (+1 altri)
- `stocks.screener.search` — Screen US public companies by financial filters → `financialdatasets.financials.search.screener` $0.02
- `stocks.search` — Search stock-price data → `valyu.stocks.search` $0.06
- `stocks.tickers.search` — Find tickers and the exchanges they trade on → `finnhub.symbol.search` gratis (+3 altri)

## Economic indicators (`economics`, Research & public data)

- `economics.indicators.search` — Search official economic indicators → `valyu.economics.indicators.search` $0.05

## Medium (`medium`, Research & public data)

- `medium.posts.list` — Posts of a Medium tag, author or publication → `crawl4ai.medium.posts.list` $0.00099

## Substack (`substack`, Research & public data)

- `substack.publication.posts` — A Substack publication's latest posts → `crawl4ai.substack.publication.posts` $0.00099

## Weather (`weather`, Research & public data)

- `weather.forecast.daily` — Daily weather forecast for a place → `crawl4ai.weather.forecast.daily` $0.00099

## Wikipedia (`wikipedia`, Research & public data)

- `wikipedia.article.detail` — A Wikipedia article's summary and sections → `crawl4ai.wikipedia.article.detail` $0.00099
- `wikipedia.search.articles` — Wikipedia articles matching a query → `crawl4ai.wikipedia.search.articles` $0.00099

## Airbnb (`airbnb`, Reviews & Apps)

- `airbnb.listing.detail` — One Airbnb listing → `crawl4ai.airbnb.listing.detail` $0.00124

## Apple Maps (`apple-maps`, Reviews & Apps)

- `apple-maps.places` — Get public Apple Maps place details by MUID → `litescrape.apple_maps.places` $0.00015
- `apple-maps.reviews` — Read Apple Maps place ratings and reviews → `litescrape.apple_maps.reviews` $0.00015

## Booking.com (`booking`, Reviews & Apps)

- `booking.hotel.detail` — One Booking.com hotel → `crawl4ai.booking.hotel.detail` $0.0009

## Capterra (`capterra`, Reviews & Apps)

- `capterra.product.reviews` — List a software product's reviews → `treg.capterra.product.reviews` $0.00015 (+2 altri)

## Douban (film, TV and book reviews) (`douban`, Reviews & Apps)

- `douban.review.detail` — Get a full review by id → `justoneapi.douban-get-movie-review-detail-v1` $0.01476
- `douban.title.comments` — List a title's short comments → `justoneapi.douban-get-movie-comments-v1` $0.01476
- `douban.title.detail` — Get a title's rating & details → `justoneapi.douban-get-subject-detail-v1` $0.01476
- `douban.title.reviews` — List a title's long-form reviews → `justoneapi.douban-get-movie-reviews-v1` $0.01476
- `douban.trending.movies` — List currently trending movies → `justoneapi.douban-get-recent-hot-movie-v1` $0.01476
- `douban.trending.tv` — List currently trending TV shows → `justoneapi.douban-get-recent-hot-tv-v1` $0.01476

## G2 (`g2`, Reviews & Apps)

- `g2.category.products` — Top products of a G2 category → `crawl4ai.g2.category.products` $0.00015
- `g2.product.detail` — Overview of a G2 product → `crawl4ai.g2.product.detail` $0.00015
- `g2.product.reviews` — List a software product's reviews → `treg.g2.product.reviews` $5e-05 (+4 altri)
- `g2.search.products` — Products a G2 search finds → `crawl4ai.g2.search.products` $0.00015

## IMDb (`imdb`, Reviews & Apps)

- `imdb.charts.top_titles` — Get the Top 250 charts → `justoneapi.imdb-title-chart-rankings-v1` $0.00738
- `imdb.news.list` — List entertainment news by category → `justoneapi.imdb-news-by-category-query-v1` $0.00738
- `imdb.streaming.picks` — List curated streaming picks → `justoneapi.imdb-streaming-picks-query-v1` $0.00738
- `imdb.title.anticipation` — Gauge anticipation for an upcoming title → `justoneapi.imdb-title-release-expectation-query-v1` $0.00738
- `imdb.title.awards` — Get a title's awards summary → `justoneapi.imdb-title-awards-summary-query-v1` $0.00738
- `imdb.title.box_office` — Get a title's box-office figures → `justoneapi.imdb-title-box-office-summary-v1` $0.00738
- `imdb.title.cast` — Get a title's top cast & crew → `justoneapi.imdb-title-top-cast-and-crew-v1` $0.00738
- `imdb.title.critic_reviews` — Get a title's critic-review summary → `justoneapi.imdb-title-critics-review-summary-query-v1` $0.00738
- `imdb.title.detail` — Get a title's details & ratings → `brightdata.imdb-media` $0.0015/riga (+4 altri)
- `imdb.title.plot` — Get a title's plot summaries → `justoneapi.imdb-title-plot-query-v1` $0.00738
- `imdb.title.similar` — Find titles similar to one → `justoneapi.imdb-title-more-like-this-query-v1` $0.00738
- `imdb.title.trivia` — Get a title's trivia & fun facts → `justoneapi.imdb-title-did-you-know-query-v1` $0.00738
- `imdb.title.user_reviews` — Get a title's user-review summary → `justoneapi.imdb-title-user-reviews-summary-query-v1` $0.00738

## Places (local search) (`places`, Reviews & Apps)

- `places.detail` — Get a place's details, opening hours, scores and quotable review statements → `atly.places.detail` gratis
- `places.search.count` — Count the local businesses a places search would return → `getleadsio.places.search.count` gratis
- `places.search.intent` — Find places good for what you want (work friendly, gluten free, great coffee) near a city or point → `atly.places.search.intent` gratis

## Tripadvisor (`tripadvisor`, Reviews & Apps)

- `tripadvisor.business.reviews` — List a business's reviews → `litescrape.tripadvisor.business.reviews` $0.00015 (+1 altri)
- `tripadvisor.place.detail` — Get one Tripadvisor place's details → `litescrape.tripadvisor.place.detail` $0.00015
- `tripadvisor.search.businesses` — Search business listings by keyword → `dataforseo.x.business-data-tripadvisor-search-task-post` $0.00075
- `tripadvisor.search.general` — Search places, hotels, restaurants & forums by keyword → `litescrape.tripadvisor.search.general` $0.00015 (+1 altri)

## Yelp (`yelp`, Reviews & Apps)

- `yelp.business.profile` — Get a business's profile → `crawl4ai.yelp.business.profile` $0.00135 (+1 altri)
- `yelp.business.reviews` — List a business's reviews → `crawl4ai.yelp.business.reviews` $0.00015 (+2 altri)
- `yelp.business.search` — Search businesses by keyword and location → `litescrape.yelp.business.search` $0.00015 (+1 altri)

## Baidu Search Results (SERP) (`baidu`, SEO/AEO)

- `baidu.serp.news` — Get news results for a keyword → `serpapi.baidu-news` $0.015
- `baidu.serp.organic` — Get organic search results for a keyword → `dataforseo.x.serp-baidu-organic-task-post` $0.0012 (+1 altri)

## Bing Keyword Data (`bing`, SEO/AEO)

- `bing.audience.estimate` — Estimate ad campaign audience size → `dataforseo.x.keywords-data-bing-audience-estimation-live` $0.09
- `bing.keywords.for_site` — Get keyword ideas for a domain → `dataforseo.x.keywords-data-bing-keywords-for-site-live` $0.09
- `bing.keywords.ideas` — Get related keyword ideas → `dataforseo.x.keywords-data-bing-keywords-for-keywords-live` $0.09
- `bing.keywords.performance` — Get keyword ad performance stats → `dataforseo.x.keywords-data-bing-keyword-performance-live` $0.09
- `bing.keywords.volume` — Get keyword search volume & CPC → `dataforseo.x.keywords-data-bing-search-volume-live` $0.09
- `bing.keywords.volume_history` — Get historical keyword search volume → `dataforseo.x.keywords-data-bing-search-volume-history-live` $0.09
- `bing.maps.search` — Search Bing Maps businesses or resolve one listing → `litescrape.bing.maps.search` $0.00015
- `bing.serp.ai_mode` — Get Bing AI Mode results for a keyword → `cloro.bing.serp.ai_mode` $0.0024
- `bing.serp.images` — Get image search results for a keyword → `serpapi.bing-images` $0.015
- `bing.serp.news` — Get news results for a keyword → `serpapi.bing-news` $0.015
- `bing.serp.organic` — Get organic search results for a keyword → `treg.bing.serp.organic` $0.002 (+5 altri)
- `bing.serp.shopping` — Get shopping results for a keyword → `serpapi.bing-shopping` $0.015
- `bing.serp.videos` — Get video search results for a keyword → `serpapi.bing-videos` $0.015

## DuckDuckGo Search Results (SERP) (`duckduckgo`, SEO/AEO)

- `duckduckgo.maps.search` — Search DuckDuckGo Maps places in a viewport → `litescrape.duckduckgo.maps.search` $0.00015
- `duckduckgo.serp.news` — Get news results for a keyword → `serpapi.duckduckgo-news` $0.015
- `duckduckgo.serp.organic` — Get organic search results for a keyword → `litescrape.duckduckgo.serp.organic` $0.00015 (+2 altri)

## Google Analytics (GA4) (`google-analytics`, SEO/AEO)

- `google-analytics.account.access_report` — Audit account-wide data access → `google-analytics.analyticsadmin-accounts-runaccessreport` gratis
- `google-analytics.account.change_history` — Search account change history → `google-analytics.analyticsadmin-accounts-searchchangehistoryevents` gratis
- `google-analytics.account.data_sharing_settings` — View data-sharing settings → `google-analytics.analyticsadmin-accounts-getdatasharingsettings` gratis
- `google-analytics.account.get` — Get account details → `google-analytics.analyticsadmin-accounts-get` gratis
- `google-analytics.account.list` — List all accounts → `google-analytics.analyticsadmin-accounts-list` gratis
- `google-analytics.account.summaries` — List accounts with properties → `google-analytics.analyticsadmin-accountsummaries-list` gratis
- `google-analytics.audience_export.get` — Check audience export status → `google-analytics.analyticsdata-properties-audienceexports-get` gratis
- `google-analytics.audience_export.list` — List audience exports → `google-analytics.analyticsdata-properties-audienceexports-list` gratis
- `google-analytics.audience_export.query` — Retrieve exported audience users → `google-analytics.analyticsdata-properties-audienceexports-query` gratis
- `google-analytics.custom_dimension.get` — Get a custom dimension → `google-analytics.analyticsadmin-properties-customdimensions-get` gratis
- `google-analytics.custom_dimension.list` — List custom dimensions → `google-analytics.analyticsadmin-properties-customdimensions-list` gratis
- `google-analytics.custom_metric.get` — Get a custom metric → `google-analytics.analyticsadmin-properties-custommetrics-get` gratis
- `google-analytics.custom_metric.list` — List custom metrics → `google-analytics.analyticsadmin-properties-custommetrics-list` gratis
- `google-analytics.data_retention.get` — View data retention settings → `google-analytics.analyticsadmin-properties-getdataretentionsettings` gratis
- `google-analytics.data_stream.get` — Get a data stream → `google-analytics.analyticsadmin-properties-datastreams-get` gratis
- `google-analytics.data_stream.list` — List data streams → `google-analytics.analyticsadmin-properties-datastreams-list` gratis
- `google-analytics.firebase_link.list` — List Firebase links → `google-analytics.analyticsadmin-properties-firebaselinks-list` gratis
- `google-analytics.google_ads_link.list` — List linked Ads accounts → `google-analytics.analyticsadmin-properties-googleadslinks-list` gratis
- `google-analytics.key_event.get` — Get a key event → `google-analytics.analyticsadmin-properties-conversionevents-get` gratis (+1 altri)
- `google-analytics.key_event.list` — List key conversion events → `google-analytics.analyticsadmin-properties-conversionevents-list` gratis (+1 altri)
- `google-analytics.measurement_protocol_secret.get` — Get a measurement secret → `google-analytics.analyticsadmin-properties-datastreams-measurementprotocolsecrets-get` gratis
- `google-analytics.measurement_protocol_secret.list` — List measurement protocol secrets → `google-analytics.analyticsadmin-properties-datastreams-measurementprotocolsecrets-list` gratis
- `google-analytics.metadata` — List available dimensions & metrics → `google-analytics.metadata` gratis
- `google-analytics.pivot_report.batch` — Run multiple pivot reports → `google-analytics.analyticsdata-properties-batchrunpivotreports` gratis
- `google-analytics.pivot_report.run` — Run a pivot report → `google-analytics.analyticsdata-properties-runpivotreport` gratis
- `google-analytics.property.access_report` — Audit property-level data access → `google-analytics.analyticsadmin-properties-runaccessreport` gratis
- `google-analytics.property.get` — Get property details → `google-analytics.analyticsadmin-properties-get` gratis
- `google-analytics.property.list` — List properties in an account → `google-analytics.analyticsadmin-properties-list` gratis
- `google-analytics.realtime` — Realtime visitors on your site → `google-analytics.realtime` gratis
- `google-analytics.report` — Run a traffic or behaviour report → `google-analytics.report` gratis
- `google-analytics.report.batch` — Run multiple reports at once → `google-analytics.analyticsdata-properties-batchrunreports` gratis

## Google Business Profile (`google-business`, SEO/AEO)

- `google-business.accounts` — List the accounts you manage → `google-business-profile.accounts` gratis
- `google-business.actionlinks` — Booking & action links on your listing → `google-business-profile.placeactions-mybusinessplaceactions-locations-placeactionlinks-list` gratis
- `google-business.attributes` — Attributes set on your listing → `google-business-profile.businessinformation-mybusinessbusinessinformation-locations-getattributes` gratis
- `google-business.chains` — Look up a franchise chain → `google-business-profile.businessinformation-mybusinessbusinessinformation-chains-get` gratis (+1 altri)
- `google-business.insights` — Listing performance metrics over time → `google-business-profile.businessprofileperformance-businessprofileperformance-locations-fetchmultidailymetricstimeseries` gratis (+1 altri)
- `google-business.insights.keywords` — Search terms that surfaced your listing → `google-business-profile.businessprofileperformance-businessprofileperformance-locations-searchkeywords-impressions-monthly-list` gratis
- `google-business.locations` — Your listings with hours & categories → `google-business-profile.locations` gratis (+1 altri)
- `google-business.locations.live` — Live listing as shown on Maps → `google-business-profile.businessinformation-mybusinessbusinessinformation-locations-getgoogleupdated` gratis
- `google-business.locations.search` — Find matching Google-listed locations → `google-business-profile.businessinformation-mybusinessbusinessinformation-googlelocations-search` gratis
- `google-business.media` — Photos and videos on your listing → `google-business-profile.v4-media-list` gratis
- `google-business.media.upload` — Add a photo or video → `google-business-profile.v4-media-create` gratis
- `google-business.posts` — Your published local posts → `google-business-profile.v4-localposts-list` gratis
- `google-business.posts.create` — Publish a local post → `google-business-profile.v4-localposts-create` gratis
- `google-business.qanda` — Customer questions on your listing → `google-business-profile.qanda-mybusinessqanda-locations-questions-list` gratis
- `google-business.qanda.answer` — Answer a customer question → `google-business-profile.qanda-mybusinessqanda-locations-questions-answers-upsert` gratis
- `google-business.review.reply` — Reply to a customer review → `google-business-profile.review.reply` gratis
- `google-business.reviews` — Read your listing's reviews → `google-business-profile.reviews` gratis (+2 altri)
- `google-business.verification.status` — Check listing verification status → `google-business-profile.verifications-mybusinessverifications-locations-getvoiceofmerchantstate` gratis

## Naver Search Results (SERP) (`naver`, SEO/AEO)

- `naver.serp.organic` — Get organic search results for a keyword → `dataforseo.x.serp-naver-organic-task-post` $0.0006 (+1 altri)

## Google Search Console (`search-console`, SEO/AEO)

- `search-console.performance` — Clicks, impressions, CTR & top queries → `google-search-console.performance` gratis
- `search-console.sitemaps` — List sitemaps & their indexing status → `google-search-console.sitemaps` gratis
- `search-console.sites` — List the sites you can access → `google-search-console.sites` gratis
- `search-console.url_inspection` — Check if a page is indexed, and why not → `google-search-console.url_inspection` gratis

## Seznam Search Results (SERP) (`seznam`, SEO/AEO)

- `seznam.serp.organic` — Get organic search results → `dataforseo.x.serp-seznam-organic-task-post` $0.0006

## Yahoo Search Results (SERP) (`yahoo`, SEO/AEO)

- `yahoo.serp.images` — Get image search results for a keyword → `serpapi.yahoo-images` $0.015
- `yahoo.serp.organic` — Get organic search results for a keyword → `treg.yahoo.serp.organic` $0.002 (+3 altri)
- `yahoo.serp.videos` — Get video search results for a keyword → `serpapi.yahoo-videos` $0.015

## Yandex Search Results (SERP) (`yandex`, SEO/AEO)

- `yandex.serp.images` — Search images by keyword → `serpapi.yandex-images` $0.015
- `yandex.serp.organic` — Get organic search results for a keyword → `serpapi.yandex-search` $0.015
- `yandex.serp.videos` — Search videos by keyword → `serpapi.yandex-videos` $0.015

## Apple Music (`apple-music`, Social)


## Bilibili (`bilibili`, Social)

- `bilibili.comment.replies` — List replies to a comment → `tikhub.x.bilibili-app-fetch-reply-detail` $0.001 (+1 altri)
- `bilibili.dynamic.detail` — Get a dynamic post's detail → `tikhub.x.bilibili-web-fetch-dynamic-detail` $0.001 (+1 altri)
- `bilibili.favorites.videos` — List videos in a favorite folder → `tikhub.x.bilibili-web-fetch-user-collection-videos` $0.001
- `bilibili.feed.popular` — List trending popular videos → `tikhub.x.bilibili-app-fetch-popular-feed` $0.001 (+1 altri)
- `bilibili.feed.recommended` — Get the recommended home feed → `tikhub.x.bilibili-app-fetch-home-feed` $0.001
- `bilibili.live.areas` — List live streaming categories → `tikhub.x.bilibili-web-fetch-all-live-areas` $0.001
- `bilibili.live.room.detail` — Get a live room's details → `tikhub.x.bilibili-web-fetch-live-room-detail` $0.001
- `bilibili.live.stream_url` — Get a live stream's playback URLs → `tikhub.x.bilibili-web-fetch-live-videos` $0.001
- `bilibili.search.general` — Search videos, users & more by keyword → `tikhub.x.bilibili-app-fetch-search-all` $0.001 (+1 altri)
- `bilibili.search.trending` — Get trending search keywords → `tikhub.x.bilibili-web-fetch-hot-search` $0.001
- `bilibili.search.videos` — Search videos by keyword → `treg.bilibili.search.videos` $0.001 (+2 altri)
- `bilibili.user.dynamics` — List a user's dynamic posts → `tikhub.x.bilibili-web-fetch-user-dynamic` $0.001
- `bilibili.user.favorites` — List a user's favorite folders → `tikhub.x.bilibili-web-fetch-collect-folders` $0.001
- `bilibili.user.profile` — Get a user's public profile → `tikhub.x.bilibili-app-fetch-user-info` $0.001 (+2 altri)
- `bilibili.user.relation_stats` — Get a user's follower & following counts → `tikhub.x.bilibili-web-fetch-user-relation-stat` $0.001 (+1 altri)
- `bilibili.user.stats` — Get a creator's total views & likes → `tikhub.x.bilibili-web-fetch-user-up-stat` $0.001
- `bilibili.user.videos` — List a user's published videos → `tikhub.x.bilibili-app-fetch-user-videos` $0.001 (+2 altri)
- `bilibili.video.comments` — List a video's comments → `treg.bilibili.video.comments` $0.001 (+3 altri)
- `bilibili.video.danmaku` — Get a video's danmaku bullet comments → `tikhub.x.bilibili-web-fetch-video-danmaku` $0.001 (+1 altri)
- `bilibili.video.detail` — Get a video's metadata & stats → `tikhub.x.bilibili-app-fetch-one-video` $0.001 (+5 altri)
- `bilibili.video.play_url` — Get a video's playable stream URLs → `tikhub.x.bilibili-web-fetch-video-play-info` $0.001 (+1 altri)
- `bilibili.video.subtitles` — Get a video's subtitles → `tikhub.x.bilibili-web-fetch-video-subtitle` $0.001 (+1 altri)

## Bluesky (`bluesky`, Social)

- `bluesky.post.detail` — Get a post's content & stats → `scrapecreators.v1-bluesky-post` $0.00188
- `bluesky.user.posts` — List a user's recent posts → `scrapecreators.v1-bluesky-user-posts` $0.00188
- `bluesky.user.profile` — Get a user's public profile → `scrapecreators.v1-bluesky-profile` $0.00188

## Douyin (TikTok China) (`douyin`, Social)

- `douyin.billboard.brand_hot` — Get brand hot-search rankings → `tikhub.x.douyin-app-v3-fetch-brand-hot-search-list` $0.001 (+2 altri)
- `douyin.billboard.challenge` — Get the trending challenge board → `tikhub.x.douyin-creator-fetch-creator-hot-challenge-billboard` $0.001
- `douyin.billboard.hot_search` — Get the trending hot-search board → `tikhub.x.douyin-app-v3-fetch-hot-search-list` $0.001 (+1 altri)
- `douyin.billboard.hotspot` — Get the trending hot-spot board → `tikhub.x.douyin-creator-fetch-creator-hot-spot-billboard` $0.001
- `douyin.billboard.music` — Get the trending music chart → `tikhub.x.douyin-app-v3-fetch-music-hot-search-list` $0.001 (+1 altri)
- `douyin.billboard.props` — Get the trending props chart → `tikhub.x.douyin-creator-fetch-creator-hot-props-billboard` $0.001
- `douyin.billboard.topic` — Get the trending topic board → `tikhub.x.douyin-creator-fetch-creator-hot-topic-billboard` $0.001 (+1 altri)
- `douyin.billboard.videos` — Get trending video rankings → `tikhub.x.douyin-douplus-fetch-video-ranking` $0.001
- `douyin.comment.replies` — List replies to a comment → `tikhub.x.douyin-app-v3-fetch-video-comment-replies` $0.001 (+2 altri)
- `douyin.creator.activities` — List official creator campaign activities → `tikhub.x.douyin-creator-fetch-creator-activity-detail` $0.001 (+1 altri)
- `douyin.creator.courses` — List creator training courses → `tikhub.x.douyin-creator-fetch-creator-content-course` $0.001 (+1 altri)
- `douyin.creator.materials` — Browse trending creative materials → `tikhub.x.douyin-creator-fetch-creator-material-center-billboard` $0.001 (+1 altri)
- `douyin.creator.missions` — List paid creator missions → `tikhub.x.douyin-creator-fetch-mission-task-list` $0.001
- `douyin.douplus.promotable_items` — List videos you can boost → `tikhub.x.douyin-douplus-fetch-promotable-item-list` $0.001
- `douyin.douplus.talents` — Browse boostable influencer talents → `tikhub.x.douyin-douplus-fetch-talent-categories` $0.001 (+1 altri)
- `douyin.feed.channel` — Browse a themed channel feed → `tikhub.x.douyin-web-fetch-cartoon-aweme` $0.001 (+6 altri)
- `douyin.feed.home` — Browse the recommended home feed → `tikhub.x.douyin-web-fetch-home-feed` $0.001
- `douyin.hashtag.detail` — Get a hashtag's stats → `tikhub.x.douyin-app-v3-fetch-hashtag-detail` $0.001
- `douyin.hashtag.videos` — List videos under a hashtag → `tikhub.x.douyin-app-v3-fetch-hashtag-video-list` $0.001
- `douyin.live.gift_ranking` — List a live room's top gifters → `tikhub.x.douyin-web-fetch-live-gift-ranking` $0.001
- `douyin.live.room` — Get a live room's stream info → `tikhub.x.douyin-web-fetch-user-live-info-by-uid` $0.001 (+3 altri)
- `douyin.mix.detail` — Get a video collection's details → `tikhub.x.douyin-app-v3-fetch-video-mix-detail` $0.001
- `douyin.mix.videos` — List videos in a collection → `tikhub.x.douyin-app-v3-fetch-video-mix-post-list` $0.001 (+1 altri)
- `douyin.music.detail` — Get a track's details & stats → `tikhub.x.douyin-app-v3-fetch-music-detail` $0.001
- `douyin.music.videos` — List videos using a track → `tikhub.x.douyin-app-v3-fetch-music-video-list` $0.001
- `douyin.search.general` — Run a combined keyword search → `tikhub.x.douyin-search-fetch-discuss-search` $0.01 (+4 altri)
- `douyin.search.hashtags` — Search hashtags & challenges → `tikhub.x.douyin-search-fetch-challenge-search-v1` $0.01 (+2 altri)
- `douyin.search.images` — Search image posts by keyword → `tikhub.x.douyin-search-fetch-image-search` $0.01
- `douyin.search.lives` — Search live rooms by keyword → `tikhub.x.douyin-douplus-search-live-room` $0.001
- `douyin.search.music` — Search music tracks by keyword → `tikhub.x.douyin-search-fetch-music-search` $0.01
- `douyin.search.suggest` — Get keyword search suggestions → `tikhub.x.douyin-search-fetch-search-suggest` $0.01
- `douyin.search.users` — Search users by keyword → `treg.douyin.search.users` $0.001 (+5 altri)
- `douyin.search.videos` — Search videos by keyword → `treg.douyin.search.videos` $0.001 (+5 altri)
- `douyin.series.detail` — Get a drama series' details → `tikhub.x.douyin-app-v3-fetch-series-detail` $0.001
- `douyin.series.videos` — List episodes in a series → `tikhub.x.douyin-app-v3-fetch-series-video-list` $0.001
- `douyin.trends.hot_words` — List trending search keywords → `tikhub.x.douyin-index-fetch-hot-trend-word` $0.001 (+1 altri)
- `douyin.trends.keyword_index` — Track a keyword's popularity over time → `tikhub.x.douyin-index-fetch-report-search` $0.001
- `douyin.user.followers` — List a user's followers → `tikhub.x.douyin-web-fetch-user-fans-list` $0.001
- `douyin.user.following` — List accounts a user follows → `tikhub.x.douyin-web-fetch-user-following-list` $0.001
- `douyin.user.liked_videos` — List videos a user has liked → `tikhub.x.douyin-app-v3-fetch-user-like-videos` $0.001
- `douyin.user.profile` — Get a user's public profile → `tikhub.x.douyin-app-v3-handler-user-profile` $0.001 (+9 altri)
- `douyin.user.series` — List a user's video series → `tikhub.x.douyin-app-v3-fetch-user-series-list` $0.001
- `douyin.user.videos` — List a user's recent videos → `treg.douyin.user.videos` $0.001 (+5 altri)
- `douyin.video.comments` — List a video's comments → `treg.douyin.video.comments` $0.001 (+3 altri)
- `douyin.video.danmaku` — List a video's danmaku comments → `tikhub.x.douyin-creator-fetch-video-danmaku-list` $0.001 (+1 altri)
- `douyin.video.detail` — Get a video's metadata & stats → `treg.douyin.video.detail` $0.001 (+12 altri)
- `douyin.video.play_url` — Get a video's highest-quality play URL → `tikhub.x.douyin-app-v3-fetch-video-high-quality-play-url` $0.005 (+3 altri)
- `douyin.video.related` — List videos related to a video → `tikhub.x.douyin-web-fetch-related-posts` $0.001
- `douyin.video.stats` — Get a video's play & engagement counts → `tikhub.x.douyin-app-v3-fetch-video-statistics` $0.001 (+1 altri)

## Facebook (`facebook`, Social)

- `facebook.comment.delete` — Delete a comment → `facebook.comment-delete` gratis
- `facebook.comment.hide` — Hide a comment → `facebook.comment-hide` gratis
- `facebook.comment.replies` — List a comment's replies → `scrapecreators.v1-facebook-post-comment-replies` $0.00188
- `facebook.comment.reply.create` — Reply to a comment → `facebook.comment-reply` gratis
- `facebook.event.detail` — Get event details → `crawl4ai.facebook.event.detail` $0.00165 (+1 altri)
- `facebook.events.city` — List events in a city → `scrapecreators.v1-facebook-events` $0.00188
- `facebook.group.info` — Get public group info → `scrapecreators.v1-facebook-group` $0.00188
- `facebook.group.posts` — List group posts → `scrapecreators.v1-facebook-group-posts` $0.00188 (+1 altri)
- `facebook.marketplace.item.detail` — Get a marketplace listing → `crawl4ai.facebook.marketplace.item.detail` $0.00135 (+2 altri)
- `facebook.marketplace.location.search` — Search marketplace locations → `scrapecreators.v1-facebook-marketplace-location-search` $0.00188
- `facebook.marketplace.search` — Search marketplace listings → `scrapecreators.v1-facebook-marketplace-search` $0.00188
- `facebook.page.albums` — List Page photo albums → `facebook.page-albums` gratis
- `facebook.page.conversations` — List Page message threads → `facebook.page-conversations` gratis
- `facebook.page.events` — List a Page's events → `facebook.page-events` gratis (+1 altri)
- `facebook.page.feed` — List Page's full feed → `facebook.page-feed` gratis
- `facebook.page.insights` — Your Page's reach & engagement → `facebook.facebook.page.insights` gratis
- `facebook.page.instagram.account` — Get linked Instagram account → `facebook.page-instagram-accounts` gratis
- `facebook.page.leadgen.forms` — List Page lead-ad forms → `facebook.page-leadgen-forms` gratis
- `facebook.page.live.videos` — List Page live broadcasts → `facebook.page-live-videos` gratis
- `facebook.page.photo.create` — Publish a photo to your Page → `facebook.facebook.page.photo.create` gratis
- `facebook.page.photos` — List Page photos → `facebook.page-photos` gratis (+1 altri)
- `facebook.page.post.create` — Publish a post to your Page → `facebook.facebook.page.post.create` gratis
- `facebook.page.posts` — List your Page's posts with engagement → `facebook.facebook.page.posts` gratis (+1 altri)
- `facebook.page.profile` — Get Page details → `facebook.page` gratis
- `facebook.page.ratings` — List Page ratings and reviews → `facebook.page-ratings` gratis
- `facebook.page.reels` — List Page reels → `scrapecreators.v1-facebook-profile-reels` $0.00188
- `facebook.page.roles` — List Page admin roles → `facebook.page-roles` gratis
- `facebook.page.settings` — Get Page settings → `facebook.page-settings` gratis
- `facebook.page.tagged` — List posts tagging Page → `facebook.page-tagged` gratis
- `facebook.page.video.create` — Publish a video or Reel to your Page → `facebook.facebook.page.video.create` gratis
- `facebook.page.videos` — List Page videos → `facebook.page-videos` gratis
- `facebook.post.comments` — List a post's comments → `treg.facebook.post.comments` $0.00188 (+4 altri)
- `facebook.post.delete` — Delete a post → `facebook.post-delete` gratis
- `facebook.post.detail` — Get post details → `facebook.post` gratis (+4 altri)
- `facebook.post.insights` — Get post performance metrics → `facebook.post-insights` gratis
- `facebook.post.likes` — List a post's likes → `facebook.post-likes` gratis
- `facebook.post.reactions` — Get post reaction breakdown → `facebook.post-reactions` gratis
- `facebook.post.shares` — List posts sharing a post → `facebook.post-sharedposts` gratis
- `facebook.post.transcript` — Get video post transcript → `scrapecreators.v1-facebook-post-transcript` $0.00188
- `facebook.post.update` — Edit a post → `facebook.post-update` gratis
- `facebook.search.events` — Search events by name → `scrapecreators.v1-facebook-events-search` $0.00188
- `facebook.search.posts` — Search public posts by keyword → `justoneapi.facebook-search-post-v1` $0.02952
- `facebook.user.posts` — List a profile's public posts → `treg.facebook.user.posts` $0.00135 (+5 altri)
- `facebook.user.profile` — Get public profile details → `treg.facebook.user.profile` $0.0015 (+4 altri)

## Instagram (`instagram`, Social)

- `instagram.account.insights` — Reach, profile views & audience metrics → `instagram.instagram.account.insights` gratis
- `instagram.comment.replies` — List replies to a comment → `tikhub.x.instagram-v2-fetch-comment-replies` $0.002 (+2 altri)
- `instagram.comments.translate` — Translate a post's comments → `tikhub.x.instagram-v3-bulk-translate-comments` $0.008
- `instagram.explore.feed` — Browse the Explore feed → `tikhub.x.instagram-v1-fetch-explore-sections` $0.001 (+2 altri)
- `instagram.hashtag.posts` — List posts under a hashtag → `treg.instagram.hashtag.posts` $0.00188 (+6 altri)
- `instagram.highlight.items` — Get stories inside a highlight → `scrapecreators.v1-instagram-user-highlight-detail` $0.00188 (+1 altri)
- `instagram.location.detail` — Get a location page's info → `tikhub.x.instagram-v1-fetch-location-info` $0.001 (+1 altri)
- `instagram.location.posts` — List posts tagged at a location → `tikhub.x.instagram-v1-fetch-location-posts` $0.001 (+1 altri)
- `instagram.media.container.create` — Stage a post ready to publish → `instagram.instagram.media.container.create` gratis
- `instagram.media.insights` — Reach, saves & engagement for one post → `instagram.instagram.media.insights` gratis
- `instagram.message.send` — Reply to a customer in Instagram Direct → `instagram.instagram.message.send` gratis
- `instagram.messages.list` — List customer-started Instagram Direct conversations → `instagram.user-messages` gratis
- `instagram.music.posts` — List posts using an audio track → `tikhub.x.instagram-v1-fetch-music-posts` $0.001 (+2 altri)
- `instagram.post.comments` — List a post's comments → `treg.instagram.post.comments` $0.00144 (+8 altri)
- `instagram.post.create` — Publish a post to your account → `instagram.instagram.post.publish` gratis
- `instagram.post.detail` — Get a post's content & stats → `treg.instagram.post.detail` $0.001 (+10 altri)
- `instagram.post.likes` — List users who liked a post → `tikhub.x.instagram-v2-fetch-post-likes` $0.002 (+1 altri)
- `instagram.reels.recommended` — Get recommended trending reels → `scrapecreators.v1-instagram-reels-trending` $0.00188 (+1 altri)
- `instagram.search.general` — Search users, hashtags & places → `crawl4ai.instagram.search.general` $0.0009 (+3 altri)
- `instagram.search.hashtags` — Search hashtags by keyword → `tikhub.x.instagram-v2-search-hashtags` $0.002 (+1 altri)
- `instagram.search.locations` — Find locations by name, city or coordinates → `tikhub.x.instagram-v1-fetch-locations` $0.001 (+3 altri)
- `instagram.search.music` — Search audio tracks by keyword → `tikhub.x.instagram-v2-search-music` $0.002
- `instagram.search.reels` — Search reels by keyword → `treg.instagram.search.reels` $0.0015 (+4 altri)
- `instagram.search.users` — Search users by keyword → `treg.instagram.search.users` $0.00188 (+4 altri)
- `instagram.user.about` — Get an account's transparency details → `tikhub.x.instagram-v2-fetch-user-about-info` $0.002 (+2 altri)
- `instagram.user.followers` — List a user's followers → `tikhub.x.instagram-v2-fetch-user-followers` $0.002 (+1 altri)
- `instagram.user.following` — List accounts a user follows → `tikhub.x.instagram-v2-fetch-user-following` $0.002 (+1 altri)
- `instagram.user.highlights` — List a user's story highlights → `scrapecreators.v1-instagram-user-highlights` $0.00188 (+2 altri)
- `instagram.user.posts` — List a user's recent posts → `treg.instagram.user.posts` $0.0009 (+9 altri)
- `instagram.user.profile` — Get a user's public profile → `treg.instagram.user.profile` $0.00094 (+16 altri)
- `instagram.user.reels` — List a user's reels → `treg.instagram.user.reels` $0.0009 (+6 altri)
- `instagram.user.reposts` — List posts a user has reposted → `tikhub.x.instagram-v1-fetch-user-reposts` $0.001
- `instagram.user.similar` — Find accounts similar to a user → `tikhub.x.instagram-v1-fetch-related-profiles` $0.001 (+2 altri)
- `instagram.user.stories` — Get a user's current stories → `tikhub.x.instagram-v2-fetch-user-stories` $0.002 (+1 altri)
- `instagram.user.tagged` — List posts a user is tagged in → `tikhub.x.instagram-v1-fetch-user-tagged-posts` $0.001 (+2 altri)

## Kick (`kick`, Social)


## Kuaishou (`kuaishou`, Social)

- `kuaishou.comment.replies` — List replies to a comment → `tikhub.x.kuaishou-app-fetch-video-sub-comments` $0.001 (+1 altri)
- `kuaishou.feed.featured` — Browse the featured video feed → `tikhub.x.kuaishou-app-fetch-selection-feed` $0.001
- `kuaishou.hashtag.videos` — List videos under a hashtag → `tikhub.x.kuaishou-app-fetch-tag-feed` $0.001
- `kuaishou.hot.boards` — List the trending board categories → `tikhub.x.kuaishou-app-fetch-hot-board-categories` $0.001
- `kuaishou.hot.brands` — List trending brands right now → `tikhub.x.kuaishou-app-fetch-brand-top-list` $0.001
- `kuaishou.hot.creators` — List trending creators right now → `tikhub.x.kuaishou-app-fetch-hot-search-person` $0.001
- `kuaishou.hot.list` — Get the hot-search trending list → `tikhub.x.kuaishou-app-fetch-hot-board-detail` $0.001 (+2 altri)
- `kuaishou.hot.lives` — List top live streams right now → `tikhub.x.kuaishou-app-fetch-live-top-list` $0.001
- `kuaishou.hot.music` — List trending music tracks → `tikhub.x.kuaishou-app-fetch-music-ranking` $0.001
- `kuaishou.hot.products` — List trending shopping products → `tikhub.x.kuaishou-app-fetch-shopping-top-list` $0.001
- `kuaishou.search.general` — Search everything by keyword → `tikhub.x.kuaishou-app-search-comprehensive` $0.01
- `kuaishou.search.images` — Search photo posts by keyword → `tikhub.x.kuaishou-app-search-image` $0.01
- `kuaishou.search.lives` — Search live streams by keyword → `tikhub.x.kuaishou-app-search-live` $0.01
- `kuaishou.search.music` — Search music by keyword → `tikhub.x.kuaishou-app-search-music` $0.01
- `kuaishou.search.tags` — Search hashtags by keyword → `tikhub.x.kuaishou-app-search-tag` $0.01
- `kuaishou.search.users` — Search users by keyword → `tikhub.x.kuaishou-app-search-user-v2` $0.01 (+1 altri)
- `kuaishou.search.videos` — Search videos by keyword → `tikhub.x.kuaishou-app-search-video-v2` $0.01 (+2 altri)
- `kuaishou.user.collects` — List videos a user collected → `tikhub.x.kuaishou-web-fetch-user-collect` $0.01
- `kuaishou.user.hot_videos` — List a user's hot videos → `tikhub.x.kuaishou-app-fetch-user-hot-post` $0.001
- `kuaishou.user.live` — Check a user's live status → `tikhub.x.kuaishou-app-fetch-user-live-info` $0.001
- `kuaishou.user.live_replays` — List a user's live replays → `tikhub.x.kuaishou-web-fetch-user-live-replay` $0.01
- `kuaishou.user.profile` — Get a user's public profile → `scrapecreators.v1-kwai-profile` $0.00188 (+3 altri)
- `kuaishou.video.comments` — List a video's comments → `tikhub.x.kuaishou-app-fetch-video-comment` $0.001 (+1 altri)
- `kuaishou.video.detail` — Get a video's metadata & stats → `tikhub.x.kuaishou-app-fetch-one-video` $0.001 (+6 altri)

## Lemon8 (`lemon8`, Social)

- `lemon8.feed.discover` — Browse the discover feed → `tikhub.x.lemon8-app-fetch-discover-tab` $0.001
- `lemon8.hashtag.detail` — Get a hashtag's stats → `tikhub.x.lemon8-app-fetch-topic-info` $0.001
- `lemon8.hashtag.posts` — List posts under a hashtag → `tikhub.x.lemon8-app-fetch-topic-post-list` $0.001
- `lemon8.post.comments` — List a post's comments → `tikhub.x.lemon8-app-fetch-post-comment-list` $0.001
- `lemon8.post.detail` — Get a post's content & stats → `tikhub.x.lemon8-app-fetch-post-detail` $0.001
- `lemon8.search.posts` — Search posts by keyword → `tikhub.x.lemon8-app-fetch-search` $0.001
- `lemon8.search.trending` — List trending search keywords → `tikhub.x.lemon8-app-fetch-hot-search-keywords` $0.001
- `lemon8.user.followers` — List a user's followers → `tikhub.x.lemon8-app-fetch-user-follower-list` $0.001
- `lemon8.user.following` — List accounts a user follows → `tikhub.x.lemon8-app-fetch-user-following-list` $0.001
- `lemon8.user.profile` — Get a user's public profile → `tikhub.x.lemon8-app-fetch-user-profile` $0.001

## Link-in-bio pages (Linktree, Komi, Link.me, Pillar…) (`linkinbio`, Social)


## Pinterest (`pinterest`, Social)

- `pinterest.board.pins` — List pins on a board → `scrapecreators.v1-pinterest-board` $0.00188
- `pinterest.pin.detail` — Get a pin's details → `scrapecreators.v1-pinterest-pin` $0.00188
- `pinterest.search.pins` — Search pins by keyword → `scrapecreators.v1-pinterest-search` $0.00188
- `pinterest.user.boards` — List a user's boards → `scrapecreators.v1-pinterest-user-boards` $0.00188

## Pipixia (`pipixia`, Social)

- `pipixia.feed.home` — Browse the recommended home feed → `tikhub.x.pipixia-app-fetch-home-feed` $0.001
- `pipixia.feed.short_drama` — Browse the short-drama feed → `tikhub.x.pipixia-app-fetch-home-short-drama-feed` $0.001
- `pipixia.hashtag.detail` — Get a hashtag's stats → `tikhub.x.pipixia-app-fetch-hashtag-detail` $0.001
- `pipixia.hashtag.posts` — List posts under a hashtag → `tikhub.x.pipixia-app-fetch-hashtag-post-list` $0.001
- `pipixia.post.comments` — List a post's comments → `tikhub.x.pipixia-app-fetch-post-comment-list` $0.001
- `pipixia.post.detail` — Get a post's content & stats → `tikhub.x.pipixia-app-fetch-post-detail` $0.001 (+1 altri)
- `pipixia.search.posts` — Search posts by keyword → `tikhub.x.pipixia-app-fetch-search` $0.001
- `pipixia.trending.board.detail` — Get a hot board's ranked entries → `tikhub.x.pipixia-app-fetch-hot-search-board-detail` $0.001
- `pipixia.trending.boards` — List the hot-search boards → `tikhub.x.pipixia-app-fetch-hot-search-board-list` $0.001
- `pipixia.trending.words` — List current hot search terms → `tikhub.x.pipixia-app-fetch-hot-search-words` $0.001
- `pipixia.user.followers` — List a user's followers → `tikhub.x.pipixia-app-fetch-user-follower-list` $0.001
- `pipixia.user.following` — List accounts a user follows → `tikhub.x.pipixia-app-fetch-user-following-list` $0.001
- `pipixia.user.posts` — List a user's recent posts → `tikhub.x.pipixia-app-fetch-user-post-list` $0.001
- `pipixia.user.profile` — Get a user's public profile → `tikhub.x.pipixia-app-fetch-user-info` $0.001

## Postiz (`postiz`, Social)

- `postiz.channel.connect` — Create a link to connect a new channel → `postiz.postiz.channel.connect` gratis
- `postiz.channel.insights` — Get a channel's analytics over recent days → `postiz.postiz.channel.insights` gratis
- `postiz.channels.list` — List your connected social channels → `postiz.postiz.channels.list` gratis
- `postiz.groups.list` — List your customer groups of channels → `postiz.postiz.groups.list` gratis
- `postiz.media.list` — List your media library → `postiz.postiz.media.list` gratis
- `postiz.media.upload` — Upload an image or video from a URL for your posts → `postiz.postiz.media.upload` gratis
- `postiz.post.create` — Schedule or publish a post to your channels → `postiz.postiz.post.create` gratis
- `postiz.post.delete` — Delete a post and the rest of its group → `postiz.postiz.post.delete` gratis
- `postiz.post.insights` — Get a published post's analytics → `postiz.postiz.post.insights` gratis
- `postiz.posts.list` — List your posts in a date range → `postiz.postiz.posts.list` gratis
- `postiz.slot.find` — Find a channel's next free posting time → `postiz.postiz.slot.find` gratis
- `postiz.workspace.detail` — Get the connected workspace and who approved it → `postiz.postiz.workspace.detail` gratis

## Rumble (`rumble`, Social)

- `rumble.channel.videos` — List a channel's videos → `scrapecreators.v1-rumble-channel-videos` $0.00188
- `rumble.search.videos` — Search videos by keyword → `scrapecreators.v1-rumble-search` $0.00188
- `rumble.video.comments` — List a video's comments → `scrapecreators.v1-rumble-video-comments` $0.00188
- `rumble.video.detail` — Get a video's metadata & stats → `scrapecreators.v1-rumble-video` $0.00188
- `rumble.video.transcript` — Get a video's transcript → `scrapecreators.v1-rumble-video-transcript` $0.00188

## Snapchat (`snapchat`, Social)


## SoundCloud (`soundcloud`, Social)


## Spotify (`spotify`, Social)

- `spotify.album.detail` — Get album details → `scrapecreators.v1-spotify-album` $0.00188
- `spotify.artist.detail` — Get artist details → `scrapecreators.v1-spotify-artist` $0.00188
- `spotify.podcast.detail` — Get podcast details → `scrapecreators.v1-spotify-podcast` $0.00188
- `spotify.podcast.episodes` — List podcast episodes → `scrapecreators.v1-spotify-podcast-episodes` $0.00188
- `spotify.search` — Search tracks, artists, albums, podcasts, episodes and audiobooks → `scrapecreators.v1-spotify-search` $0.00188
- `spotify.track.detail` — Get track details → `scrapecreators.v1-spotify-track` $0.00188

## Threads (`threads`, Social)

- `threads.post.comments` — List a post's comments → `tikhub.x.threads-web-fetch-post-comments` $0.002
- `threads.post.detail` — Get a post's content & stats → `scrapecreators.v1-threads-post` $0.00188 (+2 altri)
- `threads.search.posts` — Search posts by keyword → `treg.threads.search.posts` $0.002 (+3 altri)
- `threads.search.profiles` — Search user profiles by keyword → `scrapecreators.v1-threads-search-users` $0.00188 (+1 altri)
- `threads.user.posts` — List a user's recent posts → `crawl4ai.threads.user.posts` $0.00165 (+2 altri)
- `threads.user.profile` — Get a user's public profile → `brightdata.threads-profiles` $0.0015/riga (+3 altri)
- `threads.user.replies` — List a user's replies → `tikhub.x.threads-web-fetch-user-replies` $0.002
- `threads.user.reposts` — List a user's reposts → `tikhub.x.threads-web-fetch-user-reposts` $0.002

## TikTok (`tiktok`, Social)

- `tiktok.comment.replies` — List replies to a comment → `treg.tiktok.comment.replies` $0.001 (+3 altri)
- `tiktok.feed.explore` — Browse explore-feed videos → `tikhub.x.tiktok-web-fetch-explore-post` $0.001
- `tiktok.feed.home` — Get the For You feed → `tikhub.x.tiktok-web-fetch-home-feed` $0.001 (+1 altri)
- `tiktok.hashtag.detail` — Get a hashtag's stats → `tikhub.tiktok.hashtag.detail` $0.001 (+1 altri)
- `tiktok.hashtag.videos` — List videos under a hashtag → `tikhub.tiktok.hashtag.videos` $0.001 (+1 altri)
- `tiktok.live.chat` — Read a live room's chat messages → `tikhub.x.tiktok-web-tiktok-live-room` gratis
- `tiktok.live.detail` — Get a live room's info & stats → `tikhub.x.tiktok-app-v3-fetch-live-room-info` $0.001 (+4 altri)
- `tiktok.live.gifts` — List a live room's gifts → `tikhub.x.tiktok-web-fetch-live-gift-list` $0.025
- `tiktok.live.rankings` — Browse top & trending live rooms → `tikhub.x.tiktok-app-v3-fetch-live-daily-rank` $0.001 (+2 altri)
- `tiktok.live.status` — Check if a live room is online → `tikhub.x.tiktok-app-v3-check-live-room-online` $0.001 (+4 altri)
- `tiktok.music.charts` — Browse trending music charts → `tikhub.x.tiktok-app-v3-fetch-music-chart-list` $0.001
- `tiktok.music.detail` — Get a song's detail & stats → `tikhub.x.tiktok-app-v3-fetch-music-detail` $0.001 (+1 altri)
- `tiktok.music.videos` — List videos using a song → `tikhub.x.tiktok-app-v3-fetch-music-video-list` $0.001 (+1 altri)
- `tiktok.search.general` — Search everything by keyword → `tikhub.x.tiktok-app-v3-fetch-general-search-result` $0.001 (+3 altri)
- `tiktok.search.hashtags` — Search hashtags by keyword → `tikhub.x.tiktok-app-v3-fetch-hashtag-search-result` $0.001 (+1 altri)
- `tiktok.search.insights` — See what people search on TikTok → `tikhub.x.tiktok-app-v3-fetch-creator-search-insights` $0.001 (+3 altri)
- `tiktok.search.lives` — Search live streams by keyword → `tikhub.x.tiktok-app-v3-fetch-live-search-result` $0.001 (+1 altri)
- `tiktok.search.music` — Search music by keyword → `tikhub.x.tiktok-app-v3-fetch-music-search-result` $0.001
- `tiktok.search.photos` — Search photo posts by keyword → `tikhub.x.tiktok-web-fetch-search-photo` $0.001
- `tiktok.search.places` — Search places and locations → `tikhub.x.tiktok-app-v3-fetch-location-search` $0.001
- `tiktok.search.suggestions` — Get search keyword suggestions → `tikhub.x.tiktok-web-fetch-search-keyword-suggest` $0.001 (+1 altri)
- `tiktok.search.users` — Search users by keyword → `treg.tiktok.search.users` $0.0012 (+5 altri)
- `tiktok.search.videos` — Search videos by keyword → `treg.tiktok.search.videos` $0.001 (+5 altri)
- `tiktok.trends.hashtags` — List trending hashtags right now → `anyapi.tiktok.trending_hashtags` $0.0012
- `tiktok.trends.searches` — List daily trending search terms → `tikhub.x.tiktok-web-fetch-trending-searchwords` $0.001
- `tiktok.user.country` — Look up an account's country → `tikhub.x.tiktok-app-v3-fetch-user-country-by-username` $0.001 (+1 altri)
- `tiktok.user.followers` — List a user's followers → `tikhub.x.tiktok-app-v3-fetch-user-follower-list` $0.001 (+3 altri)
- `tiktok.user.following` — List accounts a user follows → `tikhub.x.tiktok-app-v3-fetch-user-following-list` $0.001 (+3 altri)
- `tiktok.user.liked_videos` — List videos a user liked → `tikhub.x.tiktok-app-v3-fetch-user-like-videos` $0.001 (+1 altri)
- `tiktok.user.music` — List a user's sounds → `tikhub.x.tiktok-app-v3-fetch-user-music-list` $0.001
- `tiktok.user.playlists` — List a user's playlists → `tikhub.x.tiktok-web-fetch-user-mix` $0.001 (+1 altri)
- `tiktok.user.profile` — Get a user's public profile → `treg.tiktok.user.profile` $0.00095 (+9 altri)
- `tiktok.user.reposts` — List a user's reposted videos → `tikhub.x.tiktok-app-v3-fetch-user-repost-videos` $0.001 (+1 altri)
- `tiktok.user.similar` — Find similar creators → `tikhub.x.tiktok-app-v3-fetch-similar-user-recommendations` $0.001
- `tiktok.user.videos` — List a user's recent videos → `treg.tiktok.user.videos` $0.00087 (+9 altri)
- `tiktok.video.captions` — Get a video's captions or transcript → `scrapecreators.v1-tiktok-video-transcript` $0.00188 (+1 altri)
- `tiktok.video.comment_keywords` — Analyze a video's comment keywords → `tikhub.x.tiktok-analytics-fetch-comment-keywords` $0.001
- `tiktok.video.comments` — List a video's comments → `treg.tiktok.video.comments` $0.0005 (+7 altri)
- `tiktok.video.detail` — Get a video's metadata & stats → `treg.tiktok.video.detail` $0.00081 (+14 altri)
- `tiktok.video.draft` — Send a video to your inbox as a draft → `tiktok.tiktok.video.inbox.init` gratis
- `tiktok.video.fake_views` — Detect fake views on a video → `tikhub.x.tiktok-analytics-detect-fake-views` $0.01
- `tiktok.video.publish` — Publish a video to your profile → `tiktok.tiktok.video.publish.init` gratis

## Toutiao (`toutiao`, Social)

- `toutiao.article.detail` — Get an article's content & stats → `tikhub.x.toutiao-app-get-article-info` $0.001 (+1 altri)
- `toutiao.post.comments` — List a post's comments → `tikhub.x.toutiao-app-get-comments` $0.001
- `toutiao.search.articles` — Search articles by keyword → `justoneapi.toutiao-search-v2` $0.0738
- `toutiao.user.profile` — Get a user's public profile → `tikhub.x.toutiao-app-get-user-info` $0.001
- `toutiao.video.detail` — Get a video's metadata & stats → `tikhub.x.toutiao-app-get-video-info` $0.001 (+1 altri)

## Truth Social (`truthsocial`, Social)


## Twitch (`twitch`, Social)

- `twitch.clip.detail` — Get a clip's metadata & video URL → `scrapecreators.v1-twitch-clip` ?
- `twitch.user.profile` — Get a user's public profile → `scrapecreators.v1-twitch-profile` $0.00188
- `twitch.user.schedule` — List a user's scheduled events → `scrapecreators.v1-twitch-user-schedule` $0.00188
- `twitch.user.videos` — List a user's videos → `scrapecreators.v1-twitch-user-videos` $0.00188

## WeChat Channels (视频号 video) (`wechat-channels`, Social)

- `wechat-channels.collection.videos` — List videos in a collection → `tikhub.x.wechat-channels-v2-fetch-collection-videos` $0.01
- `wechat-channels.comment.replies` — List replies under a comment → `justoneapi.weixin-channels-get-video-sub-comment-v1` $0.02214
- `wechat-channels.live.detail` — Get a live stream's details → `tikhub.x.wechat-channels-v2-fetch-live-detail` $0.01
- `wechat-channels.live.history` — List a user's past live streams → `tikhub.x.wechat-channels-v2-fetch-live-history` $0.01
- `wechat-channels.search.users` — Search accounts by keyword → `justoneapi.weixin-channels-search-account-v3` $0.0738 (+1 altri)
- `wechat-channels.search.videos` — Search videos by keyword → `tikhub.x.wechat-channels-v2-fetch-search-channel-videos` $0.01 (+2 altri)
- `wechat-channels.user.collections` — List a user's video collections → `tikhub.x.wechat-channels-v2-fetch-user-collections` $0.01
- `wechat-channels.user.profile` — Get a user's public profile → `tikhub.x.wechat-channels-v2-fetch-channel-info` $0.01 (+1 altri)
- `wechat-channels.user.videos` — List a user's recent videos → `tikhub.x.wechat-channels-v2-fetch-user-videos` $0.01 (+1 altri)
- `wechat-channels.video.comments` — List a video's comments → `tikhub.x.wechat-channels-v2-fetch-video-comments` $0.01 (+1 altri)
- `wechat-channels.video.detail` — Get a video's metadata & stats → `tikhub.x.wechat-channels-v2-fetch-video-detail` $0.01 (+2 altri)
- `wechat-channels.video.download` — Get a video's download URL → `justoneapi.weixin-channels-get-video-download-url-v1` $0.04428

## WeChat Official Accounts (公众号 articles) (`wechat-mp`, Social)

- `wechat-mp.account.articles` — List an account's published articles → `tikhub.x.wechat-mp-v2-fetch-account-articles` $0.01 (+3 altri)
- `wechat-mp.account.profile` — Get an official account's profile → `tikhub.x.wechat-mp-v2-fetch-account-profile` $0.01 (+1 altri)
- `wechat-mp.article.ads` — List ads shown inside an article → `tikhub.x.wechat-mp-v2-fetch-article-ad` $0.01
- `wechat-mp.article.comments` — List an article's comments → `tikhub.x.wechat-mp-v2-fetch-article-comments` $0.01 (+1 altri)
- `wechat-mp.article.detail` — Get an article's full content → `tikhub.x.wechat-mp-v2-fetch-article-detail` $0.01 (+5 altri)
- `wechat-mp.article.related` — Find articles related to an article → `tikhub.x.wechat-mp-v2-fetch-related-articles` $0.01
- `wechat-mp.article.stats` — Get an article's read & like counts → `tikhub.x.wechat-mp-v2-fetch-article-stats` $0.01 (+2 altri)
- `wechat-mp.comment.replies` — List replies under a comment → `tikhub.x.wechat-mp-v2-fetch-comment-replies` $0.01 (+1 altri)
- `wechat-mp.search.accounts` — Search official accounts by keyword → `justoneapi.weixin-search-account-v1` $0.05904
- `wechat-mp.search.articles` — Search articles by keyword → `justoneapi.weixin-search-article-v1` $0.11808 (+1 altri)

## WeChat Search (搜一搜) (`wechat-search`, Social)

- `wechat-search.index` — Track a keyword's WeChat Index → `justoneapi.weixin-search-wechat-index-v1` $0.11808
- `wechat-search.miniprograms` — Search Mini Programs by keyword → `justoneapi.weixin-search-miniprogram-v1` $0.11808
- `wechat-search.results` — Search all content types by keyword → `tikhub.x.wechat-search-v2-fetch-search` $0.01
- `wechat-search.suggestions` — Get search suggestions for a keyword → `justoneapi.weixin-search-suggestions-v1` $0.11808

## Weibo (`weibo`, Social)

- `weibo.comment.replies` — List replies to a comment → `tikhub.x.weibo-web-v2-fetch-post-sub-comments` $0.001
- `weibo.feed.channel` — Browse a curated channel feed → `tikhub.x.weibo-app-fetch-video-featured-feed` $0.001
- `weibo.feed.recommend` — Browse the recommended home feed → `tikhub.x.weibo-app-fetch-home-recommend-feed` $0.001 (+1 altri)
- `weibo.post.comments` — List a post's comments → `tikhub.x.weibo-app-fetch-status-comments` $0.001 (+3 altri)
- `weibo.post.detail` — Get a post's content & stats → `treg.weibo.post.detail` $0.001 (+4 altri)
- `weibo.post.likes` — List who liked a post → `tikhub.x.weibo-app-fetch-status-likes` $0.001
- `weibo.post.reposts` — List a post's reposts → `tikhub.x.weibo-app-fetch-status-reposts` $0.001
- `weibo.search.ai` — Ask Weibo's AI search a question → `tikhub.x.weibo-app-fetch-ai-smart-search` $0.001 (+1 altri)
- `weibo.search.images` — Search image posts by keyword → `tikhub.x.weibo-web-v2-fetch-pic-search` $0.001
- `weibo.search.posts` — Search posts by keyword → `tikhub.x.weibo-app-fetch-search-all` $0.001 (+4 altri)
- `weibo.search.related` — Get related search suggestions → `tikhub.x.weibo-web-v2-fetch-ai-related-search` $0.001 (+1 altri)
- `weibo.search.topics` — Search topics by keyword → `tikhub.x.weibo-web-v2-fetch-topic-search` $0.001
- `weibo.search.users` — Search users by keyword → `tikhub.x.weibo-web-v2-fetch-user-search` $0.001
- `weibo.search.videos` — Search videos by keyword → `tikhub.x.weibo-web-v2-fetch-video-search` $0.001
- `weibo.trending.hot_search` — Get the hot-search ranking board → `tikhub.x.weibo-app-fetch-hot-search` $0.001 (+5 altri)
- `weibo.trending.posts` — List posts under a hot topic → `tikhub.x.weibo-web-v2-fetch-hot-ranking-timeline` $0.001
- `weibo.trending.rankings` — Get category trending leaderboards → `tikhub.x.weibo-web-v2-fetch-entertainment-ranking` $0.001 (+2 altri)
- `weibo.user.articles` — List a user's long-form articles → `tikhub.x.weibo-app-fetch-user-articles` $0.001
- `weibo.user.followers` — List a user's followers → `tikhub.x.weibo-web-v2-fetch-user-fans` $0.001 (+1 altri)
- `weibo.user.following` — List accounts a user follows → `tikhub.x.weibo-web-v2-fetch-user-following` $0.001 (+1 altri)
- `weibo.user.photos` — List a user's photo posts → `tikhub.x.weibo-app-fetch-user-album` $0.001
- `weibo.user.posts` — List a user's recent posts → `tikhub.x.weibo-app-fetch-user-profile-feed` $0.001 (+5 altri)
- `weibo.user.posts.search` — Search within a user's posts → `tikhub.x.weibo-web-v2-search-user-posts` $0.001 (+1 altri)
- `weibo.user.profile` — Get a user's public profile → `tikhub.x.weibo-app-fetch-user-info` $0.001 (+5 altri)
- `weibo.user.super_topics` — List super topics a user follows → `tikhub.x.weibo-app-fetch-user-super-topics` $0.001
- `weibo.user.video_collections` — Browse a user's video collections → `tikhub.x.weibo-web-v2-fetch-user-video-collection-detail` $0.001 (+1 altri)
- `weibo.user.videos` — List a user's videos → `tikhub.x.weibo-app-fetch-user-videos` $0.001 (+2 altri)
- `weibo.video.detail` — Get a video's metadata & stats → `tikhub.x.weibo-app-fetch-video-detail` $0.001

## Xiaohongshu (RED) (`xiaohongshu`, Social)

- `xiaohongshu.comment.replies` — List replies to a comment → `tikhub.x.xiaohongshu-app-v2-get-note-sub-comments` $0.01 (+1 altri)
- `xiaohongshu.creator.inspiration` — Browse trending content ideas for creators → `tikhub.x.xiaohongshu-app-v2-get-creator-hot-inspiration-feed` $0.01 (+1 altri)
- `xiaohongshu.feed.home` — Browse the recommended home feed → `tikhub.x.xiaohongshu-web-v3-fetch-homefeed` $0.01
- `xiaohongshu.note.comments` — List a note's comments → `treg.xiaohongshu.note.comments` $0.01 (+2 altri)
- `xiaohongshu.note.detail` — Get a note's content & stats → `tikhub.x.xiaohongshu-app-v2-get-image-note-detail` $0.01 (+4 altri)
- `xiaohongshu.product.detail` — Get a product's listing & price → `tikhub.x.xiaohongshu-app-v2-get-product-detail` $0.01
- `xiaohongshu.product.related` — Get related product recommendations → `tikhub.x.xiaohongshu-app-v2-get-product-recommendations` $0.01
- `xiaohongshu.product.reviews` — List a product's reviews & ratings → `tikhub.x.xiaohongshu-app-v2-get-product-review-overview` $0.01 (+1 altri)
- `xiaohongshu.search.groups` — Search group chats by keyword → `tikhub.x.xiaohongshu-app-v2-search-groups` $0.01
- `xiaohongshu.search.notes` — Search notes by keyword → `tikhub.x.xiaohongshu-app-v2-search-images` $0.01 (+3 altri)
- `xiaohongshu.search.products` — Search products by keyword → `tikhub.x.xiaohongshu-app-v2-search-products` $0.01
- `xiaohongshu.search.suggest` — Get search keyword suggestions → `tikhub.x.xiaohongshu-web-v3-fetch-search-suggest` $0.01 (+1 altri)
- `xiaohongshu.search.users` — Search users by keyword → `treg.xiaohongshu.search.users` $0.01 (+2 altri)
- `xiaohongshu.topic.detail` — Get a topic's stats → `tikhub.x.xiaohongshu-app-v2-get-topic-info` $0.01
- `xiaohongshu.topic.notes` — List notes under a topic → `tikhub.x.xiaohongshu-app-v2-get-topic-feed` $0.01 (+1 altri)
- `xiaohongshu.trending.hot_list` — Get the trending hot-search list → `justoneapi.xiaohongshu-hot-list-v1` $0.02214
- `xiaohongshu.trending.notes` — Find trending notes by keyword → `justoneapi.xiaohongshu-hot-search-v1` $0.02214
- `xiaohongshu.user.faved_notes` — List notes a user has collected → `tikhub.x.xiaohongshu-app-v2-get-user-faved-notes` $0.01
- `xiaohongshu.user.notes` — List a user's recent notes → `treg.xiaohongshu.user.notes` $0.01 (+2 altri)
- `xiaohongshu.user.profile` — Get a user's public profile → `treg.xiaohongshu.user.profile` $0.01 (+3 altri)

## Xigua Video (`xigua`, Social)

- `xigua.search.videos` — Search videos by keyword → `tikhub.x.xigua-app-v2-search-video` $0.001
- `xigua.user.profile` — Get a user's public profile → `tikhub.x.xigua-app-v2-fetch-user-info` $0.001
- `xigua.user.videos` — List a user's recent videos → `tikhub.x.xigua-app-v2-fetch-user-post-list` $0.001
- `xigua.video.comments` — List a video's comments → `tikhub.x.xigua-app-v2-fetch-video-comment-list` $0.001
- `xigua.video.detail` — Get a video's metadata & stats → `tikhub.x.xigua-app-v2-fetch-one-video` $0.001
- `xigua.video.play_url` — Get a video's playback URL → `tikhub.x.xigua-app-v2-fetch-one-video-play-url` $0.001

## Youku (`youku`, Social)

- `youku.search.videos` — Search videos by keyword → `justoneapi.youku-search-video-v1` $0.01476
- `youku.user.profile` — Get a user's public profile → `justoneapi.youku-get-user-detail-v1` $0.01476
- `youku.video.detail` — Get a video's metadata & stats → `justoneapi.youku-get-video-detail-v1` $0.01476

## Zhihu (`zhihu`, Social)

- `zhihu.answer.comments` — List an answer's comments → `justoneapi.zhihu-get-answer-comments-v1` $0.01476
- `zhihu.article.detail` — Get an article's content & stats → `justoneapi.zhihu-get-column-article-detail-v1` $0.01476
- `zhihu.column.articles` — List a column's articles → `justoneapi.zhihu-get-column-article-list-v1` $0.01476
- `zhihu.comment.replies` — List a comment's replies → `justoneapi.zhihu-get-comment-replies-v1` $0.01476
- `zhihu.question.answers` — List a question's answers → `justoneapi.zhihu-get-answer-list-v1` $0.01476
- `zhihu.search.content` — Search content by keyword → `justoneapi.zhihu-search-v1` $0.02952
- `zhihu.search.suggestions` — Get trending search suggestions → `tikhub.x.zhihu-web-fetch-preset-search` $0.001 (+1 altri)
- `zhihu.trending.list` — Get the trending hot list → `tikhub.x.zhihu-web-fetch-hot-list` $0.001 (+1 altri)
- `zhihu.user.articles` — List a user's published articles → `justoneapi.zhihu-get-user-articles-v1` $0.01476
- `zhihu.user.followed_collections` — List collections a user follows → `justoneapi.zhihu-get-user-follow-collections-v1` $0.01476
- `zhihu.user.followed_columns` — List columns a user follows → `justoneapi.zhihu-get-user-follow-columns-v1` $0.01476
- `zhihu.user.followed_questions` — List questions a user follows → `justoneapi.zhihu-get-user-follow-questions-v1` $0.01476
- `zhihu.user.followed_topics` — List topics a user follows → `justoneapi.zhihu-get-user-follow-topics-v1` $0.01476
- `zhihu.user.followers` — List a user's followers → `justoneapi.zhihu-get-user-followers-v1` $0.01476
- `zhihu.user.following` — List accounts a user follows → `justoneapi.zhihu-get-user-followees-v1` $0.01476
- `zhihu.user.profile` — Get a user's public profile → `justoneapi.zhihu-get-user-info-v1` $0.01476
- `zhihu.video.feed` — List the recommended video feed → `tikhub.x.zhihu-web-fetch-video-list` $0.001
