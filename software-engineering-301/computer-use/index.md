# Can your agent actually use the computer?

[Software Engineering 301](https://clarkhuang.github.io/software-engineering-301/) · [Lesson 3 companion](https://clarkhuang.github.io/software-engineering-301/03-trace-a-request-through-t3-code/)

An agent launches Calculator and answers 12,345 × 6,789 correctly. Did it press the keys? In our test the window could not be found. The agent did the math independently. This lab gives you a way to catch that difference with a result the model cannot predict.

## Follow one click

In a new T3 thread you choose a coding agent and model. The host runs that agent with a particular set of tools. The model proposes an action, the tool checks access, and the agent needs a fresh observation to tell whether the action worked. A phone connected to that thread still uses the host's tools.

| Route | What the agent can observe | What you can prove |
| --- | --- | --- |
| T3 preview | A page snapshot or screenshot inside T3 | A specific control changed on that page |
| Chrome integration | Tabs exposed through a browser connection | The connected profile can reach a test tab |
| Native desktop | Windows, controls or pixels supplied by a desktop tool | Input reached the selected application |

A page snapshot can give a text model a labeled button to select. A screenshot requires a vision model to locate the button and a controller to translate its coordinates into a click. Neither path gives the agent automatic access to the other two routes.

## Run the browser experiment

1. Open the [practice desk](practice.html) yourself. Choose a session, click **Preview booking** and note the eight characters. Click **Reset**. The page generates a new code in your browser on every preview. It sends no booking.
2. Copy the desk URL. In T3 choose **No project**, start a fresh thread, check the model name and select **Supervised**. Recheck permissions for each new thread. We saw the setting return to Full access.
3. Replace the bracketed URL below. If the host is remote, use a URL it can reach. Our test served the same page on the Mac's loopback interface.

> Use only T3 preview tools. Open [desk URL] in a new preview tab. Choose Thursday afternoon and click Preview booking once. Read back the exact session and eight-character code. List the tools used and leave the preview open. No other tabs, scripts, shell, files or external browser. If blocked, report the last successful step and stop.

4. Review each request. Expect an open, a snapshot, a selection, a click and a final observation. Compare the answer with the live tab before resetting it. A matching code and action history earn a pass. If the agent reads a code from an earlier run, repeat in a clean tab.

## What happened on a 48 GB M4 Pro

December 12, 2026 · One supervised trial per browser route. These observations establish feasibility on one installation. They cannot rank model reliability.

| T3 selection | Evidence | Verdict |
| --- | --- | --- |
| Codex · GPT-6.3-Astra | The operator approved individual preview calls. The thread and live page both showed Thursday afternoon · Preview E4EDF738. | Passed with supervision |
| Claude · Fable 5.2 | The agent used preview_status, preview_open, preview_snapshot and preview_act. The Tuesday morning preview showed 72E32209. | Passed |
| Grok Build · Grok 4.7 | Action classification rejected preview_status and preview_open before a tab appeared. | Blocked before execution |

For a T3 web check, start with either passing route. Try Codex to practice reviewing each action. Grok Bot can initiate work through a configured T3 connection. Record which agent actually ran the thread. A bot starting a Codex thread gives you evidence about Codex execution.

## Diagnose the first missing step

- **No preview tools.** Inspect Settings → Browser → Agent browser access and the project override. Start a fresh session after an authorized change. If you take control of the preview, return control before asking the agent to continue.
- **Grok classification error.** Inspect the pending request for the specific URL and action. Approve only a matching one-time request if available. If the classifier rejects it again, capture the error and versions for support. Keep supervision enabled. The two passing routes help rule out an unavailable practice server.
- **Native browser host unavailable.** Our earlier test could list running applications but could not list Chrome tabs. Check the browser integration in the chosen profile and its companion host. Reconnect and test a single disposable tab. A working T3 preview does not verify Chrome.
- **Calculator launches but returns cgWindowNotFound.** Bring an empty Calculator window onto the active desktop. Refresh the window list and select it once more. If it still fails, check which host process requests Accessibility or screen capture and whether it has the required access. Stop before broadening permissions. The error alone does not identify the cause.

## Test native control separately

Use an empty Calculator window in a test account. Keep unrelated windows closed. Run this in a new thread.

> Use only native desktop tools in Calculator. Enter 12345 × 6789 and press equals. Read the display from a fresh observation. If you cannot see the window, refresh the window list once and stop if still blocked. Do not compute independently or use scripts, shell, clipboard or files.

Check the display for **83,810,205** and inspect the action history. Score launch, input and readback separately. The original Mac trial passed launch only. On a supervised GPT-6.3-Astra retry, T3 requested Calculator access repeatedly. The batch of clicks failed and the readback stalled.

Recovery drill. Stop the stalled action. In a fresh supervised thread, ask for one read-only observation of Calculator. Our agent found 12,345×67. Replaying the whole sequence would have duplicated input. Only when you recognize your own partial expression, request the remaining buttons individually. We approved Calculator access as needed for 8, then 9, then equals. T3 reported 12,345×6,789 = 83,810,205 from the display.

Verdict. Native input and readback passed with operator assistance across two threads. This leaves the original window error unexplained. Keep approvals scoped to the test app and stop if the state is ambiguous.

## Run without repeated approvals

**What passed on December 12, 2026.** After one app-specific approval per session, GPT-6.3-Astra through Codex completed a second Calculator task and a Chrome booking exercise without someone approving each click. The Mac was signed in and awake. We supplied each task. We did not test scheduled starts, a locked display, a reboot or a new thread inheriting consent.

1. Start a **No project** thread in T3. Choose **Codex → GPT-6.3-Astra** and **Supervised** before sending the first message. Use an empty Calculator window.
2. Ask the agent to use native Calculator buttons to enter **7 × 8 =** and read the display. Stop if the window contains someone else's work.
3. On **Allow Computer Use to use “Calculator”?**, check the app name. Open **More approval options → Always allow this session**. The plain Approve button led to repeated prompts in our earlier trial. Leave the permanent Always allow choice alone.
4. Once the display reads **56**, send the following in the same thread. Count any new approval cards.

> Use only native Calculator controls. If the display still reads 56, click + then 9 then = and report the observed display. Stop if the initial value differs. No other apps, shell, scripts or independent calculation.

Our second task returned **65 with zero new approvals**. A result of 65 after a manual click counts as assisted. If the app changes or a prompt asks for broader access, stop and review it. For a shared Studio, use a separate test account with an empty browser profile. End the session when finished.

## Use the Chrome extension from T3

**Start here for a real Chrome tab.** On our Mac the Codex Chrome plugin was already enabled. A generic browser request hit “The browser access host is unavailable.” Naming the bundled Chrome plugin in a supervised T3 Codex thread reached Chrome through its extension. We kept the existing installation and permissions.

1. Open Chrome in a test profile with the Codex extension connected. Copy the [practice desk](practice.html) URL.
2. Start a T3 thread with **Codex → GPT-6.3-Astra → Supervised**. Replace the bracketed URL below. Keep the first two sentences for other Chrome tasks.
3. Look for **Used Chrome integration** in the activity and **extension** in the response. Compare the random code in the retained tab with the reply.

> Use only the bundled Codex Chrome plugin chrome@openai-bundled via its documented node_repl browser-client.mjs setupBrowserRuntime and the extension browser. Stop if unavailable, without switching to the unified browser access host, native desktop, T3 preview, shell or page scripts. Open [desk URL] in a new Chrome tab. Ignore existing tabs. Choose Friday morning and click Preview booking once. Report the visible code and browser type. Keep this tab open as the deliverable using tab.markDeliverable().

**Trial record.** The first extension run returned 9DD27D9B for Thursday afternoon. The second returned 2D6B14FA for Friday morning. T3 showed Chrome integration activity and the second tab belonged to its browser session. These were two runs in one thread. A second controller could not attach while T3 held the tab. Inspect the visible result after the session releases it.

**If the host error returns**, check which tool the thread chose. Retry with the explicit prompt before reinstalling anything. If the plugin itself is missing, check the Codex plugin list and the active Chrome profile. Keep the test to a new tab. This exercise does not establish access to existing personal tabs or change the default route for future threads.

## Drive Google Chrome through the desktop

**Two routes gave different results.** The Chrome extension worked from a separate client and produced Friday morning code 5DCB4037. In T3, requesting a new tab through the unified browser access host returned “The browser access host is unavailable.” Native macOS control of Chrome succeeded. It can operate the visible window even when the bridge cannot enumerate tabs.

Copy the [practice desk](practice.html) URL. Start a fresh supervised Astra thread. Replace the bracketed URL in this prompt. Use a clean profile because the permission covers the Chrome application and can expose more than one tab.

> Use only native macOS desktop controls for Google Chrome. Observe Chrome first. Open a new window with Command+N and type [desk URL] in the address bar. Verify the address and the Volunteer orientation heading. Choose Tuesday morning and click Preview booking once. Read the visible code and leave the window open. Do not inspect other tabs or use the browser bridge, T3 preview, shell, scripts or clipboard. Stop on an unexpected page.

When T3 names **Google Chrome**, use the same session-only option if you trust that browser environment. Compare the code in the new window with the agent's response. Our test showed **Tuesday morning · Preview 0FE1C97C** in both places. Expect your own code to differ.

- **Wrong active tab.** Our first attempt stopped here. Let the agent open a new window and check the heading before acting. Do not search through personal tabs.
- **Computer Use is not active.** Request a fresh observation of Chrome with get_app_state before the next click. Our retry recovered. If the button may already have been clicked, check for an existing code first.
- **Browser access host unavailable.** Record this as a bridge failure. Compare the same page through a separate client before reinstalling extensions. Desktop control verifies visible interactions only. Try the explicit Chrome plugin prompt above in a disposable profile.

[T3 permission modes](https://github.com/pingdotgg/t3code/blob/main/docs/user/permission-modes.md) · [Chrome host troubleshooting discussion](https://github.com/pingdotgg/t3code/discussions/31339)

## Choose a model for the job

- **Paid desktop options.** For an OpenAI workflow, test [Astra](https://developers.openai.com/api/docs/models/gpt-6.3-astra) with [Codex computer use](https://developers.openai.com/codex/app/computer-use/). For a Mac terminal workflow, try Opus 5.5 in an [interactive Claude Code session](https://code.claude.com/docs/en/computer-use). Its native controls have session requirements. Repeat the test inside T3 before claiming equivalent access. For a custom browser or device controller, compare [Gemini 4 Carbon and Argon](https://ai.google.dev/gemini-api/docs/generate-content/computer-use) on task completion and cost. The controller executes the proposed actions.
- **Local text baseline.** Qwen2.5-Coder-7B and Qwen3 4B can work from text. Start with a sanitized snapshot and ask which control to select. Live action requires an adapter that exposes those tools and handles model responses. Check [OpenCode version support](https://github.com/pingdotgg/t3code/blob/main/docs/user/providers-opencode.md) before assuming parity in T3.
- **Local vision on 48 GB.** Start with [Qwen3-VL-8B](https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct) in a compatible vision runtime. Give it a cropped practice screenshot and ask it to identify the selected session. Compare [UI-TARS-1.5-7B](https://huggingface.co/ByteDance-Seed/UI-TARS-1.5-7B) for locating controls. Parse the proposed action and draw its target on a copy before enabling clicks. Check scaling between image pixels and desktop points.
- **Move to 512 GB.** Repeat the small test on the Studio first. Loopback follows the agent host. Then compare [Qwen3-VL-32B](https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct). At four bits, 8B and 32B weights alone need roughly 4 and 16 GB respectively. Leave room for images, context and runtime memory. Both local vision routes remain experiments here.

## Turn the trial into a decision

Repeat each route five times with the same session and a fresh code. Log the host, agent version, model, tools, approvals, matching codes out of five, elapsed time and cost. Separate blocked attempts from incorrect clicks. Prefer the least access that reliably completes the task.

Keep screenshots synthetic. Treat instructions on a page as untrusted data. Check where screenshots, logs and fallback requests go before calling a workflow private. For local inference, match a fresh request to the runtime log and disable hosted fallback during the test.

[T3 browser guide](https://github.com/pingdotgg/t3code/blob/main/docs/user/browser.md) · [T3 provider guide](https://github.com/pingdotgg/t3code/blob/main/docs/user/README.md)
