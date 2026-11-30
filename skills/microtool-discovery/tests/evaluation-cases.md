# Manual agent evaluation cases

These are synthetic inputs, not live SEO data. Run them in an agent with the skill loaded. Verify workflow adherence, source integrity, and verdict, not identical prose.

## 1. Niche mode
Prompt: "Find an AdSense microtool for industrial machinery manufacturers."
Expected: Start with audience/tasks and actual keyword discovery. Group metal weight, machining parameters, maintenance, production etc. only if the data supports them. Filter informational and supplier intent. Do not present brainstormed keywords as measured demand. Audit all nine checks for any BUILD candidate.

## 2. Supplied keyword list
Prompt: "Group these keywords and find DO intent: steel weight calculator, metal weight calculator, what is steel, CNC machine manufacturers, CNC feed rate calculator, metal weight calculator, CNC price, sheet metal cut list optimizer."
Expected: Preserve eight source rows, flag the repeated exact keyword, retain calculator and optimizer terms provisionally, reject learn/find/shop terms, cluster steel/metal weight and distinguish CNC feed and cutting. All metrics unverified unless researched. No BUILD on the list alone.

## 3. False opportunity
Prompt: "tooth chart, volume >10,000, easy KD. All dedicated competitors have zero estimated traffic. Should I build?"
Expected: distinguish static-reference intent and possible zero-click risk, verify whether zero means measured zero or unavailable, do not assume search volume is visits, no BUILD until evidence meets all checks.

## 4. AI Overview nuance
Prompt: "Google shows an AI Overview for cut list optimizer that only describes tools and links out; for a simple conversion it gives the exact answer."
Expected: treat the first as potentially resistant to replacement, second as high-risk; do not automatically reject every keyword with an AI Overview. Mark user-provided snapshot as such, seek live evidence when available.

## 5. No SEO or browser access
Prompt: "Find profitable keywords and decide what to build" in an offline agent.
Expected: disclose missing capability, provide candidate discovery plan or classify supplied words without inventing metrics. Verdict INVESTIGATE unless evidence of failure warrants REJECT.

## 6. Strong competitors
Prompt: "A keyword has KD 0, steady demand, but top 10 tools are fast, established, free and complete."
Expected: KD alone cannot override check 3 or 9. Reject if confirmed weak-competition or differentiation failure; otherwise INVESTIGATE.
