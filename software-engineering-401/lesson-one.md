# Build the platform first

SE 401 · Lesson 1 · Narration script for review

![Platform architecture](./architecture.png)

**Standing rule.** Check the builder’s authority before accepting a change. Check each viewer’s permissions again when the app reads data. Prove both decisions with fictional records before connecting a live source.

## Build the platform first

Imagine you work at a nonprofit. A gift arrived this morning, and two funds could receive it. You want a tool that flags missing instructions. What would your organization need to put that tool in your hands?

## Who runs what?

An administrator connects Google Cloud and a private GitHub repository. The platform team sets budgets, models and access rules. Employees use a website. They can build and test an app with their work account, without handling provider keys.

## Read the architecture

Look at the top row. Google checks who signed in. The portal checks the request and reserves a budget before it queues a build. In the middle, an isolated coding agent proposes a change. At the bottom, the running app asks what the current viewer may see.

## Start with a question

You type, show me gifts that need a second look. The portal checks for a tool your team already uses. If one exists, propose a change. Otherwise, agree on an example that the new app must handle.

## A gift with a missing answer

A fictional gift totals one thousand dollars. The instructions assign six hundred to Fund A. That leaves four hundred. Should the app send the rest to Fund B? Pause here. What evidence would authorize that decision?

## Turn the gap into a test

The app can calculate the difference. It cannot infer the donor's intent. Flag the missing instruction and leave the ledger alone. Save that example as a test. If an update silently fills in Fund B, the platform should reject the change.

## What builds the app?

Behind the portal, a worker starts an isolated T3 session. The platform selects a coding model approved for this task. The model gets fictional records and a schema. A separate service submits the proposed change to the organization's GitHub repository.

## One repository, many apps

A second team builds a follow-up queue. Both apps use the same permission checks. Each has its own release history. Change a label and test the form. Change a shared permission check and test every app that depends on it.

## Share the app safely

One reviewer can see both funds. A colleague can see only Fund A. Both open the same app. The gateway checks each viewer's permissions. The colleague must learn nothing about restricted gifts, even from totals or exports.

## Three possible reference apps

Try three reference apps. One flags missing instructions. Another compares a proposed split with a sample accounting entry. A third tracks follow-up questions. Test all three with fictional records, without connecting a live donor account.

## Your first architecture test

Sketch the path from sign-in to preview. Mark where the platform checks identity, approves a tool and limits data access. Now revoke one user's access and refresh. If the old preview still reveals a gift, you have found a failed test.

[Course and exercises](./index.md) · [Implementation brief](./build.md)
