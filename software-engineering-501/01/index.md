# Prove the model is local

Where did the request actually go?

[Video](/videos/se501-01.mp4) · [English captions](/videos/se501-01.vtt) · 1:53

## Practice

Give the offline engineer a human brief, a resource budget and a failure scenario. Ask for two architectures, trade-offs, a decision record and executable acceptance tests. Assign each personal responsibility one owner and one data source.

**Pass when** the design and tests are traceable to local inference, the model-off probe fails visibly and a travel alert still reaches the simulator while the model is offline.

## Transcript

### Follow one request

Imagine the internet goes down while your coding assistant is fixing a bug. Can it finish? In this first lab, we’ll prove where a single request went. Open a blank project. Give it one job. Write a function that converts the temperature from Celsius to Fahrenheit.

### Pick the route

In T three, select Open Code, then choose the provider you configured for the local Ollama server. Think of those as three separate decisions. The editor gives you a place to work. The agent operates the tools. The model generates a proposed answer.

### Leave a fingerprint

Add a unique marker to the prompt. Ask the agent to put that marker in a test name. Watch the local server log and compare timestamps. Now run the test. Zero degrees Celsius should give you thirty two degrees Fahrenheit. The marker helps trace the request. The assertion checks the code.

### Break the route

Here’s the test I care about most. In your isolated lab, stop the model server. Change the marker and run the request again. If you still get an answer, investigate. Did the agent use a cache? Was a second provider available? Even an automatic title generator can send text elsewhere.

### Make room for speech

Restart the endpoint. Add a short spoken request while the coding job runs. Measure the time from the end of your sentence to the first audible reply. If the delay grows, stop admitting batch jobs. A larger computer gives you more room, but it still needs a scheduling policy.

### Prove two claims

Save the provider settings without credentials, the model digest, the network observations and the test result. Repeat the experiment with the finished application. Building with local inference and operating with local inference are two different claims. By the end of this course, you should have evidence for both.

[Course](../) · [Next lesson](../02/)
