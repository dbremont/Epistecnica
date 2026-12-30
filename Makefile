# Epistecnica — project operations.
#
#   make deploy-epistecnica  build the local image and run the container (dev/testing)
#   make deploy-server       pull the GHCR image CI publishes and run it (production)
#
# Deploys require Docker.

CONTAINER   := epistecnica
LOCAL_IMAGE := epistecnica:local
GHCR_IMAGE  := ghcr.io/dbremont/epistecnica:latest

# Port for the dev server (`make run`) — kept distinct from the deployed
# container's port so it never collides with it.
DEV_PORT ?= 8010

# Deploy port. Repo-local defaults (.env is git-ignored); loaded at parse
# time, so an EPISTECNICA_PORT=... line in .env applies. Explicit
# `make EPISTECNICA_PORT=...` overrides still win.
EPISTECNICA_PORT ?= 8000

-include .env
export

ifneq (,$(wildcard .env))
ENV_MOUNT := -v $(CURDIR)/.env:/srv/.env:ro
endif

.PHONY: help run check approximation-check antipattern-check index-status index-list index-background glossarium-index qa-index notes-index course-index document-index ees-check rees-check atlas-index atlas-check benchmarks-check terminology-check symbols-check pvalue-check gof-check math-atlas-check shape-atlas-index shape-atlas-check social-atlas-check object-taxonomy-check safety-check representation-check temporal-representation-check search-index index changelog-link build deploy-epistecnica deploy-local deploy-server logs stop

help: ## list targets
	@grep -E '^[a-zA-Z_-]+:.*## ' Makefile | awk 'BEGIN {FS = ":.*## "}; {printf "  %-15s %s\n", $$1, $$2}'

run: ## local dev server, no docker (port DEV_PORT, default 8010; index API on)
	EPISTECNICA_ALLOW_INDEX_API=1 python3 bin/serve.py --port $(DEV_PORT)

check: ## py_compile all servers + index builders + validate the EES tree + technica atlas + benchmark catalog + terminology crimes + symbol atlas + p-value atlas + goodness-of-fit atlas + mathematical area atlas + geometric shape atlas + technical-object taxonomy + product-safety store + representation stores + temporal representations + catalog literals + corpus tags
	python3 -m py_compile bin/*.py
	python3 bin/check_catalog_literals.py
	python3 bin/check_corpus_tags.py
	python3 bin/check_references.py
	python3 bin/ees_check.py
	python3 bin/atlas_check.py
	python3 bin/benchmarks_check.py
	python3 bin/terminology_check.py
	python3 bin/symbols_check.py
	python3 bin/pvalue_check.py
	python3 bin/gof_check.py
	python3 bin/math_atlas_check.py
	python3 bin/shape_atlas_check.py
	python3 bin/social_atlas_check.py
	python3 bin/object_taxonomy_check.py
	python3 bin/approximation_check.py
	python3 bin/safety_check.py
	python3 bin/organon_check.py
	python3 bin/representation_check.py
	python3 bin/temporal_representation_check.py
	python3 bin/failure_check.py
	python3 bin/antipattern_check.py
	python3 bin/incentive_atlas_check.py
	python3 bin/mechanism_playground_check.py

notes-index: ## rebuild the notes search index (after any corpus change)
	python3 bin/notes_index.py

course-index: ## rebuild the courses search index (after any corpus change)
	python3 bin/course_index.py

document-index: ## rebuild the documents search index (after any corpus change)
	python3 bin/document_index.py

library-index: ## rebuild the unified library index (notes + documents + courses)
	python3 bin/build_library_index.py

tree-index: ## rebuild the corpus tree index (trie of path segments)
	python3 bin/build_tree_index.py

ees-check: ## validate the EES tree store (src/corpus/corpus/?dir=notesepistemica/ees.json)
	python3 bin/ees_check.py

rees-check: ees-check

glossarium-index: ## rebuild the lexical corpus index (after any terms/*.md change)
	python3 bin/build_glossarium_index.py

qa-index: ## rebuild the Q/A log index (after any qa.json change)
	python3 bin/build_qa_index.py

atlas-index: ## rebuild the technica atlas store (after any technica corpus change)
	python3 bin/build_technica_atlas.py

atlas-check: ## validate the technica atlas store (src/corpus/notes/technica/atlas.json)
	python3 bin/atlas_check.py

representation-schema: ## regenerate the social representation data schemas (after any systems-catalogue edit)
	python3 bin/build_representation_schema.py

representation-check: ## validate the social representation stores against their systems catalogues
	python3 bin/representation_check.py

temporal-representation-check: ## validate the technical/scientific temporal representations
	python3 bin/temporal_representation_check.py

failure-check: ## validate the Atlas of Failure Action store
	python3 bin/failure_check.py

antipattern-check: ## validate the Atlas of Collective Action Pathology and Antipattern store
	python3 bin/antipattern_check.py

incentive-atlas-check: ## validate the incentive-structure layer of the collective-action atlas
	python3 bin/incentive_atlas_check.py

mechanism-playground-check: ## validate the Mechanism Design playground data
	python3 bin/mechanism_playground_check.py

benchmarks-check: ## validate the benchmark catalogue store (src/corpus/notes/technica/cybernetic/evaluation/benchmarks.json)
	python3 bin/benchmarks_check.py

terminology-check: ## validate the terminology-crimes store (src/corpus/notes/epistemica/meta/horror/terminology.json)
	python3 bin/terminology_check.py

symbols-check: ## validate the symbol-atlas store (src/corpus/corpus/?dir=notesepistemica/symbols.json)
	python3 bin/symbols_check.py

pvalue-check: ## validate the p-value atlas store (src/corpus/corpus/?dir=notesepistemica/validation/atlas/pvalue.json)
	python3 bin/pvalue_check.py

gof-check: ## validate the goodness-of-fit atlas store (src/corpus/corpus/?dir=notesepistemica/validation/atlas/gof.json)
	python3 bin/gof_check.py

math-atlas-check: ## validate the mathematical area atlas store (src/corpus/notes/epistemica/mathematical/atlas.json)
	python3 bin/math_atlas_check.py

shape-atlas-index: ## rebuild the geometric shape atlas store (after any geometric-shape table edit)
	python3 bin/build_shape_atlas.py

shape-atlas-check: ## validate the geometric shape atlas store (src/corpus/notes/epistemica/mathematical/geometry/atlas.json)
	python3 bin/shape_atlas_check.py

social-atlas-check: ## validate the social-reality atlas store (src/corpus/notes/social/representation/atlas.json)
	python3 bin/social_atlas_check.py

object-taxonomy-check: ## validate the technical-object taxonomy section of the atlas store (atlas.json → taxonomy)
	python3 bin/object_taxonomy_check.py

approximation-check: ## validate the approximation playground problem bank (approximation-problems.json)
	python3 bin/approximation_check.py

organon-check: ## validate the Observation Domain Map catalogue (organon.json)
	python3 bin/organon_check.py

safety-check: ## validate the product-safety hazard store (src/corpus/notes/social/good/safety.json)
	python3 bin/safety_check.py

search-index: ## build the universal search snapshot (before build/deploy)
	python3 bin/build_search_index.py

index-status: ## print the last known index-build progress (no build)
	python3 bin/index_jobs.py --status

index-list: ## list the registered index builders and their dependencies
	python3 bin/index_jobs.py --list

index-background: ## queue every index build in the background and return at once
	python3 bin/index_jobs.py --background

index: ## rebuild every index (chunked, dependency order, progress reported)
	python3 bin/index_jobs.py

changelog-link: ## stamp commit links on corpus changelog logs introduced by HEAD
	python3 bin/link_changelog_commits.py

build: ## docker build the local image (epistecnica:local)
	docker build -t $(LOCAL_IMAGE) .

deploy-epistecnica: build ## build the local image and recreate container epistecnica (local)
	$(call run_container,$(LOCAL_IMAGE))

deploy-local: deploy-epistecnica ## alias for deploy-epistecnica

deploy-server: ## pull the GHCR image and recreate container epistecnica
	docker pull $(GHCR_IMAGE)
	$(call run_container,$(GHCR_IMAGE))

logs: ## follow container epistecnica logs
	docker logs -f $(CONTAINER)

stop: ## stop and remove container epistecnica
	docker rm -f $(CONTAINER) 2>/dev/null || true

# Shared by both deploy targets: same semantics as the old deploy-*.sh — host
# network, restart policy, .env mounted read-only at /srv/.env, and the port
# passed explicitly to bin/serve.py.
define run_container
	docker rm -f $(CONTAINER) 2>/dev/null || true
	docker run -d --name $(CONTAINER) --restart unless-stopped \
		--network host \
		$(ENV_MOUNT) \
		$(1) \
		python bin/serve.py --port "$(EPISTECNICA_PORT)"
endef
