---
tags: [note, data, finance, sec, edgar]
---

# EDGAR Database

> **EDGAR** — the Electronic Data Gathering, Analysis, and Retrieval system — is the U.S. Securities and Exchange Commission's public archive of the documents that reporting issuers, insiders, funds and other regulated entities submit. It is a record of what a filer discloses, not a record of the filer itself.

## What EDGAR Is

> EDGAR is the primary system for submissions under the Securities Act of 1933, the Securities Exchange Act of 1934, the Trust Indenture Act of 1939 and the Investment Company Act of 1940. It is free to read and reuse, and it processes several thousand filings a day.

EDGAR began accepting electronic submissions in the mid-1990s (1994–1995). Its coverage is therefore historical rather than complete: paper filings before that are not in the system, and documents may be obtained only through a FOIA request.

| Who files | What they file |
| --- | --- |
| Public operating companies | Periodic reports, registration statements, current reports, proxy statements |
| Foreign private issuers | Annual and interim reports (20-F, 6-K) |
| Insiders and major holders | Ownership and transaction reports (Forms 3, 4, 5; Schedule 13D/13G) |
| Investment companies, ETFs and trusts | Registration statements, shareholder reports, annual reports |
| Other regulated filers | Municipal advisors, asset-backed issuers, employee plans and similar filers |

EDGAR is **not** a market-data feed, not a normalised fundamentals database and not a company registry. Several SEC datasets are published beside it rather than inside it: Financial Statement Data Sets, Fails-to-Deliver data, the 13(f) securities list, and Form ADV (at the separate Investment Adviser Public Disclosure site). Private companies do not file with the SEC, and some FDIC-supervised banks file with the FDIC instead.

## What It Carries

Here are the main categories of filings available in EDGAR.

### Periodic Reports

Routine reports that reporting companies must submit.

| Form | Description |
| --- | --- |
| **Form 10-K** | Annual report: business overview, risk factors, audited financial statements and management discussion. |
| **Form 10-Q** | Quarterly report: unaudited financial statements and management discussion. |
| **Form 8-K** | Current report on significant events — acquisitions, bankruptcy, leadership changes, material agreements, earnings releases. |

### Registration Statements and Offerings

Filed when a company registers securities or wants to go public.

| Form | Description |
| --- | --- |
| **Form S-1** | Initial registration for IPOs and other offerings by companies without an effective shelf. |
| **Form S-3** | Simplified registration for secondary offerings by companies that qualify for short-form registration. |
| **Form S-4** | Registration for mergers, acquisitions and exchange offers. |

### Insider and Ownership Filings

Monitor trading and ownership among executives and major shareholders.

| Form | Description |
| --- | --- |
| **Form 3** | Initial statement of beneficial ownership. |
| **Form 4** | Report of changes in insider ownership (purchases, sales, option exercises). |
| **Form 5** | Annual summary of insider transactions not reported earlier. |
| **Schedule 13D/13G** | Filed when someone acquires or holds 5% or more of a class of shares; 13D for activist stakes, 13G for passive holders. |

### Proxy Statements and Shareholder Information

Required for annual meetings and corporate governance disclosures.

| Form | Description |
| --- | --- |
| **DEF 14A (Proxy Statement)** | Information for shareholders before a vote — board members, compensation, proposals. |
| **Form 11-K** | Annual report of employee stock purchase, savings and similar plans. |

### Foreign Private Issuers

Alternative reporting forms for companies organised outside the United States.

| Form | Description |
| --- | --- |
| **Form 20-F** | Annual report for foreign private issuers. |
| **Form 6-K** | Interim report of material information furnished by a foreign issuer. |

### Funds and Other Specialized Forms

For specific activities, compliance areas and pooled-investment vehicles.

| Form | Description |
| --- | --- |
| **Form N-CSR** | Certified annual report of a registered investment company or ETF. |
| **Form N-PORT** | Monthly portfolio report of a registered fund; public versions are published quarterly. |
| **Form SD** | Conflict-minerals and other specialised disclosure. |
| **Form D** | Notice of an exempt offering of securities. |
| **Form ABS-15G** | Asset-backed issuer due-diligence and representation-and-warranty disclosure. |

Amended forms carry an `/A` suffix (10-K/A, S-1/A) and restate or add to the original filing.

## Access

### Web Surfaces

| Surface | What it gives |
| --- | --- |
| [Company search](https://www.sec.gov/edgar/searchedgar/companysearch) | Filings by company name, ticker or CIK; filing history and company landing page. |
| [Full-text search](https://www.sec.gov/edgar/search/) | Keyword search over the text of electronic filings since 2001, with form, date and location filters. |
| [Latest filings](https://www.sec.gov/cgi-bin/browse-edgar?action=getcurrent) | Filings as they are disseminated; available as RSS. |

### Machine-readable APIs

`data.sec.gov` serves JSON without authentication or an API key. The entity identifier is the 10-digit zero-padded Central Index Key (CIK).

| Endpoint | What it returns |
| --- | --- |
| `https://data.sec.gov/submissions/CIK##########.json` | Current filing history, names, tickers and exchanges for one CIK. Recent filings are in a fixed array; older ones are in linked pagination files. |
| `https://data.sec.gov/api/xbrl/companyconcept/CIK##########/us-gaap/AccountsPayableCurrent.json` | All disclosures of one taxonomy concept, by unit, for one company. |
| `https://data.sec.gov/api/xbrl/companyfacts/CIK##########.json` | All standard-taxonomy XBRL facts for one company. |
| `https://data.sec.gov/api/xbrl/frames/us-gaap/AccountsPayableCurrent/USD/CY2019Q1I.json` | One fact per entity for a calendar period, across companies. |

### Bulk Data and Indexes

- `https://www.sec.gov/Archives/edgar/daily-index/bulkdata/submissions.zip` — all Submissions API JSON, rebuilt nightly.
- `https://www.sec.gov/Archives/edgar/daily-index/xbrl/companyfacts.zip` — all Company Facts API JSON, rebuilt nightly.
- `https://www.sec.gov/Archives/edgar/daily-index/` and `https://www.sec.gov/Archives/edgar/full-index/` — daily and quarterly filing indexes.
- `https://www.sec.gov/include/ticker.txt` and `https://www.sec.gov/files/company_tickers.json` — ticker–CIK–name maps (not guarantees of accuracy).

### Access Rules

- Declare a `User-Agent` with a contact address in request headers.
- The SEC's stated maximum access rate is **10 requests per second**; it is monitored, and exceeding it can lead to an access denial.
- `data.sec.gov` does not support CORS, so browser-direct calls fail; fetch server-side or from a local script.
- Filings typically appear on `sec.gov` within 1–3 minutes of the EDGAR acceptance timestamp; the lag grows under load.
- The API JSON is updated throughout the day; the bulk ZIPs are republished overnight.

## The Record and Its Limits

> The filing is a disclosure made at a date, about a period, under a taxonomy. Each of those qualifications is a place where the record can mislead a naive reader.

| Limit | What it does | How it bites |
| --- | --- | --- |
| **Filing date vs period vs acceptance** | The filing date, the period of report and the acceptance timestamp are three different dates | An event after the period end can appear in a filing dated before the next period closes; time-series joins on the wrong date create look-ahead |
| **Amendments and restatements** | 10-K/A and 10-Q/A revise earlier numbers | The latest revision is not what was known at the time; point-in-time work must keep the as-filed value |
| **XBRL extension taxonomies** | Companies add custom tags beyond US-GAAP or IFRS | Comparable concepts hide under different tags; a standard tag may be absent or duplicated |
| **Company Facts is numeric only** | The API aggregates numeric facts from non-custom taxonomies | Narrative disclosures, accounting policies and segment detail stay in the filing text, not the fact set |
| **Taxonomy and unit changes** | Taxonomy versions, unit measures and dimensions change over time | A long series needs concept mapping and unit normalisation, not a blind concatenation |
| **Foreign private issuers** | 20-F and 6-K use IFRS and a different reporting cadence | US-GAAP-focused pipelines silently drop them; 6-K is event-driven, not quarterly |
| **Funds and trusts** | N-CSR, N-PORT, 11-K and ABS filings have their own structures | A company-facts join treats them as missing or odd-shaped entities |
| **CIK identity** | CIK is stable, but names, tickers and corporate form change | Ticker joins break on rename, merger and delisting; CIK is the durable key |
| **Coverage starts late** | Electronic filings from the mid-1990s; full-text search only from 2001 | Long-horizon studies need other sources for earlier periods; pre-2001 text search is unavailable |
| **Filing lag** | The event happened before the filing date | Academic and trading signals must use the filing or acceptance date, not the period end |
| **No private companies** | Only SEC registrants and filers appear | The record is the listed and regulated population, not the economy |

## Using EDGAR as a Dataset

- **Point-in-time first.** Keep the accession number, filing date, acceptance timestamp and period of report for every fact. Store the as-filed value and the latest amendment separately; a backtest that uses the latest revision is using future information.
- **Provenance chain.** A datum from EDGAR is: `CIK → accession number → document → XBRL tag and context (period, unit, dimensions)`, or a page and paragraph in the filing text. Without the chain the number is not reproducible.
- **Join on the right keys.** CIK for the entity; accession number for the filing; form type plus period for the report. Ticker and company name are display attributes, not keys.
- **Treat XBRL as a claim, not a truth.** Standard tags vary in meaning by filer, custom tags carry much of the detail, and restatements rewrite the past. Cross-check the fact against the statement face before using it in a derived measure.
- **Remember the derivation rule.** A margin, growth rate, ratio or index computed from filings is a derived measurement: it inherits the tagging, restatement and coverage errors of its sources and adds its own window and formula choices.

## References

- [About EDGAR](https://www.sec.gov/submit-filings/about-edgar)
- [EDGAR Full-Text Search](https://www.sec.gov/edgar/search/)
- [EDGAR Company Search](https://www.sec.gov/edgar/searchedgar/companysearch)
- [Latest Filings Received and Processed at the SEC](https://www.sec.gov/cgi-bin/browse-edgar?action=getcurrent)
- [Forms Index](https://www.sec.gov/submit-filings/forms-index)
- [EDGAR Application Programming Interfaces](https://www.sec.gov/search-filings/edgar-application-programming-interfaces)
- [Accessing EDGAR Data](https://www.sec.gov/search-filings/edgar-search-assistance/accessing-edgar-data)
- [SEC.gov Webmaster FAQ — Developers](https://www.sec.gov/os/webmaster-faq#developers)
- [EDGAR Full-Text Search FAQ](https://www.sec.gov/edgar/searchedgar/edgarfulltextfaq.htm)
- [EDGAR Filer Manual](https://www.sec.gov/submit-filings/edgar-filer-manual)
