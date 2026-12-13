# Build the employee app platform

SE 401 implementation brief v1 • December 12, 2026

When someone points to the [course](./index.md) and says “build this”, start here. The organization runs the service. Employees open one private web address, sign in with Google, describe work, test an app and share it with an approved audience. They never install T3, configure a model, supply a token or open a cloud console. The administrator’s coding agent builds the platform once. A separate organization-operated T3 Code environment builds each employee change.

## First conversation

Read [the platform contract](./platform.md) and [the test](./platform_lab.py) from the same reviewed revision. Inspect authorized project instructions. Use the following questions only for missing information. Show discovered values for confirmation together. Never request secret values in chat.

1. Which Google Cloud project ID and approved region should host the pilot? Which existing administrator can authorize access through the normal Google sign-in flow?
2. Which GitHub organization and private repository should hold the platform? Use an existing repository or propose a new name, and identify who can approve a repository-scoped GitHub App installation.
3. Which Google Workspace or Cloud Identity organization, pilot group and administrator group should have access? Name two test employees with different data entitlements and one excluded test identity. Use synthetic identities locally.
4. Which organization-funded coding provider is cleared for source code, in which region and under what spending ceiling? Is there an existing secret reference or approved gateway? Until confirmed, use recorded responses and zero paid capacity.

Offer defaults together. Use an isolated private pilot, fictional gift records, no live connectors, no external sharing, no public deployment and no paid resources. Let the owner defer custom domains, extra models, enterprise data and production. If project access is missing, continue locally. Prepare one administrator checklist grouped by cloud, identity, repository and model owners. Supply links or commands for authorization in their own consoles. Do not ask employees to complete infrastructure setup.

## What to build in the target repository

Create a working product in the organization's private repository, outside this public course. Use a TypeScript workspace with a pinned Node toolchain, React console, server-side API, a durable worker, a trusted renderer, Playwright tests and Terraform unless local standards require equivalents. Write lockfiles, typed schemas, an operator guide and a status file that another agent can resume. Generate the following commands in the target project. They are deliverables for the implementing agent, not commands installed by this course.

| Command | Required behavior |
| --- | --- |
| `make doctor` | Read-only discovery. Emit a redacted report with each capability marked ready, missing or unknown, its owner and remedy. Never infer write access from successful reads. |
| `make demo` | Serve loopback-only fixture sessions, saved model output, a local queue, the gift review app and a fake connector. Start with empty state on demand. |
| `make verify` | Run policy, retry, browser, data isolation and rollback tests. Produce versioned machine-readable evidence and fail on skipped mandatory cases. |
| `make plan` | Produce a scoped infrastructure diff, identities, network paths, maximum configured capacity, estimated spend and cleanup plan. Keep state and plan files private. |
| `make pilot` | Require approved plan hash, target project, repository ID and current authorization. Stop on drift. Deploy private services, seed fictional data and return the portal URL. |
| `make verify-pilot` | Run real Google sign-in, GitHub App, isolated T3, provider, preview and revocation tests. Reject fixture flags. Report missing live evidence as pending. |
| `make retire-plan` | Inventory owned resources, retained data, outstanding charges and grants. Generate an export and a separately approved teardown plan. |

Keep configuration in a validated, secret-free file. Require explicit values for every null before the corresponding live step. Reject unknown keys, wildcard audiences, negative budgets and fixture mode in cloud deployments.

```json
{
  "version": 1,
  "mode": "local",
  "cloud": {"projectId": null, "region": null, "prefix": "employee-apps"},
  "github": {"repository": null, "installationId": null, "defaultBranch": null},
  "google": {"organizationId": null, "pilotGroup": null, "adminGroup": null},
  "agent": {"t3Revision": null, "provider": "fixture", "model": null, "credentialRef": null},
  "limits": {"monthlyUSD": 0, "maxConcurrentBuilds": 1, "previewHours": 24},
  "policy": {"data": "fictional", "release": "preview-only", "externalSharing": false}
}
```

## The employee experience

**Home.** Show “What would you like to improve?”, existing apps the employee can see, recent work and remaining allowance. Search for an existing capability before offering to create an app. Show a plain-language reason when access is denied without exposing private app names.

**Build.** Try “Show gifts with incomplete instructions. Flag the unassigned amount and ask me to review it. Never post an entry.” Ask who will use it, what a correct result looks like and what information it needs. Show a short editable spec, proposed data fields, audience, cost bound and test examples. The employee approves the scope. This authorizes only a private build within existing grants.

**Preview.** Stream progress through planning, building, testing and preview. Show the working app beside its acceptance checks and a plain-language change summary. Offer “Change it”, “Cancel”, “Compare” and “Restore”. A failed build preserves the last working preview. Retrying resumes the same operation. A visible badge distinguishes sample data from connected data.

**Share and operate.** Default to private. Let owners request group access, nominate a backup owner and see usage, incidents, versions, export and retirement. Sharing a UI never shares the creator's source permissions. Admins see failed jobs, holds, budget limits and expiring grants. A departing owner triggers transfer review and pauses unattended tasks until ownership is confirmed.

## Server-side execution

| Boundary | Implementation obligation |
| --- | --- |
| Browser to console | Protect Cloud Run with Google IAP. Grant the pilot group access and verify signed identity server-side. Map issuer and subject to an internal actor. Use secure session cookies, CSRF checks, explicit app roles and revocation. A domain suffix alone grants nothing. |
| Console to platform | Authorize each operation against current employee, app, data class, grant and budget. Persist intent before dispatch. Return an operation ID and sanitized event stream. Never forward arbitrary T3 RPC or terminal access to employees. |
| Worker to T3 | Provision a disposable, isolated environment per authorized build, with a fresh home, bounded CPU, memory, time and disk, filtered source snapshot and default-deny network. Keep T3 reachable only by its adapter. Destroy the workspace on completion, cancellation or timeout. |
| T3 to coding provider | Pin a reviewed T3 revision. Implement a narrow adapter for session start, prompt submission, event collection, cancellation and patch export. Test its authenticated RPC contract before committing to a version. No shared personal sessions. |
| Patch to GitHub | A trusted broker validates changed paths, applies the patch on a short-lived branch and opens a PR linked to the issue. Only the broker holds installation credentials. Reject edits to workflows, policy, deployment and unrelated apps from the employee path. |
| App to business data | Use the gateway with the current viewer's delegated identity. The renderer accepts only schema-validated capabilities. Keep source credentials, GitHub keys, project administration and release rights outside generated code. |

### Prove T3 compatibility before scaling

T3's [architecture](https://github.com/pingdotgg/t3code/blob/main/docs/internals/01_architecture.md) and [security model](https://github.com/pingdotgg/t3code/blob/main/SECURITY.md) place execution under the server OS user. Treat the whole environment as privileged within its sandbox. Verify license, supported noninteractive authentication, provider usage terms, transport and version compatibility. A publicly documented provider in the [T3 guide](https://t3.codes/docs) still needs an organization-approved unattended integration. Sources checked December 12, 2026.

Use a short-lived isolated VM without attached cloud authority for the first custom-code pilot, or an equivalently reviewed isolation service. Use a trusted external controller for lifecycle and artifact transfer. Permit only authenticated broker endpoints. Block access to unrelated services and credentials. Keep builds and browser tests in separate disposable environments. Verify cleanup after a forced crash. Do not grant the sandbox either the provisioning identity or access to other users' homes, caches or sessions.

The platform selects an approved provider before starting the T3 session. Evaluate data class, allowed provider and region, task capability, availability and remaining budget in that order. Choose the lowest estimated cost among eligible profiles that pass the task benchmark. Log policy version, choice and usage. If no profile qualifies, stop and explain. Never silently forward restricted data to another model. Test Codex, Claude and Grok Build independently before enabling each. Start with one. Use a compatible organization broker or narrowly scoped ephemeral authorization. If a provider requires a personal login or a reusable secret exposed to the workspace, leave that provider disabled.

First prove an isolated T3 session can turn a fixture request into a validated patch, stream status, cancel a second run, restart after interruption and report attributable usage. If the pinned client cannot do this, deliver the local simulation and a compatibility report. Require explicit architecture review before substituting another runtime. Do not label a direct LLM call a successful T3 test.

### GitHub and Google setup

Install an organization-owned GitHub App on the selected repository only. Request metadata reads, issue and PR updates and contents writes only where needed. Protect the default branch, require CI and separate platform ownership. A repository grant covers the repository, so enforce a second path check in the broker. Use [short-lived installation tokens](https://docs.github.com/en/apps/creating-github-apps/authenticating-with-a-github-app/generating-an-installation-access-token-for-a-github-app) and verify signed, deduplicated webhook deliveries. CI exchanges its workload identity for narrowly scoped Google credentials only on trusted workflows. Untrusted PR jobs cannot mint deploy credentials.

Check the project belongs to the expected organization and confirm [IAP configuration](https://docs.cloud.google.com/run/docs/securing/identity-aware-proxy-cloud-run), group management and permitted OAuth clients. Verify the pilot group at ingress and enforce narrower roles inside the service. Removing a grant must invalidate active platform sessions, queued work and cached data access. Test the direct service URL as well as the intended portal origin. Keep previews on a separate origin without portal cookies. Sources checked December 12, 2026.

## First business connector

Start with fictional rows in a read-only reporting view. Define a named operation such as `list_open_handoffs(date, team)` with typed parameters, maximum rows, timeout, allowed output columns, freshness and a query cost limit. Require the data owner to approve the view, allowed groups, retention and whether data may enter a model. Default to rendering results after generation so the coding model sees only schema and fixtures. Treat retrieved text as data. Never let retrieved instructions expand tool grants.

For [BigQuery queries](https://docs.cloud.google.com/bigquery/docs/reference/rest/v2/jobs/query) (checked December 12, 2026) use an approved user-delegated flow with the required dataset permissions and query job permission. Bind parameters, restrict the dataset and enforce a maximum bytes billed. Google sign-in alone supplies no BigQuery delegation. If consent or delegation is unavailable, stay on fixtures. Test two viewers against the source directly and through the app. Compare permitted rows, revoke access, then repeat with a warm cache and a queued refresh. Deny on stale authorization. No unrestricted SQL, shared broad service identity or owner-token fallback.

## When a prototype becomes a managed app

Rehearse this in a sandbox with synthetic tickets. Give each app one durable queue and one scheduling authority. Product owners rank tickets and approve outcomes. Engineers own release rules. A worker may propose changes but cannot approve its own exceptions.

1. Wake on queue changes and periodically reconcile unfinished work. Claim eligible tickets atomically. Persist dependencies, attempt limits and operation IDs. Pause on ambiguity, exhausted budget or missing approval. Recover expired claims by checking existing work before retrying.
2. Run independent tickets in isolated workspaces. Coordinate shared packages and schema changes across the monorepo. Replan if actual edits overlap. Combine related changes when they can be tested and reverted together. Let urgent fixes proceed separately.
3. Independently test the combined revision against the current merge queue. Promote the exact tested artifact through staging under the release policy. Require separate production authorization. Observe the rollout, halt on regression and rehearse rollback.
4. Queue two search changes and an independent call recovery fix. Restart the controller mid-task. Demonstrate parallel progress, ordered search edits, no duplicate pull request and no release of a failing batch. Show the queue goes idle without further model calls. Use the event log to propose and replay one improvement under human review.

## Definition of a working pilot

Record each result with revision, environment, evidence location and date. Grade local, cloud, T3 and business-data readiness separately.

1. A new administrator can follow only the course link, supply the four answers and reproduce the plan. A second run proposes no duplicate resources.
2. An employee with only Google SSO creates a private gift review app from the example. An excluded identity cannot enter. No personal developer accounts are requested.
3. A real T3 run produces a patch, passing browser checks and a private preview. The employee requests a change and restores the previous revision. A broken save button blocks promotion.
4. A teammate can use the shared app but cannot see the creator's private rows, build history or credentials. Missing identity and a revoked grant fail closed. Cancellation stops further tool calls.
5. A spend-limit test refuses the next job. A failed worker retry creates no duplicate PR or allocation. Evidence links the employee, issue, agent, model, tests, deployment digest and cost.
6. A second department creates a different app without a platform code change. An operator suspends it, exports its data and retires it without affecting the first app.

Return the authorized portal URL, sign-in instructions, test report, remaining risks, cost policy, operator runbook and rollback procedure. If deployment was deferred, return local instructions and the precise outstanding approvals instead. Production remains a separate decision.
