# Production workflow

Peter talks to the Director. Specialists work only on the stage that is ready, using approved shared files.

```mermaid
flowchart TD
    D[Director: request, state and continuity] --> I[Story Agent: real accounts and factual timeline]
    I --> O[Story Agent: novel-outline]
    O --> G1{Gate 1: Peter approves outline}
    G1 --> V[Visual Agent: novel-characters and character-refs]
    G1 --> A[Visual Agent: novel-art locations and props]
    G1 --> R[Story Agent: refine approved story]
    V --> G2{Gate 2: Peter approves character interpretation}
    A --> S[Story Agent: novel-script]
    R --> S
    G2 --> S
    S --> G3{Gate 3: Peter approves screenplay}
    G3 --> B[Storyboard Agent: novel-storyboard]
    B --> G4{Gate 4: Peter approves storyboard}
    G4 --> H[Storyboard Agent: manual LTX handoff files]
    H --> C[Director: approval, truth and continuity check]
    C --> L[Peter: copy and adapt in LTX Studio]
```

Arrows express prerequisites, not permission to auto-run the next stage. The Director handles changes and maintains state throughout. A rejected draft returns to its responsible role; a changed story beat returns to Story and Director, not a silent storyboard rewrite.

Sequence: source intake, outline review, character interpretation review, screenplay review, storyboard review, handoff. Peter approves the exact versions at all four gates; explicit scoped waivers are recorded. Changes that invalidate an approval stop dependent work until reviewed again.

Optional parallelism begins only after Gate 1: character and location/art assignments may run independently with separate file ownership. Stable-outline story refinement may run beside one visual assignment if it does not alter shared assumptions. At most two specialists run at once; usually one is sufficient. The three branches above need not run together.

Work episode-by-episode and stage-by-stage. An approved shared character bible can be reused until it changes. Director resolves source conflicts and checks outputs instead of repeating the specialists' work.

The skills provide production methods and optional local validators. Our compatibility notes adapt their fiction/generation assumptions without modifying them. Human-readable Markdown and CSV are the final delivery format; actual images and videos are made manually in LTX Studio.
