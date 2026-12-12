# Nonprofit programs and member project allowances

Program research checked November 26, 2026. These are published offers the proposed foundation could apply for if eligible. Approval, the award amount and permitted uses must be confirmed with each provider.

| Provider | Possible use and eligibility |
| --- | --- |
| GitHub | Registered nonprofits can apply for a free Team plan for the foundation’s repositories, code review and deployment controls. [GitHub for Nonprofits](https://docs.github.com/en/nonprofit/nonprofit-teams-plan/getting-started-with-the-github-team-plan-for-nonprofits) |
| Anthropic | Eligible nonprofits can receive up to 75% off Claude Team and Enterprise plans for people building and teaching the labs. Budget separately for model API calls from running apps unless a grant explicitly covers them. [Claude for Nonprofits](https://www.anthropic.com/news/claude-for-nonprofits) |
| Twilio | Impact Access offers eligible organizations free units and discounts on selected products for mission-related communications. Confirm which voice, messaging or email costs qualify and whether a member project is covered. [Impact Access](https://www.twilio.org/en-us/support-and-resources/impact-access-program) |
| Google | Eligible organizations can activate a no-cost Workspace edition. In the US, Google requires qualifying 501(c)(3) status or a verified group exemption. Fiscal sponsorship alone does not establish eligibility. [Workspace offer](https://support.google.com/nonprofits/answer/18865828) · [Eligibility](https://support.google.com/nonprofits/answer/3215869?hl=en) |
| Stripe | Eligible nonprofits can request reduced processing fees when at least 80% of their Stripe payment volume comes from tax-deductible donations. Budget independently for member sales and onboard each seller through the platform’s payments provider. [Nonprofit pricing](https://support.stripe.com/questions/fee-discount-for-nonprofit-organizations) · [Connect onboarding](https://docs.stripe.com/connect/embedded-onboarding) |

## Funding a member app

A builder would sign in with GitHub and see the allowance, what it covers and what happens at the limit. Grants could combine donor funds, inference on foundation-owned hardware and credits that specifically cover the project. Estimate costs at ordinary rates until the provider confirms coverage. Record which projects may use each award, its expiry, and who covers costs after it runs out.

## Who operates the app?

Hosting review, December 12, 2026. The [SE 401 proposal](https://clarkhuang.github.io/software-engineering-401/#member-platform) aims for GitHub as the only member login. Access to a member’s repository would require a separate GitHub grant limited to that repository. A foundation worker could [create a Render service](https://api-docs.render.com/reference/create-service) and [manage Atlas database users](https://www.mongodb.com/docs/atlas/api/atlas-admin-api/). Keep administrative credentials in the worker. A trusted backend needs a separate database identity limited to its own data.

**Teaching lab.** Start with the [SE 401 reference prompt and offline test](../software-engineering-401/platform.md). Rehearse with a foundation-operated shift log, fictional notes and simulated provider responses. Let learners configure the sample. Interrupt creation after the simulated service appears, then retry. Check that only one service and one database allocation exist, a second owner cannot read the notes and no provider call or charge occurred.

**Independent member apps.** A member who controls the deployed code could read any database secret supplied to that code. Keeping the provider dashboard private alone cannot prevent this. If members must never receive database credentials, route data access through a foundation-operated API that checks project permissions on every request.

- [Render’s terms](https://render.com/terms) (July 10, 2026) limit the license to the account holder’s own use and exclude sublicensing. [Acceptable-use policy item 7](https://render.com/acceptable-use) (August 22, 2025) also restricts providing the service to third parties. Sponsoring the bill leaves that question open.
- [MongoDB Cloud terms §7(b)(iv)](https://www.mongodb.com/legal/terms-and-conditions/cloud) (October 29, 2026) prohibit resale and sublicensing. Ask whether storage behind a foundation API and direct access by member-controlled code receive different treatment.

Before offering independent deployments, document written coverage from each provider or verify a supported replacement under [issue #192](https://github.com/clarkhuang/clarkhuang.github.io/issues/192). Ask separately about sponsored prototypes, commercial operation and cost recovery. Record any partner agreement, account structure, isolation, suspension, export and deletion requirements. Budget both services at ordinary rates until eligibility and coverage for that use are documented.
