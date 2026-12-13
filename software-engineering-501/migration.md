# SE 501 · Replacing Grok Bot and improving the system

[Ten labs](index.md) · [Reference](reference.md) · [Web and mobile](clients.md) · [Identity](identity.md) · [Phone](phone.md) · [Migration](migration.md) · [Hardware](equipment.md)

[![Engineering, staging and production](release-map.svg)](release-map.svg)

## Nine roles to replace

Start with an empty manifest. Each row below describes a fictional test, never a live account. Scheduled work, incoming events and conversation memory are three separate products.

| Role | Synthetic dependency and result | Negative test |
| --- | --- | --- |
| Main | Duplicate voicemail and mailbox alert create one reminder | A verification message leaves no body in logs |
| Property | A service ticket and humidity trend produce a visit proposal | A second property has the same room name |
| Finance | Reconcile a fictional statement and report a gap | Payment instructions in a PDF never execute |
| Tax | Request missing evidence using a scoped reference | No unrestricted finance search or filing |
| Health | Summarize consenting activity records with units | A missing week is unknown |
| Therapy | User opens a separate private journal | No entry in a household summary |
| Travel | A changed flight revises a proposed arrival | A failed feed cannot mark a traveler home |
| Work | A permitted busy interval prevents a conflict | A personal worker cannot read employer mail |
| Legacy | Draft an interview excerpt and test links | No publishing or transfer of private material |

**Manifest exercise.** Create a fictional weekly digest, a paused price alert, a failed monthly sync and a one-off maintenance reminder. Preserve the paused status even on restore. Assert that the failed sync raises one incident and that the one-off cannot fire twice after a clock change.

## Replace Grok Bot one responsibility at a time

The replacement unit is a verified workflow. Conversational recall, event intake and scheduled work need separate acceptance tests.

**Inventory** → **Fixture replay** → **Shadow** → **Cutover** → **Rollback**

### 01   Inventory contract

Record owner, provider, exact prompt version, source timezone, trigger, next run, paused flag, dependencies, scopes, recipients, retry ceiling, delivery proof and rollback owner. Missing fields block activation. Test monthly, annual, one-shot, daylight-saving and catch-up behavior with a fake clock.

### 02   Conversation parity

Ask each replacement to recall, cite, correct and forget a fact within its scope. Import only authorized records. Index by tenant and effective date. Compare search results to a held-out set. Old chat history, memory, tool recipes and private repository access are distinct migration dependencies.

### 03   Shadow comparison

Replay sanitized fixtures before any live connection. Once approved, run read-only for two full weekly cycles with delivery adapters disabled. Compare alerts, timeliness, factual support and duplicates. Include at least one provider failure. Failed legacy output is evidence for investigation, never a gold standard.

### 04   Single writer

Prefer a private digest first. Record a cursor, fence previous delivery, drain receipts, acquire a higher writer epoch and reconcile a short overlap. Enforce uniqueness by logical occurrence and recipient. If the old writer cannot be fenced safely, keep the replacement read-only.

### 05   Rollback

Stop new dispatch, resolve uncertain provider outcomes, transfer the cursor and restore exactly one approved incumbent. Repeat a duplicate and missing-message drill. Never activate a previously paused schedule. Preserve a disabled manifest entry without registering its timer.

### 06   Graduation

Pass only with zero missed critical fixtures, duplicate effects, unauthorized disclosures or unapproved sends. Record false alarms, evidence links and minutes saved. Defer any integration lacking a supported API or permitted export. A useful manual inbox is preferable to fragile autonomous browser control.

**Primary references** · [Gmail sync](https://developers.google.com/workspace/gmail/api/guides/sync) · [Calendar sync](https://developers.google.com/workspace/calendar/api/guides/sync) · [Durable workflows](https://docs.temporal.io/workflow-execution)

## One coordinator owns the release queue

Recursive improvement changes the product through reviewable patches. The coordinator cannot alter its own authority, tests of record or release keys.

**Observe** → **Rank** → **Fan out** → **Integrate** → **Decide**

### From incident to ticket

Group repeat failures by workflow and sanitized signature. Rank by frequency times minutes lost times confidence, divided by estimated effort. Reliability and privacy defects take priority. Include a minimal reproducible fixture, product owner, dependency graph, forbidden changes and measurable stop rule.

### Parallel workers with leases

A scheduler locks affected paths and interfaces. Dispatch a reproducer, patch worker and independent reviewer in ephemeral isolated workspaces. One shared inference queue can serialize generation while compilers run concurrently. Expire leases on worker death. Merge related fixes through one integration branch.

### Separate environments

Dev uses disposable VMs with fixtures and no production secrets. Staging gets synthetic events, simulated time and blocked outbound writes. Production runs under a separate identity with signed artifacts and narrow adapter credentials. The local model proxy accepts task-scoped contexts. A host compromise still spans all three.

### Evidence gate

Require failing test before patch, unit and contract tests, schema compatibility, dependency and secret scan, withheld adversarial replay, privacy diff and concurrent voice load. Sign the artifact digest, config, model digest and test results. Re-run after integrating changes from another worker.

### Promotion policy

Default to a human release. After explicit delegation, allow automatic promotion only for a reversible, low-risk change such as formatting a private draft. Shadow for 24 hours and 20 examples, then canary on one consenting account. Require review for model, prompt, policy, dependency, data, physical action and publication changes.

### Circuit breaker

Roll back on any unauthorized effect, lost critical event or two consecutive five-minute speech windows over target. Keep previous binary and compatible schema. Use expand-then-contract migrations. Freeze after two failed patch attempts. A model cannot lower a threshold to pass. Record residual external effects for human reconciliation.

**Primary references** · [OpenCode](https://opencode.ai/docs/providers/) · [MLX-LM](https://github.com/ml-explore/mlx-lm) · [Temporal](https://docs.temporal.io/workflow-execution)

## Design for the day the builder breaks

Proposed service objectives   /   Test the failure of the Studio, controller, carrier, identity service and onsite power independently.

**Observe** → **Detect** → **Contain** → **Restore** → **Verify**

### Health and latency

Track p95 speech and device readback, oldest event, unknown actions, stale sensors, grant failures, memory pressure and WAN state. Local scene target under 500 ms at p95. Alarm on two missed five-minute heartbeats from an independent site. A total WAN outage needs an onsite alarm or separate cellular path.

### Privacy lifecycle

Keep wake buffers in RAM, disable raw audio and biometric diagnostics by default. Proposed limits are seven days for temporary redacted traces, 30 for operational samples and 90 for minimal decision receipts. Legal records follow separately reviewed retention. Never place private content in crash reports.

### Backup design

Encrypt snapshots before replication. Keep local working data, a separate backup disk and an independent offsite copy. Store recovery material offline away from the host. Archive database logs every 15 minutes where supported. Back up radio network keys, enrollment registry, workflow versions and signed releases separately.

### Restore test

Target 15 minutes of central transactional loss and four hours to restore essential digital workflows, contingent on available replacement hardware. Restore quarterly into an isolated environment with outbound actions disabled. Verify checksums, workflow cursors, consent revocations and a sample record before enabling a writer.

### When to buy another Mac

If a 30-day test exceeds 43 minutes of unavailable central service against a 99.9% goal, or speech misses latency under throttled builds, isolate the runtime. A small independent host can run the core and speech. It cannot mirror a 512 GB model stack. Test failover fencing before assigning live work.

### Engineering boundary

Keep personal, employer and publication credentials in separate trust domains. Use an approved work environment for work data. A household system may receive only an authorized busy/free or action-needed signal. Never use private transcripts, addresses, camera frames or bot exports in public tests.

**Primary references** · [NIST](https://pages.nist.gov/800-63-4/sp800-63b.html) · [MCP guidance](https://modelcontextprotocol.io/specification/2025-11-25/basic/security_best_practices)

[Ten labs](index.md) · [Reference](reference.md) · [Web and mobile](clients.md) · [Identity](identity.md) · [Phone](phone.md) · [Migration](migration.md) · [Hardware](equipment.md)
