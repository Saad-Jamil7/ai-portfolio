import os, time, random
from dotenv import load_dotenv
from google import genai
from google.genai import types
from groq import Groq

load_dotenv()

GEMINI_MODEL = "gemini-3.1-flash-lite"
GROQ_MODEL = "openai/gpt-oss-20b"

_gemini = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY"),
    http_options=types.HttpOptions(timeout=30_000),   # milliseconds
)
_groq = Groq(api_key=os.getenv("GROQ_API_KEY"), timeout=30.0, max_retries=0)

RETRYABLE = {429, 500, 502, 503, 504}


def _status_code(e):
    """Pull an HTTP status code out of different libraries' errors."""
    for attr in ("code", "status_code"):
        v = getattr(e, attr, None)
        if isinstance(v, int):
            return v
    return None


def _call_gemini(prompt, system, temperature):
    r = _gemini.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=temperature, system_instruction=system
        ),
    )
    return r.text.strip()


def _call_groq(prompt, system, temperature):
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})
    r = _groq.chat.completions.create(
        model=GROQ_MODEL, messages=messages, temperature=temperature
    )
    return r.choices[0].message.content.strip()


PROVIDERS = {"gemini": _call_gemini, "groq": _call_groq}


def _is_timeout(e):
    name = type(e).__name__.lower()
    text = str(e).lower()
    return "timeout" in name or "timed out" in text or "timeout" in text


def ask(prompt, system=None, provider="gemini", temperature=0,
        retries=4, fallback=None):
    fn = PROVIDERS[provider]
    for attempt in range(retries):
        try:
            return fn(prompt, system, temperature)
        except Exception as e:
            code = _status_code(e)
            timeout = _is_timeout(e)
            if code not in RETRYABLE and not timeout:
                raise  # bad key, bad model name, bug in my code: don't retry
            wait = min(60, 2 ** attempt * 2) + random.uniform(0, 1)
            print(f"[{provider}] {code or 'timeout'} ({type(e).__name__}), "
                  f"retry {attempt + 1}/{retries} in {wait:.0f}s")
            time.sleep(wait)
    if fallback and fallback != provider:
        print(f"[{provider}] gave up, falling back to {fallback}")
        return ask(prompt, system, provider=fallback,
                   temperature=temperature, retries=2)
    raise RuntimeError(f"{provider} failed after {retries} attempts")