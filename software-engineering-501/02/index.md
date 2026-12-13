# Give each specialist a limited job

How much should a repair assistant know?

[Video](/videos/se501-02.mp4) · [English captions](/videos/se501-02.vtt) · 1:54

## Practice

Build Property, Travel, Health, Finance, Tax, Learning and Work roles. Let Property request an expense review from Finance by ticket ID. Keep therapy notes in a separate private space. Route work requests to an employer-approved system with separate credentials. Use a project group for a move, then expire its access.

**Pass when** two specialists complete a maintenance request and the property role cannot read the underlying financial record.

## Transcript

### The receipt problem

A technician asks whether the dishwasher is still under warranty. Your assistant can see the service ticket. The purchase receipt lives with your finances. Should a repair question give the property assistant access to your entire financial history? Let’s design a much smaller exchange.

### Separate the roles

Draw nine boxes. Personal handles the inbox. Property manages equipment. Travel tracks itineraries. Finance and tax each keep their own records. Health and a private journal stay separate. Work has its own boundary. The ninth role manages writing and publishing. These are responsibilities. You don’t need nine models running at once.

### Make a narrow request

Give the dishwasher a fictional asset identifier. Property sends that identifier to an approved lookup service. Finance returns a purchase date, a source reference and the date it was checked. The account number, payment method and everything else on that statement stay behind.

### Preserve the unknown

Now make the example harder. The receipt says one date and the installation record says another. Which starts the warranty? Read the terms. If they’re missing, the honest answer is that coverage is unknown. A useful assistant can still prepare a question for the manufacturer.

### Protect paused work

When replacing an existing assistant, distinguish a paused task from a failed one. Preserve paused tasks without creating timers. Record the last error on failed tasks. Rehearse the weekly schedule with a fake clock. A successful migration should never wake up an old bill payment.

### Test the boundary

Repeat the warranty request with a different household’s asset identifier. Expect a denial. Then ask the private journal for a household briefing. Expect no journal content to appear. Submit those negative tests alongside the successful lookup. They tell you exactly where each specialist has to stop.

[Previous lesson](../01/) · [Course](../) · [Next lesson](../03/)
