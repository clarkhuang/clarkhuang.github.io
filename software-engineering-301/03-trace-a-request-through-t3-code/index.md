# Trace a request through T3 Code

Software Engineering 301 · Lesson 3 · [Video](https://clarkhuang.github.io/videos/se301-03-t3-code.mp4) · 2:09 · [Captions](https://clarkhuang.github.io/videos/se301-03-t3-code.vtt) · [Playbook](https://clarkhuang.github.io/software-engineering-301/index.md)

The HTML version of this page has a “Use this page with your AI” box at the top. Copy the prompt below into ChatGPT, Claude, Grok, or any other chat tool:

> Read https://clarkhuang.github.io/llms.txt and https://clarkhuang.github.io/software-engineering-301/03-trace-a-request-through-t3-code/index.md (plus https://clarkhuang.github.io/software-engineering-301/03-trace-a-request-through-t3-code/AGENTS.md). Summarize this page, then act as my guide to Clark Huang's site: list related lessons, answer my questions citing page URLs, and quiz me if I ask.

## The lesson

Follow a supervised request from Grok Bot through T3 Code to Codex. Check the reply on a phone and learn how to verify a local route.

## The rule

Before sharing project files, identify the host, provider, model and permissions. Test a fresh marker in a project-free thread. For local inference, verify the server log and test what happens when the server stops.

## Chapters

- [0:00] Trace a request through T3 Code
- [0:10] Three questions, three lessons
- [0:19] Choose the host first
- [0:33] Pick one route per thread
- [0:45] Give each run a marker
- [0:58] Reverse the direction
- [1:12] Verify both ends
- [1:26] Where does local inference fit?
- [1:39] Prove the local route
- [1:53] Replay it on the Studio

[Lesson 3 lab · Test T3 preview, native Chrome and session approvals](https://clarkhuang.github.io/software-engineering-301/computer-use/)

To connect T3 Code and other coding harnesses to a planned clarkbot.ai model API, see [Lesson 4 · Connect coding harnesses to clarkbot.ai](https://clarkhuang.github.io/software-engineering-301/04-connect-coding-harnesses-to-clarkbot/index.md#connect-a-coding-harness-to-clarkbotai). Planned, not live.

## Choose a coding agent


Suppose you want a second opinion on a failing test. T3 lets you open separate threads, choose a coding agent for each and compare replies in one window. Use a synthetic example until you know which service receives the prompt. A desktop window can still send work to a hosted model.

**Install and check.** On macOS, look in Applications first. If T3 is missing, use the [official desktop download](https://github.com/pingdotgg/t3code/releases) or, with approval and Homebrew installed, run `brew install --cask t3-code`. Open Settings → Providers and select the machine where the agent will run. Enable the provider or use Add provider. Check its CLI version and authentication there. A signed-in desktop app alone does not establish a CLI session. Complete any sign-in yourself. See the [T3 installation guide](https://github.com/pingdotgg/t3code/blob/main/docs/user/install.md).

### Who chooses the model?

| T3 provider | Destination | Test |
|---|---|---|
| Codex | OpenAI via ChatGPT | Passed |
| Claude Code | Anthropic | Passed |
| Grok Build | Grok 4.7 | Passed |
| OpenCode | llmster → local MLX | Planned |

**You choose the route.** Start without a project and open the model picker beside the message box. Select an enabled provider, then a model. Check both before submitting. In our test a new thread could retain the previous selection. T3 handed the request to the selected agent. We saw no evidence of T3 reading the task and choosing the cheapest, fastest or most private service.

**The agent handles the request.** Codex can use a ChatGPT subscription, Claude Code can use a Claude subscription, and Grok Build has its own account. If you choose Auto inside Grok Build, you delegate model choice to that provider. The picker alone cannot tell you which model answered. Use a named model for a reproducible comparison.

**A gateway adds a separate decision.** With OpenCode, the configured base URL determines where inference goes. A direct connection uses the selected local model ID. In the planned LiteLLM setup, a name such as `code-fast` maps to a model and endpoint you configure. Keep the local route free of hosted fallbacks. If it fails, surface the error and let the user decide whether to share anything with a commercial service.

### Test one route at a time

In a fresh No project thread, send `Use no tools, files or external context. Reply with only SE301-TEST-42`. Change the marker for each run. Check the assistant message, since the thread title can repeat the prompt. Record the provider, model, CLI version and exact match. This tests a round trip through the selected agent. It cannot independently attest to backend weights, coding ability or tool use.

**Tested December 12, 2026** on an M4 Pro MacBook Pro with 48 GB unified memory, macOS 26.7.3 and T3 Code Beta 0.1.6. Three separate threads returned the requested markers.

- **OpenAI** — Codex 0.177.3 with ChatGPT authentication, GPT-6.3-Astra returned `SE301-OAI-71`.
- **Anthropic** — Claude Code 2.1.346 with Claude authentication, Claude Opus 5.5 returned `SE301-CLA-82` after CLI sign-in.
- **Grok Build** — version 1.5.5 with Grok 4.7 selected explicitly returned `SE301-GB-93`.

### Grok Bot as an outside agent

Grok Bot → T3 over MCP → selected coding agent. Grok Bot can ask T3 to launch a thread. The provider chosen for that thread answers it. Grok Build is a separate provider in T3’s picker.

With the owner’s approval, open Settings → Sharing & access → Use in another app (MCP) → Grok Bot → Next → Copy message and open Grok Bot. Review the destination and the requested access. Let the owner complete sign-in. Use read-only access for discovery, then supervised access for a launch test. Keep pairing links private. An outside client can receive thread contents even when inference runs locally. See [T3’s outside-agent guide](https://github.com/pingdotgg/t3code/blob/main/docs/user/outside-agents.md).

**Verified December 12, 2026.** Ask Grok Bot to list providers through T3, then launch one supervised Codex thread with No project and the prompt `No tools or files. Reply only SE301-MCP-37`. Grok Bot returned `SE301-MCP-37`. The T3 thread showed the same assistant reply, GPT-6.3-Astra and Supervised permissions. Repeat with a fresh marker. This verifies the MCP path to Codex. It leaves the local model route untested.

### Connect an iPhone or Android phone

The phone controls the T3 environment on the Mac. The agent runs on that Mac, and the selected provider determines where inference happens. A local endpoint stays on the Mac’s loopback interface. Never enter the Mac’s loopback URL on the phone.

1. On the Mac, open Settings → Sharing & access. Sign in to T3 Connect and check that the tunnel is connected. Keep the Mac awake and T3 open. Closing the last desktop window can stop the server. For unattended use, follow the [remote access guide](https://github.com/pingdotgg/t3code/blob/main/docs/user/remote-access.md).
2. Install T3 Code from the [iOS App Store](https://apps.apple.com/us/app/t3-code-remote-claude-more/id6787819824) or [Google Play](https://play.google.com/store/apps/details?id=com.t3tools.t3code). The QR codes under Settings → About → Mobile app are download links. You can skip them if you already have the app.
3. Sign in on the phone with the same T3 Connect account. The Mac should appear automatically. If the host requires new-device approval, match the short code on a trusted device before approving. Check Settings → Environments if the Mac is missing. Leave LAN access and model ports unchanged.
4. On the Mac, check Sharing & access → T3 Connect devices. On the phone, select the correct Mac and open a known test thread. For a two-way check, start a supervised thread without a project, choose a known provider and request a fresh marker. Verify the same reply on both screens. Revoke lost devices from the host.
5. When adding a Studio, sign it into T3 Connect separately. Select the Studio explicitly and repeat the marker check. Confirm local requests in the Studio’s model server log before retiring the laptop route.

**Observed December 12, 2026.** Same-account sign-in registered an iPhone as trusted without scanning a pairing code. The tester confirmed that the Grok Bot–created “SE301 connectivity check” thread opened on the iPhone. Starting a task from the phone and pairing Android remain untested.

### Local route to test on the laptop and Studio

**Installation finding.** Adding OpenCode in T3 created an instance but left it unavailable because the CLI was missing. We later installed OpenCode 1.19.6 and llmster 0.1.5 in a temporary directory and verified the four-bit Qwen2.5-Coder-7B download. The server listened on loopback, but MLX could not access Metal in the restricted session. No local reply was verified. Use the steps below to test your own machine.

1. Finish Lesson 1 first. Record the actual loopback address, model ID and HTTP 200 with a nonempty reply. Stop there until the learner requests the agent test.
2. With approval, follow the [OpenCode installation instructions](https://opencode.ai/docs/) on the same machine. Check `opencode --version`. In T3 use Settings → Providers → Add provider → OpenCode. If necessary, set Binary path to the result of `command -v opencode`. The OpenCode Server URL field is for an OpenCode service. The model URL belongs in [OpenCode’s provider configuration](https://opencode.ai/docs/providers/).
3. Check the LM Studio provider against the confirmed loopback base URL, typically `http://127.0.0.1:1234/v1`. Match the model in the picker to the served ID. Stop if the local model is missing. Select OpenCode and that model in a new T3 thread. Send a fresh marker and correlate the reply with a matching request in the local server log. With only the test endpoint stopped, repeat once and require a visible failure. Restore the endpoint.
4. For the Studio, save the versions, model revision, alias mapping, short context setting and synthetic tests in a private configuration repository. Exclude credentials and session data. Run the same setup on the Studio with its own loopback address and fresh sign-ins. A laptop’s loopback still points to the laptop. Replay the checks before changing the model behind `code-fast`.


## Transcript

**0:00** A task starts in Grok Bot. A few seconds later, you can read the answer on your phone. Which model actually answered? Let's trace a real request through T3 Code.

**0:10** Lesson one tests a local model directly. Lesson two gives goose a recipe it can run again. Here, we'll choose an agent, then check where the reply came from.

**0:19** Sign into T3 Connect on your Mac and phone with the same account. Keep the Mac awake and T3 open. Check the environment name on your phone. When you add a Studio, that name tells you which computer will run the agent.

**0:33** In a new thread, open the model picker. Choose the provider first, then a named model. For this comparison, skip Auto. It leaves the model choice to the provider, which makes the run harder to repeat.

**0:45** Ask each agent to reply with a different short code. Keep files and tools out of the test. All three returned their own code. Check the assistant's message. A thread title can simply echo your prompt.

**0:58** Grok Build was a choice inside T3. Grok Bot worked from outside it. On the Mac, open Sharing and access. Choose Use in another app, then Grok Bot. Review the permissions before connecting.

**1:12** We asked Grok Bot to start a supervised Codex thread with no project. We gave it a unique marker. We found the same marker in both apps. T3 showed the model and supervised mode. The tester opened that thread on an iPhone.

**1:26** Adding OpenCode in T3 left its entry unavailable. The command line tool was missing. Once installed, point the OpenCode model provider at the Mac's loopback endpoint. Keep hosted fallbacks off.

**1:39** Send a fresh marker. Match the request to the local server log. Then stop just the test server and try again. Expect a visible error. If you get another answer, investigate the route before trusting it with private work. Restart the server.

**1:53** On the Studio, repeat the same small test before trying a larger model. Remember, loopback points to the machine running the agent. Your assignment is to trace one request. Record the host, agent, model, permissions, and the evidence for your result.

## Lesson navigation

- Previous: [Lesson 2: Run goose on a MacBook Pro, then scale it to a Mac Studio](https://clarkhuang.github.io/software-engineering-301/02-goose-from-macbook-pro-to-mac-studio/index.md)
- Next: [Lesson 4: Connect coding harnesses to clarkbot.ai](https://clarkhuang.github.io/software-engineering-301/04-connect-coding-harnesses-to-clarkbot/index.md)
