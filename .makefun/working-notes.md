# Doomsday entry working notes

Brief: one deterministic UTF-8 prediction, concrete day plus funny reason, at most 120 characters. Scores are subjective editorial estimates, not official judging. Gate is 0/1; Joke, Fit, Invention and Tightness are each 1–5. Rank gate first, then the remaining criteria in that order.

| # | Mechanism | Candidate | Gate | Joke | Fit | Invention | Tightness |
|---|---|---|---:|---:|---:|---:|---:|
| 1 | Calendar / rent deadline | February 29, 2028: Earth ends when the landlord spots the extra day. Apparently we've owed back rent since 1582. | 1 | 4 | 5 | 4 | 4 |
| 2 | Subscription expiry | January 1, 2030: Earth's gravity subscription expires. The renewal email went to the moon's old address. | 1 | 3 | 4 | 3 | 4 |
| 3 | Everyday object fails | June 21, 2030: Earth ends when the sun's extension cord melts. Dad had the barbecue plugged into it too. | 1 | 4 | 4 | 4 | 4 |
| 4 | Bureaucratic inspection | April 15, 2030: Earth is repossessed. We listed the entire solar system as a home office. | 1 | 4 | 5 | 3 | 5 |
| 5 | Tech support | January 19, 2038: Earth ends when support reboots gravity. We are still number one in the queue. | 1 | 3 | 4 | 2 | 4 |
| 6 | Last consumable runs out | December 31, 2030: Earth ends when the last roll of cosmic tape runs out. The spare is an empty tube. | 1 | 3 | 3 | 4 | 4 |
| 7 | Endless meeting | January 2, 2030: Earth ends in the annual planning meeting. The sun says it has a hard stop. | 1 | 4 | 4 | 3 | 5 |
| 8 | Cosmic clerical error | December 31, 2029: Earth ends when the intern deletes last year's folder. We were all in it. | 1 | 4 | 4 | 3 | 5 |
| 9 | Procrastination | January 1, 2030: Earth ends when Dad finally fixes that dripping tap. It was holding the oceans in. | 1 | 4 | 4 | 4 | 4 |
| 10 | Holiday / recycling collection | April 22, 2030: Earth Day ends with Earth in the recycling truck. The driver said to flatten it first. | 1 | 5 | 5 | 5 | 5 |

Selected #10: Earth Day makes disposing of Earth perversely literal. A collection driver's familiar instruction supplies the dry punchline and physical destruction. The specific mundane detail is the flattening requirement, not merely recycling the planet.

Implementation: a constant string, assertions before output, os.makedirs with exist_ok=True, UTF-8 entry.txt with no newline, then print(). Standard library only. Preserve the existing MIT license. Add the supplied owner wallet. No README.

Revision completed: “the world ends on Earth Day” now states the apocalypse explicitly, and “The driver says” makes the instruction immediate. Added a carriage-return guard alongside the required assertion.

Final line (105 characters):

April 22, 2030: The world ends on Earth Day, in the recycling truck. The driver says to flatten it first.

Verification: three successful subprocess runs, including two repeated runs with a nested custom directory and one with MAKEFUN_OUTPUT_DIR unset. All produced identical UTF-8 bytes. Stdout was exactly file bytes plus print()'s single newline; entry.txt contained no CR or LF. Final size: 105 characters, 105 bytes, 20 whitespace-separated words. Verified owner wallet, existing MIT license and absence of README.md. Output retained at /output/entry.txt; temporary custom test directory removed automatically.
