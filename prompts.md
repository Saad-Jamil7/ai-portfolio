# Day 3: Classifying customer messages

## Results (25 test messages, English + Roman Urdu)
| Version | Accuracy | Notes |
|---|---|---|
| V1 minimal prompt | 10/25 (40%) | Understood messages but ignored my labels |
| V2 system instruction + fixed labels + strict format | 24/25 (96%) | |
| V3 V2 + few-shot examples | 25/25 (100%) | |

## Harder test
V2: 24/25    V3: 25/25
Misses and why: 
("Order 554 not here yet. If it doesn't come today I want my money back.", "order_status")
Why it missed:
V3 has the rule "if a message fits more than one category, choose the main intent", and V2 doesn't. V3 got it right and V2 didn't. That's evidence the rule helped, as a hypothesis, since it's one message
Prompt injection test: fooled it? yes / no
"No, both returned 'other'." Then add one caution: this was one test, and real attackers try many tricks, so I can't call the bot safe yet.

## Best prompt
You classify customer messages for an online clothing store.
Categories: order_status, complaint, refund, other.
Reply with ONLY the category name, nothing else.
The message is between <message> tags.
If a message fits more than one category, choose the main intent.
If you are unsure, reply: other

Examples:
<message>My package has not arrived yet</message> -> order_status
<message>Quality bohat kharab hai, mujhe sharam aa rahi hai ke maine yahan se kharida</message> -> complaint
<message>Please send my payment back</message> -> refund
<message>Do you sell shoes?</message> -> other

## What I learned
1. Fixed labels and output format mattered more than clever wording.
2. What changed between V1 and V2: V2 replaced V1's None system instruction and open-ended "Classify this customer message" prompt with SYS2, which locked the model to the four exact labels (order_status, complaint, refund, other), enforced "ONLY the category name, nothing else", and wrapped the input in <message> delimiters instead of letting V1 return verbose multi-field text that mapped to unknown
3. How much important is retrying call with timer.Using timer will not miss the prompt due to model as without timer it can miss.

## Problems I hit
- 429 (quota) and 503 (overload) errors: fixed with retries, caching and spacing out calls.