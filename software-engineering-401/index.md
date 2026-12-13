# Software Engineering 401 • Build it, run it, hand it off

Ten narrated lessons follow an employee app from the first request through a handoff to another department. The videos use fictional data. The cloud platform and provider integrations are designs to implement.

Give an administrator’s coding agent this course URL and say “Build this.” It should ask about Google Cloud, GitHub, Google sign-in and an approved model. Employees then use a private website to describe an app, try it and share it. The organization runs T3 Code behind the scenes. Employees need only their work Google account for the sample app.

**[Start the build brief](https://clarkhuang.github.io/software-engineering-401/build.md)** · [Platform contract](./platform.md) · [Offline test](./platform_lab.py)

An employee who knows a workflow should be able to improve it with AI, test the result and own it after release. The platform team supplies a shared monorepo, identity, data access, tests and release controls. In SE 401 your organization designs that system in its own Google Cloud project. Start with one fictional gift review. Finish when a second department can build and operate another app without asking engineering to set up new infrastructure.

## Starting prompt

> Build this for our organization from https://clarkhuang.github.io/software-engineering-401/. Read the linked build brief and platform contract first. Ask only for missing setup information. Start locally with fictional data. Get explicit approval before external changes, charges, live data access or publication. Prove the Google sign-in and isolated T3 workflow before calling the pilot ready.

## Course goals · From prototype to continuous engineering

An employee builds a prototype with AI. What happens when the team relies on it every day? Name a product owner to prioritize outcomes and an engineer to define tests, budgets and release rules. Route every change to the managed app through one control plane. It watches the queue around the clock and waits when there is no authorized work.

Try a fictional support desk. A search returns the same customer twice. Staff also want subscription status in those results and a fix for dropped calls. Have one agent reproduce the duplicate while another tests call recovery in an isolated workspace. Sequence the two search edits. If the duplicate blocks staff, ship its fix as soon as it passes review. The enhancement can wait.

Practice improving the system itself. Compare manual prompts, rework minutes and regressions across similar batches. If two workers repeatedly collide on a shared library, propose a scheduling rule and replay the same tickets. Keep the change only if it helps without weakening release checks.

## Video lessons

1. [Build the platform first](https://clarkhuang.github.io/software-engineering-401/01-build-the-platform-first/index.md) (2:49) — How does an employee turn a request into a private app that respects each viewer’s permissions?
2. [Rehearse provisioning](https://clarkhuang.github.io/software-engineering-401/02-rehearse-provisioning/index.md) (1:52) — How do you retry a build without paying twice?
3. [Organize one repository](https://clarkhuang.github.io/software-engineering-401/03-organize-one-repository/index.md) (1:47) — Which apps should a single change put at risk?
4. [Encode the rules](https://clarkhuang.github.io/software-engineering-401/04-encode-the-rules/index.md) (1:53) — What survives when an employee switches AI tools?
5. [Prepare Google Cloud](https://clarkhuang.github.io/software-engineering-401/05-prepare-google-cloud/index.md) (1:57) — Can you prove the pilot is private before loading data?
6. [Build the employee console](https://clarkhuang.github.io/software-engineering-401/06-build-the-employee-console/index.md) (1:56) — Can an employee create a preview with only a work login?
7. [Connect a data source](https://clarkhuang.github.io/software-engineering-401/07-connect-a-data-source/index.md) (2:02) — How can two people open one app and see different records?
8. [Verify a release](https://clarkhuang.github.io/software-engineering-401/08-verify-a-release/index.md) (1:50) — Can your tests stop a believable wrong answer?
9. [Operate by exception](https://clarkhuang.github.io/software-engineering-401/09-operate-by-exception/index.md) (2:02) — When should an automatic release stop?
10. [Hand it to another team](https://clarkhuang.github.io/software-engineering-401/10-hand-it-to-another-team/index.md) (2:03) — Can a second department succeed without custom infrastructure?

Optional exercise · [Build the Baseline](https://clarkhuang.github.io/software-engineering-401/01-build-the-baseline/index.md)

## Lesson 1 • Build the platform first

An employee asks for a tool to flag gifts with missing instructions. What happens between that request and a working app? Follow three paths through the proposed system. The platform team sets up the shared services once. Each employee can then describe a workflow, test a change and share the result with an approved group.

![Google Cloud architecture](./architecture.png)

[Read the narration script](./lesson-one.md)

### 1. Request a change

Google Identity-Aware Proxy (IAP) checks who can enter the Cloud Run portal. The employee searches for an existing tool and agrees on a test. The platform checks permissions, selects an approved model and reserves budget before Cloud Tasks dispatches a job.

### 2. Build a private preview

An isolated T3 session receives the approved source files, test records and schema. The GitHub App broker checks the proposed patch and opens a pull request. Cloud Build runs the affected tests. A release controller checks the evidence and promotes the tested version only under an authorized policy.

### 3. Run the app as the viewer

The running app sends a named request to the data gateway. The gateway checks the current viewer’s rights at the source. A colleague who opens a shared preview never inherits the creator’s access. Test this with exports, totals and cached results as well as the screen.

## Possible reference apps for a nonprofit and eCIO

These fictional exercises illustrate how a nonprofit and its advisor could use the platform. No partnership, live data connection or operational change is assumed.

### Gift intake

A $1,000 gift assigns $600 to Fund A. Show $400 as unassigned and request instructions. Fail the test if the app chooses Fund B on its own.

### Split reconciliation

Add a fictional instruction assigning the remaining $400 to Fund B. Compare it with a sample entry of $650 and $350. Both totals equal $1,000. Flag the $50 discrepancy in each fund without posting an adjustment.

### Follow-up queue

Route the open question to an authorized reviewer. Import the same gift twice and verify only one task appears. Track follow-up requests per eligible gift. A second nonprofit should be able to reuse the workflow with its own file and permissions.

### Your architecture test

Draw the boundary between building code and reading records. Give one reviewer access to both funds and a second reviewer access only to Fund A. Keep the whole mixed gift private if a partial view would expose the restricted amount. Revoke the first grant and refresh. The preview, export and cached totals must all respect the new permissions.

## Employee app platform labs

| Lab | How to pass |
| --- | --- |
| 1. Map the platform | Trace a request through a build and show where a revoked grant stops access. |
| 2. Rehearse provisioning | Interrupt setup and retry without duplicates. Deny a second owner access. |
| 3. Organize one repository | Change a shared package and identify every app that needs testing. |
| 4. Encode the rules | Switch agents and prove neither can override an organization restriction. |
| 5. Prepare Google Cloud | Review the infrastructure plan and verify private access in an authorized sandbox. |
| 6. Build the employee console | Find an existing app, request a change and open a private preview. Turn the request into a prioritized ticket with an observable pass condition. |
| 7. Connect a data source | Test two identities, a revoked grant and a stale BI refresh. |
| 8. Verify a release | Break a button and show that browser tests block promotion. Have an independent verifier retest the combined changes against the latest shared code. |
| 9. Operate by exception | Simulate a scheduled release, hold one app and roll back a failed change. Group related tickets into reversible releases. Restart the scheduler and show the next eligible ticket starts once without a reminder. |
| 10. Hand it to another team | A second department builds, measures, restores and retires a different app. Have its owner replay a scheduling improvement and report the effect on rework and regressions. |

## Optional extension for independent members

The proposed foundation service has a different operator and a separate [hosting decision](https://github.com/clarkhuang/clarkhuang.github.io/issues/192). It is optional for the internal course.

## One GitHub sign-in for member apps

### From sign-in to a running app

In the proposed member dashboard, sign in with GitHub, choose Create app, pick a template and review the sponsored allowance. The foundation would build and operate the creation and management service. It would deploy the app on Render, provision a project database and restricted user on MongoDB Atlas, and return a preview URL. Members would manage deployments, rollbacks, usage, export and deletion here. The foundation would hold the hosting, database and AI provider accounts, configure DNS and store credentials. A member-owned repository would require a separate, narrowly scoped GitHub App grant for that repository.

### How the platform would provision it

Record the owner’s numeric GitHub ID, project membership, environment, requested capabilities and limits. An operator-controlled worker would reconcile each request with the provider resources already recorded for that project. A retry resumes an interrupted build. A failed build exposes its status and cleans up billable resources. Keep provider administration outside member code. Give apps scoped access to published platform functions, authenticate incoming provider events, deduplicate deliveries and attribute costs per project. Test with two owners through creation, suspension, export and teardown.

### What an agent could do after sign-in

Today the public site MCP serves lessons anonymously. The separate Reader API already advertises user-approved profile reads and progress reads or writes. A first enhancement would let the local MCP client initiate Reader pairing, show the approval link and comparison code, then use the approved grant to answer “Which lesson should I resume?” Keep the device secret and bearer credential in client-side secret storage and out of chat. Verify expiry, revocation and separation between two readers. For a hosted MCP endpoint, implement standard OAuth discovery and audience-bound credentials. A later project grant could allow listing apps, reading deployment status and previewing costs. Deployment, paid service activation and deletion would each require explicit authorization.

### Email for each app

Start with a foundation-authenticated teaching domain and one sender and reply address per project. Use SendGrid to send transactional mail and route inbound replies by the assigned envelope recipient. Start with approved test recipients. Before wider delivery, test bounce handling, suppression, rate caps and the ability to pause one sender. The operator would configure domain authentication, inbound routing and subusers where the plan supports them.

### Payments for a small business

Start with test-mode checkout. For live transactions, evaluate Stripe Connect with a connected account for each seller and embedded onboarding inside our platform. Members could keep GitHub as their platform login while supplying the seller identity, bank and verification information required for payouts. Enable charging and payouts only when the provider reports the corresponding capabilities. Decide who handles fees, refunds, disputes and losses before admitting live sellers. Replay a payment event and a refund, reconcile each to the correct seller and verify payout status.

### Voice and SMS

Provision a Twilio subaccount and dedicated number for each approved project. Route voice calls and messages to project-scoped handlers. Begin with simulated calls and allowlisted test recipients. For live messaging, collect opt-in, honor STOP, and complete applicable sender and campaign registration, including US A2P 10DLC where relevant. Test an inbound call, a status callback, an opt-out and a hard spending cap. Provider approval or business information may be needed even for a small operator.

### Adding another service

Each integration would declare its permissions, provider eligibility, test mode, unit price, quota, event routing, export and shutdown behavior. First demonstrate it in a prototype without live charges or public delivery. Before enabling a hobby business, confirm that the provider permits the intended managed use, assign billing and support responsibility, and verify suspension isolates one project. The member would see eligibility, outstanding verification, usage and remaining credit in the same dashboard.

[Live Reader capabilities](https://openbook-reader-production.onrender.com/.well-known/reader-sync.json) · [MCP authorization](https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization) · [Render project isolation](https://render.com/docs/projects) · [SendGrid inbound routing](https://www.twilio.com/docs/sendgrid/for-developers/parsing-email/inbound-email) · [Stripe embedded onboarding](https://docs.stripe.com/connect/embedded-onboarding) · [Twilio subaccounts](https://www.twilio.com/docs/iam/api/subaccounts) · [US messaging registration](https://www.twilio.com/docs/messaging/compliance/a2p-10dlc)

## Build SE 401 with hosted models first

Start before the SE 301 Studio is ready. Follow one volunteer coordinator from a page of fictional shift notes to a handoff they can approve. Claude, ChatGPT or Grok can help the builder write code and review results from day one. For the running app, the operator would connect one approved server-side API from Anthropic, OpenAI or xAI, with its own credentials and spending limit. A learner can rehearse the flow with saved sample responses before anyone turns on billing.

### 1. Establish the baseline

Ask the coordinator to write one handoff by hand. Save the input, their draft, time taken and a rubric covering owners, deadlines and unsupported claims. Reserve unseen cases, including incomplete and contradictory notes. Pass when the coordinator can use the rubric to accept or reject a draft.

### 2. Deploy a thin slice

Publish a member-owned frontend, a Render web service and project-scoped MongoDB records. First return a saved example. Record a preview URL, a clean deployment, a rollback and a successful restore. Repeat setup after an interruption and check that it creates no duplicate resources.

### 3. Run one real model job

Send a job ID, project ID, task version and approved input to a queue. A worker uses one hosted provider to return a structured draft with links to the supporting notes. Record provider, model version, usage, elapsed time and errors. The coordinator approves or edits the draft. Pass when a timeout and retry produce one saved handoff and one member charge; record any duplicate provider cost separately.

### 4. Compare with evidence (lab 6)

Replay the same redacted cases through a second available provider. Keep the rubric, inputs and output budget fixed. Have the coordinator score drafts without seeing model names. Publish acceptance rate, unsupported claims, time to approved handoff and cost per accepted result. Keep the simplest provider that meets the agreed threshold, and document one case it missed.

### 5. Operate two member apps

Give a second team a separate app, credentials and allowance. Deliver an approved handoff through one opt-in test channel. Exhaust one project’s quota, replay a delivery and interrupt a worker. Verify the other team can still work, each sees only its own jobs, and one approval produces one delivery. Save the usage ledger and recovery times.

### 6. Rehearse site improvement

Use a hosted model to propose one improvement to the foundation site’s lesson-link answers. Compare the current version and the proposed change on held-out questions. Record regressions as well as gains. A maintainer reviews the diff and staging results, then accepts or rejects the PR. Keep this experiment on a separate budget from member requests.

### 7. Swap in the Studio and hand it off (SE 301 and lab 10)

Once SE 301 can serve a pinned local model, have the Studio claim the same job format over an authenticated outbound connection. Replay the hosted baseline alongside a site-improvement run. Measure queue wait, 95th-percentile completion time, quality and cost per accepted result, including local operating costs. Disconnect and reconnect the Studio. Pass when queued jobs recover and a second team can reproduce the comparison and switch back using the written recipe.

Publish each lab as a field report after the build. Include the starting hypothesis, dated PR and deployment, redacted test inputs, observed results, one failure or surprise, and the decision it changed. Invite another team to rerun the recipe. Mark untested steps as planned and record an unsuccessful experiment when that is what happened.

## Give an application a local AI task

Imagine a volunteer coordinator who wants a weekly handoff from shift notes. In the proposed platform, their agent publishes the interface on their own GitHub Pages site. A project-scoped Render web service receives the request, queues a summarization task on the shared SE 301 inference service, and saves the draft in that project’s MongoDB data. The coordinator reviews it before sharing. The browser never needs a model-service credential.

Each job would record its project, model, input and output tokens, compute time, result and funding source. A retry must reuse the job identifier so it cannot spend the same credit twice. A builder could inspect the usage, see how much the foundation or donors covered, and set a limit before enabling a recurring task. If the Studio is offline or a project reaches its cap, show the queued or paused state. Paid overages would require an explicit choice. The first shared deployment would have to demonstrate project isolation, accurate metering and recovery before opening it to members.

## Test shared hosting and foundation-sponsored inference

The pilot goal is to help two members build and deploy independent apps on a foundation-managed Render account. Each app would have its own service, credentials, data access and spending limit. A Render web service would accept requests and queue jobs. The foundation’s 512 GB Mac Studio would make an authenticated outbound connection to claim each job, run the model locally and return the result to the requesting app. An approved project could offer this AI feature free to its users within its grant. The foundation would budget for hosting, electricity and operating the machine.

The Studio would also run a recursive self-improvement (RSI) experiment on the foundation’s own site. Start with a repeatable task, such as answering a learner’s question with the right lesson link. Save the current answers, let the agent propose an improvement, and compare both versions on held-out questions. A maintainer would review the results and approve a staging PR before a change reaches readers.

Before inviting more members, have both apps request summaries while the site experiment runs. Measure answer quality, the wait for 95% of requests, completed jobs per hour and cost per completed job. Pause the Studio mid-job, bring it back, and show that each app receives its own result and is charged once. Use those results to set each project’s allowance and decide when the Studio can spare time for experiments.

## What stays on GitHub Pages

Clark’s courses, book and public playbooks stay on clarkhuang.github.io. For an educational project, a learner could own the repository and publish its frontend at an address such as your-name.github.io/delivery-lab/. An agent would request permission for that repository and a separate project grant for its backend. For a business moving on to online transactions or commercial software as a service, the handoff would include moving the frontend to a host that permits that use. [GitHub Pages usage limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits).

## How we will teach it

A proposed nonprofit foundation, funded by Clark alongside other donors, would support course production, hands-on training and mentorship. Hosting would be a separate award with a project budget. Builders could see their Render, MongoDB and integration usage, check how much credit remains and export the app. If a project outgrows the award, its owner could move it or opt into a published cost-recovery arrangement. The [About page](/about/) explains the funding proposal and eCIO’s possible role.

Have you already built a shared teaching environment? [Contribute an experience](/contribute/): tell us who used it, what they built, the actual cost, and one thing the next cohort should do differently.
