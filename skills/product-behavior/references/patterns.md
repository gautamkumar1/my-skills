# Pattern guide

Use the closest behavior, not the entire list. Terms and numbers are optional. Write the checks for the actual product.

## Apps and websites

| Pattern | Simple meaning | Behavior and check |
|---|---|---|
| Perceived latency | How long a wait feels. | A results layout and loading state are shown while data loads. On a slow connection, the user sees a pending state and not a false "no results" message. Measure actual response time separately. |
| Optimistic UI | A reversible change is shown before the server confirms it. | A bookmark icon changes immediately. On a forced save error it returns to the old state and an error is shown; a successful bookmark remains after reload. |
| Graceful degradation | Part of the product can fail without blocking the main task. | If a map fails, an address and directions link are still shown. Disable the map request and check both remain usable. |
| Progressive disclosure | The basics are shown first; extra details are shown when requested. | Rarely used filters start in an expandable panel. Check that the main search and keyboard navigation work without opening it. Keep essential information visible. |
| Information scent | A label helps users predict what a click opens or does. | Use "Download receipt (PDF)" rather than "More". Check that the label accurately describes the file and action. |

## Games

| Pattern | Simple meaning | Behavior and check |
|---|---|---|
| Coyote time | A jump is accepted briefly after the character leaves an edge. | Try jumps just inside and just outside the chosen grace window. The first should be accepted and the second rejected. This is different from buffering a jump pressed before landing. |
| Hitstop | Movement pauses briefly when a hit lands. | Compare a confirmed hit to a miss. The hit gets the brief pause; the miss does not. Check that input still behaves as intended. |
| Impact frame | A brief image or pose makes a hit stand out. | A distinct pose appears on a hit and not on a miss. It can be shown without a pause; avoid harmful flashing and provide accessible effects options when appropriate. |

## Correctness and reliability

| Pattern | Simple meaning | Behavior and check |
|---|---|---|
| Liveness | Something that should happen eventually does, under stated conditions. | When workers and storage are available, an accepted export eventually finishes or reaches a visible failure after bounded retries. Check failure and recovery, not just the happy path; an explicit time limit is a separate promise. |
| Deadlock freedom | Tasks cannot stay blocked waiting on one another in a cycle. | When two operations need the same pair of records, use a consistent lock order where appropriate. Test concurrent updates; review all relevant lock paths before claiming the property, since a single test is not proof. |
| Linearizability | Each operation looks like it took effect at one instant between start and finish, and real-time order is respected. | For the operation being promised, a read started after a completed write must not see an older value unless an intervening write changed it. Include overlapping operations, and don't claim that this one check proves the whole property. Use a weaker promise when it fits. |
| Vacuously true | A rule about "all" items can pass because there are no items. It is a test-design trap when items should exist. | Seed two accepted exports. Verify both are present before checking their final states. Test the empty case separately. |

## Other useful behaviors

- **Empty state:** Distinguish "nothing exists yet" from "nothing matched" and from a loading or error state.
- **Undo:** Offer a safe way to reverse a change when appropriate. Check that both data and UI are restored.
- **Safe retries:** If a request is retried, it should not create duplicates. Test the same request twice, not just a single success.
- **Keyboard access:** Check focus order and whether the task can be completed without a mouse.
- **Confirmation:** Keep consequential actions pending until confirmed; give a specific failure state and a safe next step.
