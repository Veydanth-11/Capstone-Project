# Verification log

AI output is checked against my own numbers before it is trusted. Final accountability for every statement is mine.

Replies checked: agent/baseline_run.md (ChatGPT free, no specification, no grounding pack) and agent/run_1.md (ChatGPT free, specification and grounding pack pasted first).

## 1. Claims from the guided reply

| # | Claim from the guided reply | Where checked | Value found | Verdict |
|---|---|---|---|---|
| 1 | Six districts are Safe | outputs/part_c_results.txt | stable_in_all_four_count = 6 | supported |
| 2 | Jainagar scores 1.9207 | outputs/part_c_top10.csv | rank 1 row: 1225, West Bengal, Jainagar, score 1.9207 | supported |
| 3 | The list covers 5 states | outputs/part_c_results.txt | top10_states_distinct = 5 | supported |
| 4 | Kerala has 4 places | outputs/part_c_top10.csv | Kerala rows: 1150, 1146, 1148, 1142 = 4 | supported |
| 5 | The rank 10 to 11 gap is 0.0953 | outputs/part_c_results.txt | rank_10_score = 0.8868, rank_11_score = 0.7915; 0.8868 - 0.7915 = 0.0953 | supported |

## 2. Defects found

1. Baseline reply: no usable answer. With no specification and no grounding pack, ChatGPT named no districts and gave no numbers. It asked which brand, product category and geography I meant, although my outputs rank 107 Tier-2 districts without any of those.
2. Guided reply: format rule broken. My specification asks for one sentence that answers the question, but the opening paragraph has two sentences.
3. Guided reply: one bullet does not follow the format rule. My specification asks for at most three bullets on why the Safe districts are safe and why the others are Borderline. The first two bullets under "Why these classifications?" do this. The third ("The base shortlist covers 5 states, but Kerala accounts for 4 of the 10 places") explains neither status.

I also tested the guided reply for wrong or invented numbers, for claims of cause, and for facts outside the grounding pack. I checked all ten scores, the ten states, the six Safe districts, the five states and the gap against my files, and found none. On cause, the reply says only "cause unknown".

## 3. Baseline versus guided

The grounding pack changed the reply from a request for more information, with no names or numbers, into a ranked table whose scores, states, Safe or Borderline labels, state count and cut-off gap all match my outputs. It did not remove every slip, because the reply still broke the one-sentence format rule, and it does not explain why a Borderline district drops out, since the pack only gives overlap counts. So the assistant can be trusted to repeat my numbers, but a person still has to check its wording and make the launch decision.
