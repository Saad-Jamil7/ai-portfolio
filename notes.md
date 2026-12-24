1. What a token is:
 A token is the basic chunk of text (or multimodal input) a model reads and predicts—often a word, a subword piece, punctuation, or whitespace (roughly ~3/4 of an English word on average, though non-English or Roman Urdu text can use more tokens per word). Tokenizers split text into pieces and map each to an integer ID from the model's vocabulary.

2. What the context window is:
 The context window is the maximum total number of tokens (your system prompt + conversation history + retrieved docs/files + the model's output) the model can hold in working memory for a single request. Exceeding it causes truncation, errors, or degraded attention to earlier details.

3. What temperature does:
  Temperature scales the probability distribution over candidate next tokens before sampling—lower values favor the highest-probability tokens (more deterministic/consistent), while higher values flatten probabilities so rarer tokens get picked more often (more varied/creative). 

4. What hallucination is :
Hallucination is when an LLM generates fluent, confident-sounding claims that are unsupported by—or contradict—the provided context, retrieved facts, or verifiable reality. 

5. What the Hugging Face chapter explains that the Gemini API hides Hosted APIs like Gemini abstract away the lower-level mechanics behind a request/response interface.
 A Hugging Face–style LLM/tokenizers chapter exposes:
   * Exact subword tokenization boundaries, vocabulary/special tokens, and tokenizer–model mismatches (which silently corrupt outputs if mismatched).
   * Pre-tokenization/normalization and training-stage effects (pretraining vs. SFT/alignment).
   * Raw logits/probabilities and decoding internals (greedy, beam, top-k/top-p, hidden states), whereas some hosted models/endpoints restrict or ignore custom sampling overrides.

6. One limitation of LLMs a client should know about :
Even with big context windows, models aren't guaranteed to stay grounded or consistent on edge cases. Production apps still need citations, schema validation, fallbacks, and human escalation

7. One business use you could sell:
 Order-status & support triage automation for e-commerce sellers (e.g., classifying incoming English/Roman Urdu DMs or WhatsApp messages into order status / complaint / refund / other, looking up order state from a database/API, drafting a reply with strict JSON/Pydantic validation, and escalating refunds or edge cases to a human).

8. Pretraining vs. fine-tuning: 
Pretraining teaches a base model general language, facts, and reasoning by predicting the next token across massive amounts of raw text (expensive, done once). Fine-tuning adapts that base model on a smaller, curated dataset (like Q&A pairs, instructions, or domain examples) so it follows directions, adopts a specific format/tone, or handles a narrow task reliably.

9. Why the same prompt can give different answers:
 LLMs output probabilities over possible next tokens and sample from them rather than always picking the exact same word. Controls like `temperature` (higher = more randomness) and `top-p` intentionally vary the choices.

10. Why "answer only if sure" helps: Base LLMs are trained to keep predicting plausible text, so when they don't know an answer they often guess confidently rather than stop (hallucination). Explicitly instructing them to abstain or say "I don't know" gives them permission—and a clear target behavior—to refuse instead of inventing details. It reduces hallucinations, though it isn't a guarantee on its own (pairing it with retrieved sources/RAG makes it much more reliable).