import llm_client
from llm_client import ask

# 1. Both providers work
print("Gemini:", ask("Say hello in 5 words.", provider="gemini",fallback="groq"))
print("Groq:  ", ask("Say hello in 5 words.", provider="groq"))

# 2. Simulate a flaky server: fails twice with 503, then works
class FakeError(Exception):
    code = 503

calls = {"n": 0}
def flaky(prompt, system, temperature):
    calls["n"] += 1
    if calls["n"] < 3:
        raise FakeError()
    return "worked after retries"

llm_client.PROVIDERS["flaky"] = flaky
print(ask("hi", provider="flaky"), "| attempts:", calls["n"])

# 3. Simulate a provider that is always down, with a fallback
def dead(prompt, system, temperature):
    raise FakeError()

llm_client.PROVIDERS["dead"] = dead
print(ask("Say hi in 3 words.", provider="dead", retries=2, fallback="groq"))