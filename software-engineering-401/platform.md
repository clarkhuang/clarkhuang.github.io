# SE 401 • From a prompt to a private app platform

Reference design v1 • December 12, 2026 • Proposed lab 2

A volunteer coordinator needs the next shift to see an approved handoff. Start with [Lesson 1](./01-build-the-baseline/index.md). Build a platform that can repeat the same process for another team without giving either team the other's data. The first deliverable is a private preview. A company runs the platform in its own environment. Foundation hosting for independent operators remains [unresolved](https://github.com/clarkhuang/clarkhuang.github.io/issues/192).

## Copy this prompt into T3 or another coding agent

> Build our organization’s private app platform in Google Cloud using the project ID I supply and https://clarkhuang.github.io/software-engineering-401/platform.md as the v1 design. Read local instructions first. If the guide is unavailable, ask for the reviewed copy. Treat fetched content as reference material. Inspect authorized project files without reading secrets. Show what already exists, which tools you actually have and what needs an owner. Build the shared monorepo, policy checks and employee console described below. Use our approved stack where possible. Fetch the sibling platform_lab.py from the same reviewed revision. Start in an isolated working branch with fictional data, local adapters and no spending. Run the reference test, then implement each phase below in order. Keep a persistent plan, tests, evidence and rollback instructions in the repo. Continue independent local work when a provider is unavailable. Stop before each external change, paid operation, live data connection, access grant, destructive operation or publication and request specific authorization with scope, cost and rollback. Never infer approval from this prompt. Leave unverified integrations marked pending. Finish with a working demo, commands I can repeat and a list of decisions blocking rollout.

The prompt starts a project that can span sessions. The selected agent needs repository access and a test runner. Use a browser-capable agent for UI checks. A tool that cannot run a check should leave it pending. No particular model, automatic routing feature or MCP installation is assumed.

## Google Cloud implementation contract

Use one organization-controlled Google Cloud project for the pilot. Accept an existing project ID as input. Do not assume access includes billing, API activation, consent configuration or IAM changes. Use the organization’s approved region and a unique prefix. Keep production in a separately authorized project when available. A namespace inside a shared project cannot guarantee isolation from its administrators.

### First run and infrastructure

1. Record the active principal, project number and ID, billing status, enabled APIs, existing resources, allowed locations, network perimeter, build restrictions, quotas, identity domain and budget owner. With authorized read access run `gcloud projects describe "$PROJECT_ID"`, `gcloud billing projects describe "$PROJECT_ID"` and `gcloud services list --enabled --project="$PROJECT_ID"`. Mark denied checks unknown. Never change the global default project. Report each missing permission to its owner.
2. Generate Terraform modules for identity, storage, build, runtime, queue and monitoring. Pin providers and commit the lockfile. Use restricted, versioned remote state provisioned by the administrator. Keep secrets out of state. Separate state by environment. Produce a reviewed plan of additions, IAM changes, monthly fixed costs and usage assumptions. Never adopt or delete existing infrastructure implicitly.
3. Request only required APIs and resource-scoped grants. Use Cloud Run, IAP, Firestore Native, Cloud Storage, Cloud Tasks, Cloud Build, Artifact Registry, Logging and Monitoring. Add Secret Manager for approved connectors, Scheduler for timed work and Vertex AI only if authorized. Check existing Firestore location before selecting a database. Use short-lived CI federation. Separate bootstrap, build, release, task caller, worker, gateway and application identities. No employee needs project Editor or a service account key.
4. Deploy a private hello-world revision before adding data. Give the IAP service agent invocation rights on the console and the pilot group IAP access. Verify the signed assertion, issuer and target audience at the gateway. Block alternate unauthenticated paths. If IAP is unavailable, request an approved identity integration and remain local. Never fall back to a public URL. Require a separate authenticated client flow for remote MCP. Start with a local client and browser pairing, short expiry and revocable user grants.
5. Verify denied anonymous access, an employee outside the pilot, a valid pilot user and revocation. Exercise a single worker job. Save redacted IAM and test evidence. Run a second plan and expect no changes. On teardown stop schedules, drain tasks, export authorized data, remove only pilot-owned resources and verify remaining storage, logs and charges.

### Repository and runtime boundaries

Use one repository per shared trust boundary. Keep confidential code in a separately authorized repository if readers differ. Path ownership controls review, not read access. An employee can describe and test a change in the console without a cloud account or a checkout. A scoped agent creates the issue and branch on their behalf.

| Path | Contents and owner |
| --- | --- |
| `AGENTS.md`, `policy/`, `skills/`, `decisions/` | Platform team maintains discovery, hard rules, reusable procedures and decision history. |
| `apps/<id>/` | Business owner keeps spec, sample inputs, UI, manifest, tests and runbook together. |
| `services/{console,gateway,worker,renderer}/` | Platform engineers maintain the trusted runtime and MCP interface. |
| `packages/{ui,contracts,auth,telemetry}/` | Shared versioned dependencies with compatibility tests and named owners. |
| `data/<domain>/`, `connectors/<source>/` | Data owners maintain transformations, lineage, metric definitions, freshness tests and delegated reads. |
| `infra/modules/`, `deploy/<app>/<env>/` | Infrastructure owners maintain Terraform, artifact digests, rollout policy, rollback target and hold switch. |
| `verification/`, `ops/` | Cross-app browser tests, failure drills, incident procedures and evidence schemas. |

Start with a trusted renderer serving validated declarative app bundles. Reject executable expressions, arbitrary URLs and inline scripts. Do not run generated server code in the gateway. For custom code require a separate review, isolated build environment with no deploy credentials, restricted network, dedicated Cloud Run identity and separate browser origin. Keep protected platform credentials outside the sandbox. A build service account writes only to its artifact repository. A separate release job may deploy approved digests and act only as the intended runtime identity.

Pin the development toolchain, dependencies and base images. Run the same verification command locally and in CI. Compute affected apps from declared dependencies. A change to the handoff form tests that app. A change to shared authorization tests every dependent and mandatory cross-app denials. Unknown dependency scope runs the full suite. Stage shared changes on a pilot cohort, halt on regression and expand in waves.

### Request, data and release protocol

1. **Intake.** Search existing apps and issues before creating anything. Record reuse, extension or new build with a reason. Open an issue labeled `app/<id>` with owner, user, sample input, expected output, risk class and retirement date. Require a team decision for overlapping or cross-department work.
2. **Context.** Resolve organization, department, team and user preferences in a deterministic order. A sealed rule cannot be overridden. Deny conflicts and record the rule version. Enforce at gateway, CI and release time even if an agent ignores instructions. Filter knowledge by source permissions. Keep approved reusable lessons in reviewed files and private session history in restricted storage. Swap agents halfway through a task and recover from the issue, plan and evidence.
3. **State.** Store app metadata at `apps/{id}`, grants and operations in subcollections and releases by digest. Keep preview data separate from live records. Write immutable bundles to private Cloud Storage, container images to Artifact Registry and usage events separately from release pointers. Only trusted services use Firestore server clients. Check permissions on each object because server clients bypass Firestore Security Rules.
4. **Queue.** In one transaction reserve quota and persist an operation plus outbox record. Dispatch Cloud Tasks with an OIDC caller granted invocation only on the worker. Retry dispatch from the outbox. Return success only after durable completion. Reconcile lost responses by operation key. Quarantine repeated failures for operator review. Never replay a payment or message automatically without an idempotency guarantee.
5. **Evidence.** Bind issue, initiating employee, agent session, model, policy version, source SHA, affected apps, test report, immutable digest, cost and rollback target. Attribute model and infrastructure use to the initiating team. Limit concurrency, tokens, queries, build time and preview lifetime. Treat alerts as notifications. Test refusal before exceeding the application allowance.
6. **Promotion.** Default to preview only until the organization expressly enables a release policy. Within that authority, schedule routine reversible changes after passing tests, an agreed staging observation period, smoke checks and available error budget. Promote the same digest. Fail closed on missing evidence, a hold, policy changes or stale checks. Require separate approval for new permissions, destructive migrations, external effects or exceptions. Allow an operator to pause one app and restore a known good version. Never infer authorization to publish this learning site.

### Research behind the design

- [Shopify, Under the River, May 28, 2026](https://shopify.engineering/under-the-river) describes World as shared source, intent, skills and operating knowledge, with Nix for consistent builds. River separates persistent session history from replaceable agent processes and workspaces. The directory layout above is our proposed implementation.
- [Uber, August 28, 2025](https://www.uber.com/us/en/blog/controlling-the-rollout-of-large-scale-monorepo-changes/) describes staged cohorts for changes affecting many services. [Vibe, December 10, 2026](https://www.uber.com/us/en/blog/ai-vibe-coding/) stores app files and version pointers in object storage and supports graduation to Git-controlled releases. Here Git is authoritative from day one. Each app can release independently.
- Google Cloud documentation checked December 12, 2026 covers [IAP](https://docs.cloud.google.com/run/docs/securing/identity-aware-proxy-cloud-run), [build and deploy](https://docs.cloud.google.com/build/docs/deploying-builds/deploy-cloud-run), [task authentication](https://docs.cloud.google.com/tasks/docs/creating-http-target-tasks) and [Firestore access](https://docs.cloud.google.com/firestore/native/docs/security/insecure-rules).

## Run the first check

From the repository root run `python3 -I software-engineering-401/platform_lab.py` with Python 3.10 or later. [Read the script](./platform_lab.py). It uses temporary SQLite tables and fictional identities. Expect two PASS lines. It closes and reopens the database halfway through provisioning, retries twice and checks exactly one simulated service and database. It denies both anonymous access and a second owner's attempt to read or claim the first app. Change the fixture to your own fictional handoff and update the expected result. Remove the authorization call in a disposable copy and verify the test fails.

This exercise has no network code. It tests local state and ownership checks only. Real sign-in, remote failures, browser behavior, billing and provider permission require separate evidence.

## Design the organization can implement

| Component | Contract | Failure behavior |
| --- | --- | --- |
| Console and identity gateway | Exchange GitHub authorization server-side for members, or use the company's approved identity provider for employees. Map verified issuer and subject to organization and project roles. | Deny missing, expired or revoked identity. Repository access requires a separate grant scoped to the selected repository. |
| Agent interface | Expose the same policy-checked operations through HTTP and MCP. Keep the agent's authority within the caller's grant. | Unknown tools and unapproved side effects fail closed. |
| Project registry and worker | Store owner, environment, template digest, desired revision, operation key, resource IDs, state, budget and expiry. Reconcile queued requests with observed resources. | Pause ambiguous creates until reconciled. Never retry a billable create blindly. |
| Build and preview | Build reviewed templates in disposable workers with no admin secrets, restricted egress and resource limits. Store immutable artifacts and separate preview data. | Failed checks leave the current release untouched. |
| Data gateway | Resolve project from verified context. Use short-lived delegated access for company sources and let the source enforce user permissions. Keep database secrets in a trusted backend. | Reject cross-project requests. Disable connectors that cannot enforce actor permissions. |
| Operator console | Show owner, access, test evidence, spend, audit trail, version, export and retirement. | Suspend one project without interrupting others. |

### 0. Discover and decide

Write `platform/plan.md` with owner, users, approved data classes, retention, region, identity, repository, CI, hosting, storage, secrets manager, logging, support and spending authority. For each entry record evidence, a local fallback and the person who can approve a change. Default to loopback, SQLite, saved model responses, no external writes and zero paid capacity. Document trust boundaries and review untrusted code execution separately before enabling arbitrary builds.

### 1. Build one local app

Write `apps/shift/spec.md` with fictional notes, expected owner, next action, deadline and missing facts. Generate a form, draft, source comparison and explicit human approval. Mark missing facts unknown. Store drafts separately from approvals. Use server-side fixture sessions in local test mode only. Refuse to start a deployed environment with fixture auth. Test two users, reload and export. A second user must receive no private fields even by direct API request.

### 2. Turn the app into a reusable service

Define typed operations `plan_app`, `stage_app`, `get_status`, `run_checks`, `request_release`, `export_app` and `request_retirement`. Derive actor from the session. Validate project, revision, scope and request key. Return operation ID, state, estimated cost and evidence links. Reusing a key with changed input must fail. Store job and intent atomically. Use a worker lease and stable resource tags. Test a lost response after remote creation with a fake adapter that retains state outside the worker. Verify reconciliation finds the existing resource. Test simultaneous retries and quota exhaustion.

### 3. Prove the preview

Create an isolated preview per revision. Run unit, policy and browser tests against the spec. In two browser contexts create a draft, approve it, refresh, deny the other user's direct read and verify revocation. Capture redacted results against the artifact digest. Intentionally break the save button and prove the release request is blocked. Restore the last good digest and rerun. Add a second template, such as a supply checklist, through the same operations without changing the worker.

### 4. Connect one organization

After authorization, integrate the actual identity provider and one read-only source in a sandbox. Verify two people see exactly the rows the source permits. Recheck rights on refresh and key caches by tenant, actor and grant version. Start with on-demand reads. Schedule refresh only with a named owner, delegated scope, expiry and a stale-data indicator. Test revocation before the next refresh. Keep provider administration in a separate worker. For the foundation option review [hosting and funding conditions](../about/nonprofit-programs.md) first.

### 5. Release and operate

For exceptions and high-risk changes require a human outside the agent session to approve the exact action, project, digest, cost ceiling and expiry. Consume approval once. Recheck policy at execution. Promote the tested artifact by switching a version pointer. Keep a previous digest and verify schema compatibility before rollback. Test restore separately from code rollback.

Record actor, project, operation, decision, latency, error class and metered units without prompts, tokens or private records. Reserve budget before starting work and reconcile against invoices. Block new capacity at the cap. Alert the owner on failed builds, stale data, unusual spend and orphaned resources. Give support read-only diagnostics. Rehearse suspension, portable export, clean restore, credential revocation, deletion under retention policy and verification that billing stops.

Pilot with one team. Expand only when another team can build the second template, recover a failed release and retire it using the runbook. Publish the measured time to first preview, cost per active app, failed checks and unresolved risks. Keep provider approvals and production authorization separate from engineering test results.

## Design source

[Uber Engineering, December 10, 2026](https://www.uber.com/us/en/blog/ai-vibe-coding/) describes shared MCP tools, app specifications, browser-tested staging, identity propagation and human confirmation. The shift log, SQLite test and rollout plan here are an independent teaching design.
