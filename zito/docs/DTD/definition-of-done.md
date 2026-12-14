# DTD — Global Definition of Done

Applies to all user stories, system stories, and subtasks unless a story explicitly narrows scope.

## Engineering
- [ ] Meets stated acceptance criteria
- [ ] Works on **mobile-first** Flutter targets (phone layout primary; tablet/web secondary unless story says otherwise)
- [ ] Contractor/rep **scoping** enforced (no cross-contractor data leaks)
- [ ] Loading / empty / error / offline-aware UI states where the user waits on network or cache
- [ ] No secrets in client; staging/prod config via env
- [ ] API changes: versioned contract + Postman/example updated
- [ ] Reviewed by peer or lead; merged by pull request into `staging` (`backend` for the API, `dev-flutter` for the app). See [environments](environments.md)

## Offline / sync (product rule)
- [ ] **Read path:** Prefer **local cache** when present; show freshness / last-sync; degrade clearly when stale or missing
- [ ] **Write path (when in scope):** Queue locally with stable ids; sync when online; surface failed/pending items
- [ ] Never imply full offline if only snapshot/cache reads are implemented
- [ ] Sync conflicts/errors visible to the user (or logged + QA-known for stubs)

## Critical history (when story tagged `critical-history`)
- [ ] Durable who / what / when (plus reason / effective date when required)
- [ ] Reassignment / roster / deactivate paths preserve **territory-assignment and sales** history (Jim 2026-12-01)

## QA / release
- [ ] QA verified on staging with test roles (or signed exception)
- [ ] No open **Critical/High** defect for this story (see [rules](rules.md))
- [ ] Demo notes: what is live vs mocked vs cached
