#!/usr/bin/env python3
"""
Epistecnica combined server.

One stdlib HTTP server serving the local surfaces:

  /                     -> the hub (src/app/index.html)
  /docs                 -> site-wide documentation (src/app/docs.html)
  /corpus/...           -> the unified corpus (src/corpus/):
                           the catalog + global viewer + generated indexes
                           (app/), and the notes/, documents/ and courses/
                           content trees
  /glossarium/...       -> static files from src/glossarium/app/ (the lexical
                           corpus: catalog, term view, select-a-word lookup)
  /qa/...               -> static files from src/qa/app/ (the Q/A log: catalog
                           and single-entry viewer over data/qa.json)
  /shared/...           -> static files from src/app/shared/ (the nav search
                           included by every surface)
  /assets/...           -> static files from src/app/assets/ (the shared
                           corpus-image store)

The ontology graphs are no longer served here (they moved to the
Autoregia Personal Knowledge System, http://localhost:8088/pks/).
Legacy prefixes redirect:

  /epistemica/...       -> 302 /corpus/notes/epistemica/ees.html
  /tecnica/...          -> 302 /corpus/notes/epistemica/ees.html

Legacy REES paths redirect to their EES equivalents:

  /corpus/notes/epistemica/rees.* -> 302 /corpus/notes/epistemica/ees.*

and the service exposes these endpoints:

  GET  /api/health       -> liveness probe for the service
  GET  /api/index/status -> live index-build progress (see bin/index_jobs.py)
  POST /api/index/build  -> queue an index build (opt-in, see INDEX_API_ENV)

Index builds are chunked and asynchronous: the POST returns at once, the
build runs in a detached child process, and the status endpoint reports
done/total/pct per builder so no page has to wait for a rebuild. On startup
the server also spawns a build when the indexes are not built yet.

Notes-catalog pins are browser-local (localStorage); there is no pins API.

The pages fetch everything relative, so the catalog app at /corpus/
fetches data/library-index.json from src/app/data/, and the global
viewer fetches notes/, documents/ and courses/ from src/corpus/.

Usage:

    python bin/serve.py
    python bin/serve.py --port 8000
"""

import argparse
import json
import os
import sys
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from urllib.parse import parse_qs, urlencode

REPO = Path(__file__).resolve().parent.parent

HUB_HEALTH_ENDPOINT = "/api/health"

# Index-build API. Off by default so a public deployment cannot be pushed
# into a CPU-heavy rebuild from the internet; `make run` turns it on for dev.
INDEX_API_ENV = "EPISTECNICA_ALLOW_INDEX_API"
INDEX_STATUS_ENDPOINT = "/api/index/status"
INDEX_BUILD_ENDPOINT = "/api/index/build"

CORPUS_PREFIX = "/corpus"
CORPUS_DATA = "src/corpus"

GLOSSARIUM_PREFIX = "/glossarium"
GLOSSARIUM_MOUNT = "src/glossarium/app"

QA_PREFIX = "/qa"
QA_MOUNT = "src/qa/app"

SHARED_PREFIX = "/shared"
SHARED_MOUNT = "src/app/shared"

# Retired dataset prefixes: the local graphs moved to the Autoregia PKS, so their
# old URLs redirect to the local guide (the EES atlas).
LEGACY_REDIRECT_PREFIXES = ("/epistemica", "/tecnica")
LEGACY_REDIRECT_TARGET = "/corpus/notes/epistemica/ees.html"

# The atlas, tree store, and note were renamed from REES to EES. Keep old
# bookmarks working by redirecting the old paths to the new ones.
LEGACY_NOTE_REDIRECTS = {
    "/note/data/epistemica/rees.html": "/corpus/notes/epistemica/ees.html",
    "/note/data/epistemica/rees.json": "/corpus/notes/epistemica/ees.json",
    "/note/data/epistemica/rees.md": "/corpus/notes/epistemica/ees.md",
    "/notes/data/epistemica/rees.html": "/corpus/notes/epistemica/ees.html",
    "/notes/data/epistemica/rees.json": "/corpus/notes/epistemica/ees.json",
    "/notes/data/epistemica/rees.md": "/corpus/notes/epistemica/ees.md",
    "/corpus/notes/epistemica/rees.html": "/corpus/notes/epistemica/ees.html",
    "/corpus/notes/epistemica/rees.json": "/corpus/notes/epistemica/ees.json",
    "/corpus/notes/epistemica/rees.md": "/corpus/notes/epistemica/ees.md",
}

# The browser probes /favicon.ico at the host root whenever a page has no
# explicit icon link; only the hub and graph declare one, so route the probe
# to the real asset under img/ instead of letting it 404.
FAVICON_ENDPOINT = "/favicon.ico"
FAVICON_TARGET = "/img/favicon.ico"

# The public/polity corpus moved into the koinomia domain shelf. Old content
# URLs redirect to the new paths; the source readme stubs stay served so their
# directory links keep a landing page.
KOINOMIA_POLITY_OLD = "/corpus/notes/social/actor/public/polity"
KOINOMIA_POLITY_NEW = "/corpus/notes/social/collective/polity"
KOINOMIA_ACTOR_OLD = "/corpus/notes/social/actor/public/"
KOINOMIA_ACTOR_NEW = "/corpus/notes/social/collective/governance/actor/"
KOINOMIA_ACTION_OLD = "/corpus/notes/social/dynamic/action/public/"
KOINOMIA_ACTION_NEW = "/corpus/notes/social/collective/governance/"
KOINOMIA_POLITY_MD_OLD = "/corpus/notes/social/actor/collective/polity.md"
KOINOMIA_POLITY_MD_NEW = "/corpus/notes/social/collective/polity/polity.md"
KOINOMIA_WORLD_MD_OLD = "/corpus/notes/social/actor/public/polity/world.md"
KOINOMIA_WORLD_MD_PREV = "/corpus/notes/social/koinomia/polity/world.md"
KOINOMIA_WORLD_MD_CURRENT = "/corpus/notes/social/koinomia/world.md"
KOINOMIA_WORLD_MD_NEW = "/corpus/notes/social/collective/space/world.md"
KOINOMIA_REGION_MD_OLD = "/corpus/notes/social/region.md"
KOINOMIA_REGION_MD_META = "/corpus/notes/social/meta/region.md"
KOINOMIA_REGION_MD_CURRENT = "/corpus/notes/social/koinomia/region.md"
KOINOMIA_REGION_MD_NEW = "/corpus/notes/social/collective/space/region.md"
KOINOMIA_DOMAIN_OLD = "/corpus/notes/social/koinomia/action/problem/dimension"
KOINOMIA_DOMAIN_PREV = "/corpus/notes/social/koinomia/action/domain"
KOINOMIA_DOMAIN_NEW = "/corpus/notes/social/collective/governance/"
ACTION_PROBLEM_OLD = "/corpus/notes/social/collective/governance/action/problem/"
ACTION_INSTRUMENT_OLD = "/corpus/notes/social/collective/governance/action/instrument/"
ACTION_PROBLEM_MD = "/corpus/notes/social/collective/governance/problem.md"
ACTION_INSTRUMENT_MD = "/corpus/notes/social/collective/governance/instrument.md"
ACTION_ROOT = "/corpus/notes/social/collective/governance/"
ACTION_OLD_PREFIX = "/corpus/notes/social/collective/governance/action/"
GOVERNANCE_GENERAL_OLD = "/corpus/notes/social/collective/governance/general/"
GOVERNANCE_GENERAL_MOVED = {
    "general/src/director-appointment-process.md": "bureaucracy/director-appointment-process.md",
    "general/src/recognition.md": "bureaucracy/recognition.md",
    "general/unclassified-tools.md": "instrument.md",
}
RESEARCH_SYSTEMS_MOVED = {
    "/corpus/notes/social/meta/basic-research-system.md": "/corpus/notes/social/collective/governance/domain/research/basic-research-system.md",
    "/corpus/notes/social/meta/technical-research-system.md": "/corpus/notes/social/collective/governance/domain/research/technical-research-system.md",
}
INSTITUTIONAL_OLD = "/corpus/notes/social/collective/governance/system/institutional/"
INSTITUTIONAL_PREV = "/corpus/notes/social/collective/governance/institutional/"
INSTITUTIONAL_MOVED = {
    "regulation-and-governance.md": "instrument.md",
    "supply-chain-security.md": "domain/production/supply-chain-security.md",
    "industry-association.md": "domain/production/industry-association.md",
    "cluster-representative-association.md": "domain/production/cluster-representative-association.md",
    "cameralist-and-colbertist-instruments.md": "informe/cameralism.md",
    "institutional-design.md": "system/readme.md",
}
ACTION_README_OLD = "/corpus/notes/social/collective/governance/action/readme.md"
ACTION_README_NEW = "/corpus/notes/social/collective/governance/collective-action.md"
GOVERNANCE_MD_OLD = "/corpus/notes/social/collective/governance/governance.md"
GOVERNANCE_MD_NEW = "/corpus/notes/social/collective/governance/readme.md"
GOVERNANCE_DOMAINS = {
    "labor", "legal", "infrastructure", "market", "regulation", "production",
    "urbanism", "finance", "monetary", "education", "health", "research",
    "state", "cognition", "communication", "computation", "international",
}
GOVERNANCE_DOMAIN_ROOT = "/corpus/notes/social/collective/governance/domain/"
GOVERNANCE_RECLASSIFIED = {
    "/corpus/notes/social/collective/governance/government.md": "system/government.md",
    "/corpus/notes/social/collective/governance/procurement.md": "system/procurement.md",
    "/corpus/notes/social/collective/governance/public-agency.md": "actor/public-agency.md",
    "/corpus/notes/social/collective/governance/corruption.md": "failure/corruption.md",
    "/corpus/notes/social/collective/governance/justice.md": "domain/legal/justice.md",
    "/corpus/notes/social/collective/governance/protectionism.md": "domain/market/protectionism.md",
    "/corpus/notes/social/collective/governance/tarrif.md": "domain/market/tarrif.md",
    "/corpus/notes/social/collective/governance/upgrading.md": "domain/production/upgrading.md",
    "/corpus/notes/social/collective/governance/tecno-productive-policy-toolbox.md": "domain/production/tecno-productive-policy-toolbox.md",
    "/corpus/notes/social/collective/governance/productive-policy.md": "domain/production/productive-policy.md",
}
GOVERNANCE_RECLASSIFIED_DIRS = {
    "/corpus/notes/social/collective/governance/miscellanea/": "domain/miscellanea/",
}
BUREAUCRACY_OLD_DIR = "/corpus/notes/social/collective/governance/domain/bureaucracy/"
BUREAUCRACY_NEW_DIR = "/corpus/notes/social/collective/governance/bureaucracy/"
BUREAUCRACY_ROOT_NEW = "/corpus/notes/social/collective/governance/bureaucracy/"
BUREAUCRACY_MOVED = {
    "/corpus/notes/social/collective/governance/administration.md": "system/administration.md",
    "/corpus/notes/social/collective/governance/civil-service.md": "bureaucracy/civil-service.md",
    "/corpus/notes/social/collective/governance/gov-wide-administration.md": "system/gov-wide-administration.md",
    "/corpus/notes/social/collective/governance/hru.md": "bureaucracy/hru.md",
    "/corpus/notes/social/collective/governance/mandarinate.md": "bureaucracy/mandarinate.md",
    "/corpus/notes/social/collective/governance/course-of-honors.md": "bureaucracy/course-of-honors.md",
}
REPRESENTATION_OLD = "/corpus/notes/social/collective/governance/representation.md"
REPRESENTATION_NEW = "/corpus/notes/social/collective/governance/representation/representation.md"
REPRESENTATION_SYSTEM_OLD = "/corpus/notes/social/collective/governance/representation-system.md"
REPRESENTATION_SYSTEM_NEW = "/corpus/notes/social/collective/governance/representation/representation-system.md"
EXECUTION_ADMIN_OLD = "/corpus/notes/social/collective/governance/bureaucracy/administration.md"
EXECUTION_ADMIN_NEW = "/corpus/notes/social/collective/governance/system/administration.md"
EXECUTION_GOVWIDE_OLD = "/corpus/notes/social/collective/governance/bureaucracy/gov-wide-administration.md"
EXECUTION_GOVWIDE_NEW = "/corpus/notes/social/collective/governance/system/gov-wide-administration.md"
STATE_DOMAIN_OLD = "/corpus/notes/social/collective/governance/domain/state/"
STATE_FINANCE_NEW = "/corpus/notes/social/collective/governance/domain/finance/"
STATE_ROOT_NEW = "/corpus/notes/social/collective/governance/"
STATE_REST = {
    "corruption.md": "corruption.md",
    "government.md": "government.md",
    "justice/justice.md": "justice.md",
    "procurement/procurement.md": "procurement.md",
    "representation/representation.md": "representation.md",
    "governance/governance.md": "readme.md",
}


def governance_dest(rest: str) -> str:
    """Map a post-action path to the current governance tree (domain-aware)."""
    if rest in GOVERNANCE_GENERAL_MOVED:
        return ACTION_ROOT + GOVERNANCE_GENERAL_MOVED[rest]
    if rest in ("general", "general/"):
        return ACTION_ROOT + "bureaucracy/"
    if rest in ("institutional", "institutional/"):
        return ACTION_ROOT + "instrument.md"
    if rest.startswith("institutional/"):
        return ACTION_ROOT + INSTITUTIONAL_MOVED.get(rest[len("institutional/"):], "instrument.md")
    head = rest.split("/", 1)[0]
    if head in GOVERNANCE_DOMAINS:
        return GOVERNANCE_DOMAIN_ROOT + rest
    return ACTION_ROOT + rest
INVESTMENT_MD_PREV = "/corpus/notes/social/koinomia/action/domain/investment/investment.md"
INVESTMENT_MD_ALLOC = "/corpus/notes/social/koinomia/action/domain/finance/state-capital-allocation.md"
INVESTMENT_MD_ALLOC_FLAT = "/corpus/notes/social/koinomia/action/problem/finance/state-capital-allocation.md"
INVESTMENT_MD_NEW = "/corpus/notes/social/collective/governance/domain/finance/investment.md"
URBANISM_SOCIAL = "/corpus/notes/social/koinomia/action/problem/urbanism/"
URBANISM_TECH = "/corpus/notes/technica/urbantecnica/"
URBANISM_MOVED = {
    "architecture.md",
    "cartogram.md",
    "microclimate-engineering.md",
    "residential-building.md",
    "thermal-power-station.md",
    "urban-design.md",
    "urban-drainage-system.md",
    "urban-mobility.md",
    "waste-management-valorisation.md",
}
BEHAVIOR_MODEL_OLD = "/corpus/notes/nature/life/organism/human/behavioral/conceptual-model-behavioral"
BEHAVIOR_MODEL_DIR = "/corpus/notes/nature/life/organism/human/behavioral/"
BEHAVIOR_SOCIAL = "/corpus/notes/social/dynamic/behavior/"
HUMAN_LANGUAGE_MD = "/corpus/notes/nature/life/organism/human/language.md"
COGNITIVE_MODEL_OLD = "/corpus/notes/nature/life/organism/human/cognitive/conceptual-model-cognition/"
COGNITIVE_DIR = "/corpus/notes/nature/life/organism/human/cognitive/"
HUMAN_LANGUAGE_DIR = "/corpus/notes/nature/life/organism/human/language/"
HUMAN_LANGUAGE_MOVED = {
    "language-acquisition.md",
    "human-language-origin.md",
    "grammar.md",
    "grammatical-tense.md",
    "syntax.md",
    "name.md",
    "castellano.md",
    "english.md",
    "french.md",
    "german.md",
    "greek.md",
    "hebrew.md",
    "latin.md",
    "polish.md",
    "swedish.md",
}
PRIVATE_ACTOR_OLD = "/corpus/notes/social/actor/actor.md"
PRIVATE_ACTOR_NEW = "/corpus/notes/social/actor/private-actor.md"
PUBLIC_AGENCY_OLD = "/corpus/notes/social/koinomia/action/agency.md"
PUBLIC_AGENCY_NEW = "/corpus/notes/social/collective/governance/actor/public-agency.md"
HUMAN_BEHAVIORAL_OLD = "/corpus/notes/nature/life/organism/human/behavioral.md"
HUMAN_BEHAVIORAL_NEW = "/corpus/notes/social/dynamic/behavior/human/behavioral.md"
REPRESENTATION_OLD = "/corpus/notes/social/koinomia/representation/"
REPRESENTATION_NEW = "/corpus/notes/social/representation/"
ATLAS_PO_OLD = "/corpus/notes/social/koinomia/actor/atlas/"
ATLAS_GOV_SHELF_OLD = "/corpus/notes/social/koinomia/governance/atlas/"
ATLAS_ACTION_OLD = "/corpus/notes/social/koinomia/action/atlas/"
REPRESENTATION_DIR = "/corpus/notes/social/collective/representation/"
LEGISLATURE_REPR_OLD = "/corpus/notes/social/koinomia/actor/legislature/representation-systems.md"
LEGISLATURE_REPR_NEW = "/corpus/notes/social/collective/governance/representation-systems.md"
LEGISLATURE_COMMITTEE_OLD = "/corpus/notes/social/koinomia/actor/legislature/swe/committee-of-ways-and-means.md"
LEGISLATURE_COMMITTEE_NEW = "/corpus/notes/social/collective/governance/actor/instance/administration/committee-of-ways-and-means.md"
PUBLIC_EMPLOYEE_OLD = "/corpus/notes/social/koinomia/actor/instance/employee.md"
PUBLIC_EMPLOYEE_NEW = "/corpus/notes/social/collective/governance/actor/type/employee.md"
PUBLIC_ACTOR_OLD = "/corpus/notes/social/koinomia/actor/public-organization.md"
PUBLIC_ACTOR_NEW = "/corpus/notes/social/collective/governance/actor/readme.md"
PUBLIC_TYPE_OLD = "/corpus/notes/social/koinomia/actor/"
PUBLIC_TYPE_NEW = "/corpus/notes/social/collective/governance/actor/type/"
PUBLIC_TYPE_MOVED = {
    "government.md",
    "municipal-government.md",
    "statutory-corporation.md",
    "incorporated-administrative-agency.md",
    "public-inquiry.md",
    "royal-commission.md",
    "pri.md",
}
HRU_OLD = "/corpus/notes/social/koinomia/actor/instance/hru.md"
HRU_NEW = "/corpus/notes/social/collective/governance/bureaucracy/hru.md"
SUZHOU_OLD = "/corpus/notes/social/koinomia/actor/instance/suzhou-industrial-park.md"
SUZHOU_NEW = "/corpus/notes/social/collective/governance/writing/case/suzhou-industrial-park.md"
INTL_POLITY_OLD = "/corpus/notes/social/koinomia/polity/international/"
INTL_ACTOR_NEW = "/corpus/notes/social/collective/governance/actor/instance/international/"
INTL_MOVED = {
    "comision-economica-para-america-latina-y-el-caribe.md",
    "nordic-council-of-ministers.md",
    "oecd.md",
    "onu.md",
    "wto.md",
}
POLITY_MD = "/corpus/notes/social/collective/polity/polity.md"
ATLAS_GOV_OLD = "/corpus/notes/social/koinomia/actor/atlas/gov-wide-administration"
ATLAS_GOV_NEW = "/corpus/notes/social/collective/governance/atlas/gov-wide-administration"
POLITY_DIR_OLD = "/corpus/notes/social/koinomia/polity/"
POLITY_DIR_NEW = "/corpus/notes/social/collective/polity/"
COLLECTIVE_OLD = "/corpus/notes/social/actor/collective/"
COLLECTIVE_NEW = "/corpus/notes/social/collective/"
GOVERNANCE_DIR = "/corpus/notes/social/collective/governance/"
GOVERNANCE_MOVED = {
    "/corpus/notes/social/koinomia/actor/administration.md": GOVERNANCE_DIR + "administration.md",
    "/corpus/notes/social/koinomia/actor/civil-service.md": GOVERNANCE_DIR + "civil-service.md",
    "/corpus/notes/social/koinomia/actor/gov-wide-administration.md": GOVERNANCE_DIR + "gov-wide-administration.md",
    "/corpus/notes/social/koinomia/action/informe/mandarinate.md": GOVERNANCE_DIR + "mandarinate.md",
    "/corpus/notes/social/koinomia/action/informe/course-of-honors.md": GOVERNANCE_DIR + "course-of-honors.md",
    "/corpus/notes/social/koinomia/action/informe/informe.md": GOVERNANCE_DIR + "readme.md",
}
GROUP_MD_OLD = "/corpus/notes/social/actor/private/group/group.md"
GROUP_MD_NEW = "/corpus/notes/epistemica/singular/social-group-modelling.md"
TRADING_HOUSE_OLD = "/corpus/notes/technica/production/industry/commerce/trading.md"
TRADING_HOUSE_NEW = "/corpus/notes/social/actor/trading-house.md"
GUIDANCE_OLD = "/corpus/notes/social/koinomia/action/guidance/"
POLICY_NEW = "/corpus/notes/social/dynamic/action/guidance/policy.md"
COMMODITY_NEW = "/corpus/notes/social/coordinator/market/instance/commodity/commodity-trading-system.md"
TALENT_RESEARCH = "/corpus/notes/social/dynamic/research/talent-attraction.md"
MSTP_OLD = "/corpus/notes/social/dynamic/action/organization/medical-scientist-training-program.md"
MSTP_NEW = "/corpus/notes/social/collective/governance/writing/case/medical-scientist-training-program.md"
INSTANCE_FROM = "/corpus/notes/social/koinomia/action/informe/"
INSTANCE_TO = "/corpus/notes/social/collective/governance/writing/case/"
ACTION_INSTANCE_OLD = "/corpus/notes/social/collective/governance/action/instance/"
ACTION_CASE_NEW = "/corpus/notes/social/collective/governance/writing/case/"
INFORME_FLAT = "/corpus/notes/social/koinomia/action/informe/"
GUIDANCE_DIR = "/corpus/notes/social/dynamic/action/guidance/"
INFORME_FRAMEWORK = {
    "change-framework.md",
    "social-region-change-toolkit-foundation.md",
}
ECONOMIC_STATECRAFT_OLD = "/corpus/notes/miscellanea/unclassified/the-art-of-economic-statecraft.md"
ECONOMIC_STATECRAFT_LEGACY = "/corpus/notes/unclassified/the-art-of-economic-statecraft.md"
ECONOMIC_STATECRAFT_NEW = "/corpus/notes/social/collective/governance/writing/informe/the-art-of-economic-statecraft.md"
INSTANCE_MOVED = {
    "case-study-2030-agenda-for-sustainable-development.md",
    "case-study-brazil-agricultural-industry.md",
    "case-study-china-go-global.md",
    "case-study-china-national-key-technologies-rd-program.md",
    "case-study-china-program-863.md",
    "case-study-china-program-973.md",
    "case-study-emergence-of-sweden-textile-productive.md",
    "case-study-innovation-fund-for-small-and-medium-technology-based-firms-innofund-program.md",
    "case-study-invest-2035-the-uks-modern-industrial.md",
    "case-study-nova-industria-brasil.md",
    "case-study-singapore-tecnoproductive-development.md",
    "case-study-sweden-industrilization.md",
    "china-financing-policy.md",
    "china-industrial-policy.md",
    "china-infrastructure-policy.md",
    "china-innovation-policy.md",
    "finland-innovation-policy.md",
    "israel-innovation-policy.md",
    "korean-trade-policy.md",
    "analisis-ley-1-12-estrategia-nacional-de-desarrollo.md",
    "estrategia-de-desarrollo-industrial-de-canarias-20.md",
    "eu-smart-specialisation-strategy.md",
    "materials-genome-initiative.md",
    "programa-gripen-brasileiro.md",
    "specialized-smes-program.md",
    "china-five-year-plan.md",
    "hong-kong-five-year-plan.md",
    "india-five-year-plan.md",
    "south-korea-five-year-plan.md",
    "soviet-five-year-plan.md",
    "t-paps.md",
    "medical-scientist-training-program.md",
}
KOINOMIA_STUBS = {
    "/corpus/notes/social/actor/public/readme.md",
    "/corpus/notes/social/dynamic/action/public/readme.md",
}
KOINOMIA_POLITY_ROOT_FILES = {
    "index.html",
    "data.json",
    "flags.json",
    "gana-sangha.md",
    "coto-misto.md",
    "polity.md",
    "readme.md",
    "mar-node.json",
    "srb-node.json",
    "sun-node.json",
    "instance",
    "international",
}

class HubHandler(SimpleHTTPRequestHandler):
    """Hub statics + corpus mounts."""

    # ------------------------------------------------------------------
    # Static path remapping
    # ------------------------------------------------------------------

    def translate_path(self, path):
        """Map URL prefixes onto on-disk directories.

        /                -> <repo>/src/app/index.html (the hub)
        /docs[.html]     -> <repo>/src/app/docs.html
        /explorer.html      -> <repo>/src/app/explorer.html (directory explorer)
        /view.html       -> <repo>/src/app/view.html (global viewer; /note.html aliases it)
        /corpus.css      -> <repo>/src/app/corpus.css
        /vendor/...      -> <repo>/src/app/vendor/...
        /corpus/notes/... -> <repo>/src/corpus/notes/...
        /corpus/documents/... -> <repo>/src/corpus/documents/...
        /corpus/courses/... -> <repo>/src/corpus/courses/...
        /data/...        -> <repo>/src/app/data/...
        anything else    -> <repo>/x
        """
        clean = path.split("?", 1)[0].split("#", 1)[0]

        # Site docs: /docs, /docs/, /docs.html -> src/app/docs.html.
        if clean in ("/docs", "/docs/", "/docs.html"):
            return super().translate_path("src/app/docs.html")

        # The two content views live in src/app/.
        if clean in ("/explorer.html", "/explorer", "/notes.html"):
            return super().translate_path("src/app/explorer.html")
        if clean == "/note.html":
            return super().translate_path("src/app/view.html")
        if clean == "/view.html":
            return super().translate_path("src/app/view.html")
        if clean in ("/tree.html", "/tree"):
            return super().translate_path("src/app/tree.html")
        if clean == "/corpus.css":
            return super().translate_path("src/app/corpus.css")
        if clean.startswith("/vendor/"):
            return super().translate_path("src/app" + clean)

        # The corpus tree is content only.
        if clean.startswith(CORPUS_PREFIX + "/"):
            rest = clean[len(CORPUS_PREFIX):]
            for folder in ("/notes", "/documents", "/courses"):
                if rest == folder or rest.startswith(folder + "/"):
                    return super().translate_path(CORPUS_DATA + rest)
            # Everything else under /corpus/ is a legacy app path; the
            # redirect handler in do_GET/_do_HEAD sends it to /explorer.html.
            return super().translate_path("src/app/explorer.html")

        # Hub-owned data (the universal search snapshot + corpus indexes):
        # /data/... -> <repo>/src/app/data/...
        if clean == "/data" or clean == "/data/":
            return super().translate_path("src/app/data/")
        if clean.startswith("/data/"):
            return super().translate_path("src/app" + clean)

        # Hub-owned assets (corpus images shared across surfaces):
        # /assets/... -> <repo>/src/app/assets/...
        if clean == "/assets" or clean == "/assets/":
            return super().translate_path("src/app/assets/")
        if clean.startswith("/assets/"):
            return super().translate_path("src/app" + clean)

        rel = None
        for prefix, mount in (
            (SHARED_PREFIX, SHARED_MOUNT),
            (GLOSSARIUM_PREFIX, GLOSSARIUM_MOUNT),
            (QA_PREFIX, QA_MOUNT),
        ):
            if clean == prefix or clean == prefix + "/":
                rel = mount + "/"
                break
            if clean.startswith(prefix + "/"):
                rel = mount + clean[len(prefix):]
                break

        if rel is None:
            rel = "src/app/index.html" if clean == "/" else clean

        return super().translate_path(rel)

    # ------------------------------------------------------------------
    # CORS (pages are same-origin; headers kept for external embeds)
    # ------------------------------------------------------------------

    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header(
            "Access-Control-Allow-Methods",
            "GET, POST, OPTIONS",
        )
        self.send_header(
            "Access-Control-Allow-Headers",
            "Content-Type",
        )
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(204)
        self.end_headers()

    # ------------------------------------------------------------------
    # GET
    # ------------------------------------------------------------------

    def do_GET(self):
        path = self.path.split("?", 1)[0].split("#", 1)[0]

        if path == HUB_HEALTH_ENDPOINT:
            self._handle_hub_health()
            return

        if path == INDEX_STATUS_ENDPOINT:
            self._handle_index_status()
            return

        if self._redirect_legacy_note(path):
            return

        for prefix in LEGACY_REDIRECT_PREFIXES:
            if path == prefix or path.startswith(prefix + "/"):
                self._redirect(LEGACY_REDIRECT_TARGET)
                return

        if path == FAVICON_ENDPOINT:
            self._redirect(FAVICON_TARGET)
            return

        if self._redirect_legacy_corpus(path):
            return

        super().do_GET()

    def do_HEAD(self):
        path = self.path.split("?", 1)[0].split("#", 1)[0]

        if self._redirect_legacy_note(path):
            return

        for prefix in LEGACY_REDIRECT_PREFIXES:
            if path == prefix or path.startswith(prefix + "/"):
                self._redirect(LEGACY_REDIRECT_TARGET)
                return

        if path == FAVICON_ENDPOINT:
            self._redirect(FAVICON_TARGET)
            return

        if self._redirect_legacy_corpus(path):
            return

        super().do_HEAD()

    # ------------------------------------------------------------------
    # POST
    # ------------------------------------------------------------------

    def do_POST(self):
        path = self.path.split("?", 1)[0].split("#", 1)[0]

        if path == INDEX_BUILD_ENDPOINT:
            self._handle_index_build()
            return

        self.send_error(404, "Not Found")

    # ------------------------------------------------------------------
    # Handlers
    # ------------------------------------------------------------------

    def _redirect_legacy_note(self, path):
        query = self.path.split("?", 1)[1] if "?" in self.path else ""
        params = parse_qs(query)
        suffix = ("?" + query) if query else ""

        target = LEGACY_NOTE_REDIRECTS.get(path)
        if target is not None:
            self._redirect(target + suffix)
            return True

        # Old per-corpus viewers -> the one global viewer.
        if path in ("/note/note.html", "/notes/note.html"):
            n = params.get("n", [""])[0]
            if n:
                if n == "epistemica/rees.md":
                    n = "epistemica/ees.md"
                self._redirect("/view.html?" + urlencode({"p": "notes/" + n}))
                return True

        if path in ("/document/document.html", "/documents/document.html"):
            d = params.get("d", [""])[0]
            if d:
                self._redirect("/view.html?" + urlencode({"p": "documents/" + d}))
                return True

        if path in ("/course/course.html", "/courses/course.html"):
            c = params.get("c", [""])[0]
            if c:
                self._redirect("/view.html?" + urlencode({"p": "courses/" + c + "/readme.md"}))
                return True

        if path in ("/course/lecture.html", "/courses/lecture.html"):
            l = params.get("l", [""])[0]
            if l:
                self._redirect("/view.html?" + urlencode({"p": "courses/" + l}))
                return True

        # The old corpus app URLs all point at the directory explorer.
        if path in ("/library", "/library/", "/library.html",
                    "/corpus", "/corpus/", "/corpus/index.html",
                    "/corpus/tree", "/corpus/tree/", "/corpus/tree.html"):
            self._redirect("/explorer.html" + suffix)
            return True
        if path in ("/corpus/note.html", "/corpus/view.html"):
            self._redirect("/view.html" + suffix)
            return True
        if path.startswith("/corpus/data/"):
            self._redirect("/data/" + path[len("/corpus/data/"):] + suffix)
            return True

        # Bare content-tree roots open the explorer at that subtree.
        for sub in ("notes", "documents", "courses"):
            if path == "/corpus/" + sub:
                self._redirect("/explorer.html?view=browse&dir=" + sub)
                return True

        # Old corpus roots -> the directory explorer at that subtree.
        for old, sub in (
            ("/note", "notes"), ("/notes", "notes"),
            ("/document", "documents"), ("/documents", "documents"),
            ("/course", "courses"), ("/courses", "courses"),
        ):
            if path == old or path == old + "/":
                self._redirect("/explorer.html?view=browse&dir=" + sub)
                return True

        # Old raw data paths -> the new content tree.
        for old, new in (
            ("/notes/data/", "/corpus/notes/"),
            ("/documents/documents/", "/corpus/documents/"),
            ("/courses/courses/", "/corpus/courses/"),
        ):
            if path.startswith(old):
                self._redirect(new + path[len(old):] + suffix)
                return True

        return False

    def _redirect_legacy_corpus(self, path):
        """Redirect the old public/polity paths after the koinomia move.

        The source readme stubs are served, not redirected, so the old shelf
        pages keep a landing page for their directory links.
        """
        if path in KOINOMIA_STUBS:
            return False

        if path == KOINOMIA_POLITY_MD_OLD:
            self._redirect(KOINOMIA_POLITY_MD_NEW)
            return True

        if path in (KOINOMIA_WORLD_MD_OLD, KOINOMIA_WORLD_MD_PREV,
                    KOINOMIA_WORLD_MD_CURRENT):
            self._redirect(KOINOMIA_WORLD_MD_NEW)
            return True

        if path in (KOINOMIA_REGION_MD_OLD, KOINOMIA_REGION_MD_META,
                    KOINOMIA_REGION_MD_CURRENT):
            self._redirect(KOINOMIA_REGION_MD_NEW)
            return True

        if path in (INVESTMENT_MD_PREV, INVESTMENT_MD_ALLOC,
                    INVESTMENT_MD_ALLOC_FLAT):
            self._redirect(INVESTMENT_MD_NEW)
            return True

        if path.startswith(URBANISM_SOCIAL):
            rest = path[len(URBANISM_SOCIAL):]
            if rest in URBANISM_MOVED:
                self._redirect(URBANISM_TECH + rest)
                return True

        if path == BEHAVIOR_MODEL_DIR + "conceptual-model-behavioral.csv":
            self._redirect(BEHAVIOR_SOCIAL + "conceptual-model-behavioral.csv")
            return True

        if path.startswith(BEHAVIOR_MODEL_OLD + "/"):
            rest = path[len(BEHAVIOR_MODEL_OLD) + 1:]
            self._redirect(BEHAVIOR_SOCIAL + rest)
            return True

        if path == HUMAN_LANGUAGE_MD:
            self._redirect(HUMAN_LANGUAGE_DIR + "language.md")
            return True

        if path == GROUP_MD_OLD:
            self._redirect(GROUP_MD_NEW)
            return True

        target = GOVERNANCE_MOVED.get(path)
        if target is not None:
            self._redirect(target)
            return True

        if path == PUBLIC_ACTOR_OLD:
            self._redirect(PUBLIC_ACTOR_NEW)
            return True

        if path == PUBLIC_EMPLOYEE_OLD:
            self._redirect(PUBLIC_EMPLOYEE_NEW)
            return True

        if path == LEGISLATURE_REPR_OLD:
            self._redirect(LEGISLATURE_REPR_NEW)
            return True

        if path.startswith(ATLAS_PO_OLD):
            self._redirect(REPRESENTATION_DIR + path[len(ATLAS_PO_OLD):])
            return True

        if path.startswith(REPRESENTATION_OLD):
            self._redirect(REPRESENTATION_NEW + path[len(REPRESENTATION_OLD):])
            return True

        if path == PRIVATE_ACTOR_OLD:
            self._redirect(PRIVATE_ACTOR_NEW)
            return True

        if path == PUBLIC_AGENCY_OLD:
            self._redirect(PUBLIC_AGENCY_NEW)
            return True

        if path == HUMAN_BEHAVIORAL_OLD:
            self._redirect(HUMAN_BEHAVIORAL_NEW)
            return True

        if path.startswith(ATLAS_GOV_SHELF_OLD):
            self._redirect(REPRESENTATION_DIR + path[len(ATLAS_GOV_SHELF_OLD):])
            return True

        if path == ATLAS_ACTION_OLD + "index.html":
            self._redirect(REPRESENTATION_DIR + "collective-action-atlas.html")
            return True

        if path == ATLAS_ACTION_OLD + "atlas.json":
            self._redirect(REPRESENTATION_DIR + "collective-action-atlas.json")
            return True

        if path == LEGISLATURE_COMMITTEE_OLD:
            self._redirect(LEGISLATURE_COMMITTEE_NEW)
            return True

        if path.startswith(PUBLIC_TYPE_OLD):
            rest = path[len(PUBLIC_TYPE_OLD):]
            if "/" not in rest and rest in PUBLIC_TYPE_MOVED:
                self._redirect(PUBLIC_TYPE_NEW + rest)
                return True

        if path == HRU_OLD:
            self._redirect(HRU_NEW)
            return True

        if path == SUZHOU_OLD:
            self._redirect(SUZHOU_NEW)
            return True

        if path.startswith(COLLECTIVE_OLD):
            rest = path[len(COLLECTIVE_OLD):]
            self._redirect(COLLECTIVE_NEW + rest)
            return True

        if path.startswith(INTL_POLITY_OLD):
            name = path.split("/")[-1]
            if name in INTL_MOVED:
                self._redirect(INTL_ACTOR_NEW + name)
                return True
            if name == "international.md":
                self._redirect(POLITY_MD)
                return True

        if path.startswith(POLITY_DIR_OLD):
            rest = path[len(POLITY_DIR_OLD):]
            self._redirect(POLITY_DIR_NEW + rest)
            return True

        if path == ATLAS_GOV_OLD + ".html" or path == ATLAS_GOV_OLD + ".json":
            self._redirect(ATLAS_GOV_NEW + path[len(ATLAS_GOV_OLD):])
            return True


        if path == TRADING_HOUSE_OLD:
            self._redirect(TRADING_HOUSE_NEW)
            return True

        if path == GUIDANCE_OLD + "policy.md":
            self._redirect(POLICY_NEW)
            return True

        if path == GUIDANCE_OLD + "commodity-trading-system.md":
            self._redirect(COMMODITY_NEW)
            return True

        if path == GUIDANCE_OLD + "talent-attraction.md":
            self._redirect(TALENT_RESEARCH)
            return True

        if path == MSTP_OLD:
            self._redirect(MSTP_NEW)
            return True

        if path.startswith(ACTION_INSTANCE_OLD):
            self._redirect(ACTION_CASE_NEW + path[len(ACTION_INSTANCE_OLD):])
            return True

        if path in (ACTION_PROBLEM_OLD[:-1], ACTION_PROBLEM_OLD):
            self._redirect(ACTION_PROBLEM_MD)
            return True
        if path in (ACTION_INSTRUMENT_OLD[:-1], ACTION_INSTRUMENT_OLD):
            self._redirect(ACTION_INSTRUMENT_MD)
            return True
        if path.startswith(ACTION_PROBLEM_OLD):
            rest = path[len(ACTION_PROBLEM_OLD):]
            self._redirect(ACTION_PROBLEM_MD if rest in ("", "readme.md") else governance_dest(rest))
            return True
        if path.startswith(ACTION_INSTRUMENT_OLD):
            rest = path[len(ACTION_INSTRUMENT_OLD):]
            self._redirect(ACTION_INSTRUMENT_MD if rest in ("", "readme.md") else governance_dest(rest))
            return True

        if path == ACTION_README_OLD:
            self._redirect(ACTION_README_NEW)
            return True
        if path == GOVERNANCE_MD_OLD:
            self._redirect(GOVERNANCE_MD_NEW)
            return True
        for domain in GOVERNANCE_DOMAINS:
            old = "/corpus/notes/social/collective/governance/" + domain + "/"
            if path == old[:-1]:
                self._redirect(GOVERNANCE_DOMAIN_ROOT + domain)
                return True
            if path.startswith(old):
                self._redirect(GOVERNANCE_DOMAIN_ROOT + domain + "/" + path[len(old):])
                return True
        if path in (INSTITUTIONAL_PREV[:-1], INSTITUTIONAL_PREV):
            self._redirect(ACTION_ROOT + "instrument.md")
            return True
        if path.startswith(INSTITUTIONAL_PREV):
            rest = path[len(INSTITUTIONAL_PREV):]
            self._redirect(ACTION_ROOT + INSTITUTIONAL_MOVED.get(rest, "instrument.md"))
            return True
        if path in (INSTITUTIONAL_OLD[:-1], INSTITUTIONAL_OLD):
            self._redirect(ACTION_ROOT + "instrument.md")
            return True
        if path.startswith(INSTITUTIONAL_OLD):
            rest = path[len(INSTITUTIONAL_OLD):]
            self._redirect(ACTION_ROOT + INSTITUTIONAL_MOVED.get(rest, "instrument.md"))
            return True
        if path in RESEARCH_SYSTEMS_MOVED:
            self._redirect(RESEARCH_SYSTEMS_MOVED[path])
            return True
        if path in (GOVERNANCE_GENERAL_OLD[:-1], GOVERNANCE_GENERAL_OLD):
            self._redirect("/corpus/notes/social/collective/governance/bureaucracy/")
            return True
        for old, new in GOVERNANCE_GENERAL_MOVED.items():
            if path == "/corpus/notes/social/collective/governance/" + old:
                self._redirect("/corpus/notes/social/collective/governance/" + new)
                return True
        if path in GOVERNANCE_RECLASSIFIED:
            self._redirect("/corpus/notes/social/collective/governance/" + GOVERNANCE_RECLASSIFIED[path])
            return True
        for old, new in GOVERNANCE_RECLASSIFIED_DIRS.items():
            if path.startswith(old):
                self._redirect("/corpus/notes/social/collective/governance/" + new + path[len(old):])
                return True
        if path == REPRESENTATION_OLD:
            self._redirect(REPRESENTATION_NEW)
            return True
        if path == REPRESENTATION_SYSTEM_OLD:
            self._redirect(REPRESENTATION_SYSTEM_NEW)
            return True
        if path == EXECUTION_ADMIN_OLD:
            self._redirect(EXECUTION_ADMIN_NEW)
            return True
        if path == EXECUTION_GOVWIDE_OLD:
            self._redirect(EXECUTION_GOVWIDE_NEW)
            return True
        if path.startswith(BUREAUCRACY_OLD_DIR):
            rest = path[len(BUREAUCRACY_OLD_DIR):]
            self._redirect(BUREAUCRACY_NEW_DIR + rest)
            return True
        if path in BUREAUCRACY_MOVED:
            self._redirect(BUREAUCRACY_ROOT_NEW + BUREAUCRACY_MOVED[path])
            return True
        if path.startswith(STATE_DOMAIN_OLD):
            rest = path[len(STATE_DOMAIN_OLD):]
            if rest.startswith("finance/"):
                self._redirect(STATE_FINANCE_NEW + rest[len("finance/"):])
                return True
            self._redirect(STATE_ROOT_NEW + STATE_REST.get(rest, rest))
            return True
        if path in (ACTION_OLD_PREFIX[:-1], ACTION_OLD_PREFIX):
            self._redirect(ACTION_ROOT)
            return True
        if path.startswith(ACTION_OLD_PREFIX):
            rest = path[len(ACTION_OLD_PREFIX):]
            self._redirect(governance_dest(rest))
            return True

        if path.startswith(INSTANCE_FROM):
            rest = path[len(INSTANCE_FROM):]
            name = rest.split("/")[-1]
            if name in INSTANCE_MOVED:
                self._redirect(INSTANCE_TO + name)
                return True

        if path in (ECONOMIC_STATECRAFT_OLD, ECONOMIC_STATECRAFT_LEGACY):
            self._redirect(ECONOMIC_STATECRAFT_NEW)
            return True

        if path == INFORME_FLAT + "policy/case-study.md":
            self._redirect(INFORME_FLAT + "case-study.md")
            return True

        if path.startswith(INFORME_FLAT + "framework/"):
            name = path.split("/")[-1]
            if name in INFORME_FRAMEWORK:
                self._redirect(GUIDANCE_DIR + name)
                return True

        if path.startswith(COGNITIVE_MODEL_OLD):
            rest = path[len(COGNITIVE_MODEL_OLD):]
            if rest in HUMAN_LANGUAGE_MOVED:
                self._redirect(HUMAN_LANGUAGE_DIR + rest)
                return True
            self._redirect(COGNITIVE_DIR + rest)
            return True

        for prefix in (KOINOMIA_DOMAIN_OLD, KOINOMIA_DOMAIN_PREV):
            if path == prefix or path.startswith(prefix + "/"):
                rest = path[len(prefix):]
                self._redirect(KOINOMIA_DOMAIN_NEW + rest)
                return True

        if path == KOINOMIA_POLITY_OLD or path.startswith(KOINOMIA_POLITY_OLD + "/"):
            rest = path[len(KOINOMIA_POLITY_OLD):].lstrip("/")
            if not rest:
                self._redirect(KOINOMIA_POLITY_NEW + "/")
                return True
            first = rest.split("/", 1)[0]
            if first in KOINOMIA_POLITY_ROOT_FILES:
                target = KOINOMIA_POLITY_NEW + "/" + rest
            else:
                target = KOINOMIA_POLITY_NEW + "/instance/" + rest
            self._redirect(target)
            return True

        if path == KOINOMIA_ACTOR_OLD.rstrip("/") or path.startswith(KOINOMIA_ACTOR_OLD):
            rest = path[len(KOINOMIA_ACTOR_OLD):]
            self._redirect(KOINOMIA_ACTOR_NEW + rest)
            return True

        if path == KOINOMIA_ACTION_OLD.rstrip("/") or path.startswith(KOINOMIA_ACTION_OLD):
            rest = path[len(KOINOMIA_ACTION_OLD):]
            self._redirect(KOINOMIA_ACTION_NEW + rest)
            return True

        # The koinomia shelf was renamed to collective; the old branch level
        # collapses, so collective/ paths lose that segment.
        if path == "/corpus/notes/social/koinomia":
            self._redirect("/corpus/notes/social/collective/")
            return True

        if path == "/corpus/notes/social/koinomia/readme.md":
            self._redirect("/corpus/notes/social/collective/koinomia.md")
            return True

        if path.startswith("/corpus/notes/social/koinomia/collective/"):
            rest = path[len("/corpus/notes/social/koinomia/collective/"):]
            self._redirect("/corpus/notes/social/collective/" + rest)
            return True

        if path.startswith("/corpus/notes/social/koinomia/"):
            rest = path[len("/corpus/notes/social/koinomia/"):]
            self._redirect("/corpus/notes/social/collective/" + rest)
            return True

        # The public actors and public action moved inside the governance shelf.
        if path == "/corpus/notes/social/collective/actor":
            self._redirect("/corpus/notes/social/collective/governance/actor/")
            return True

        if path == "/corpus/notes/social/collective/action":
            self._redirect("/corpus/notes/social/collective/governance/")
            return True

        if path.startswith("/corpus/notes/social/collective/actor/"):
            rest = path[len("/corpus/notes/social/collective/actor/"):]
            self._redirect("/corpus/notes/social/collective/governance/actor/" + rest)
            return True

        if path.startswith("/corpus/notes/social/collective/action/"):
            rest = path[len("/corpus/notes/social/collective/action/"):]
            self._redirect("/corpus/notes/social/collective/governance/" + rest)
            return True

        # The state-action atlas became the collective-action atlas.
        if path == "/corpus/notes/social/representation/action-atlas.html":
            self._redirect("/corpus/notes/social/representation/collective-action-atlas.html")
            return True

        if path == "/corpus/notes/social/representation/action-atlas.json":
            self._redirect("/corpus/notes/social/representation/collective-action-atlas.json")
            return True

        # Representation data files are named after the view that owns them.
        if path == "/corpus/notes/social/representation/gov-wide-administration.json":
            self._redirect("/corpus/notes/social/representation/gov-wide-administration-comparative-system-representation.json")
            return True

        if path == "/corpus/notes/social/representation/public-organization.json":
            self._redirect("/corpus/notes/social/representation/public-organization-characterization-systems.json")
            return True

        if path == "/corpus/notes/social/representation/public-organization-profiles.json":
            self._redirect("/corpus/notes/social/representation/public-organization-representation.json")
            return True

        if path == "/corpus/notes/social/representation/schema.json" or path == "/corpus/notes/social/representation/representation-systems.schema.json":
            self._redirect("/corpus/notes/social/representation/gov-wide-administration-comparative-system-representation.schema.json")
            return True

        return False

    def _redirect(self, location):
        self.send_response(302)
        self.send_header("Location", location)
        self.end_headers()

    def _handle_hub_health(self):
        self._send_json({"status": "ok", "service": "epistecnica"})

    # -- index build API -------------------------------------------------

    def _index_api_enabled(self):
        return os.environ.get(INDEX_API_ENV) == "1"

    def _handle_index_status(self):
        import index_jobs
        from indexlib import read_status

        state = read_status()
        self._send_json({
            "enabled": True,
            "build_enabled": self._index_api_enabled(),
            "busy": index_jobs.busy(),
            "pid": index_jobs.running_pid(),
            "job": state.get("job") or {"state": "idle"},
            "builders": state.get("builders") or {},
            "updated": state.get("updated"),
            "available": index_jobs.available(),
        })

    def _handle_index_build(self):
        if not self._index_api_enabled():
            self.send_error(404, "Not Found")
            return

        import index_jobs

        length = int(self.headers.get("Content-Length") or 0)
        raw = self.rfile.read(length) if length else b""
        wanted = None
        if raw:
            try:
                payload = json.loads(raw.decode("utf-8"))
            except (ValueError, UnicodeDecodeError):
                self._send_json({"error": "invalid JSON body"}, code=400)
                return
            if isinstance(payload, dict) and payload.get("builders"):
                wanted = payload["builders"]
                if not isinstance(wanted, list) or not all(isinstance(n, str) for n in wanted):
                    self._send_json({"error": "builders must be a list of names"}, code=400)
                    return

        have = index_jobs.available()
        unknown = [n for n in (wanted or []) if n not in have]
        if unknown:
            self._send_json({"error": "unknown builder(s): " + ", ".join(unknown),
                             "available": have}, code=400)
            return

        queued = index_jobs.expand(wanted or have)
        if not index_jobs.run(wanted):
            current = (self._last_status() or {}).get("job") or {}
            self._send_json({"status": "busy", "running": current.get("builders", [])},
                            code=409)
            return

        self._send_json({"status": "started", "builders": queued,
                         "status_url": INDEX_STATUS_ENDPOINT}, code=202)

    @staticmethod
    def _last_status():
        from indexlib import read_status
        return read_status()

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    def _send_json(self, obj, code=200, extra_headers=None):
        body = json.dumps(obj).encode("utf-8")

        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        for key, value in (extra_headers or {}).items():
            self.send_header(key, value)
        self.end_headers()

        self.wfile.write(body)

    def log_message(self, fmt, *args):
        sys.stderr.write(
            "[serve] %s - %s\n" % (self.address_string(), fmt % args)
        )


def main():
    parser = argparse.ArgumentParser(
        prog="serve.py",
        description="Epistecnica combined server (hub + notes/courses/documents).",
    )

    parser.add_argument(
        "-p",
        "--port",
        type=int,
        default=8000,
        help="Port to listen on (default: 8000).",
    )

    parser.add_argument(
        "--host",
        default="0.0.0.0",
        help="Host/interface to bind (default: 0.0.0.0).",
    )

    parser.add_argument(
        "--index-on-start",
        action="store_true",
        default=True,
        help="After binding, spawn bin/index_jobs.py as a detached process "
             "when the indexes have not been built yet (default).",
    )
    parser.add_argument(
        "--no-index-on-start",
        dest="index_on_start",
        action="store_false",
        help="Do not spawn the index build at startup.",
    )

    args = parser.parse_args()

    app_dir = REPO / "src" / "app"
    if not app_dir.is_dir():
        print("ERROR: app dir not found: %s" % app_dir, file=sys.stderr)
        return 1
    corpus_data = REPO / CORPUS_DATA
    if not corpus_data.is_dir():
        print("ERROR: corpus data dir not found: %s" % corpus_data, file=sys.stderr)
        return 1
    for prefix, mount in (
        ("shared", SHARED_MOUNT),
        ("glossarium", GLOSSARIUM_MOUNT),
        ("qa", QA_MOUNT),
    ):
        app_dir = REPO / mount
        if not app_dir.is_dir():
            print("ERROR: %s static dir not found: %s" % (prefix, app_dir), file=sys.stderr)
            return 1
    hub_page = REPO / "src" / "app" / "index.html"
    if not hub_page.exists():
        print("ERROR: hub page not found: %s" % (hub_page,), file=sys.stderr)
        return 1

    handler = HubHandler

    server = HTTPServer((args.host, args.port), handler)

    display_host = "localhost" if args.host in ("0.0.0.0", "::") else args.host

    print("══════════════════════════════════════════════")
    print("  Epistecnica Server")
    print("──────────────────────────────────────────────")
    print("  Hub:     http://%s:%d/" % (display_host, args.port))
    print("  Glossary:http://%s:%d%s/" % (display_host, args.port, GLOSSARIUM_PREFIX))
    print("  Q/A:     http://%s:%d%s/" % (display_host, args.port, QA_PREFIX))
    print("  Health:  http://%s:%d%s" % (display_host, args.port, HUB_HEALTH_ENDPOINT))
    print("  Corpus:  http://%s:%d/explorer.html" % (display_host, args.port))
    print("  Docs:    http://%s:%d/docs" % (display_host, args.port))
    print("══════════════════════════════════════════════")
    print()

    if args.index_on_start:
        import index_jobs
        from indexlib import read_status

        outputs = [
            REPO / "src" / "app" / "data" / "notes-index.json",
            REPO / "src" / "app" / "data" / "courses-index.json",
            REPO / "src" / "app" / "data" / "documents-index.json",
            REPO / "src" / "app" / "data" / "library-index.json",
            REPO / "src" / "app" / "data" / "tree-index.json",
            REPO / "src" / "glossarium" / "app" / "data" / "index.json",
            REPO / "src" / "qa" / "app" / "data" / "qa-index.json",
            REPO / "src" / "corpus" / "notes" / "technica" / "atlas.json",
            REPO / "src" / "app" / "data" / "search-index.json",
        ]
        job = (read_status().get("job") or {})
        ready = job.get("state") == "done" and all(p.exists() for p in outputs)
        if ready and not index_jobs.busy():
            print("[serve] indexes already built — skipping startup build")
        elif index_jobs.start_background():
            print("[serve] spawned index build process — monitor at %s"
                  % INDEX_STATUS_ENDPOINT)
        else:
            print("[serve] index build already running — monitor at %s"
                  % INDEX_STATUS_ENDPOINT)

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down...")
        server.shutdown()


if __name__ == "__main__":
    raise SystemExit(main())
