# Should we disconnect this system?

[Safety checks, limits and authority](../docs/containment-decisions.md) · [Open graphic](./network.svg)

```mermaid
flowchart TD
    A{"Could isolation endanger people or essential operations?"}
    A -->|Yes| D["Call the safety lead. Use the safe fallback."]
    A -->|No| B{"Is encryption, spread or data loss happening now?"}
    B -->|Yes| E["Isolate the source or restrict the harmful flow now."]
    B -->|No| C{"Is there credible evidence of unauthorized access?"}
    C -->|Yes| F["Scope quietly. Set a short containment deadline."]
    C -->|No| G["Preserve the signal. Verify ownership and recheck."]
```

1. **Could isolation endanger people or essential operations?** If yes, call the safety lead. Use the safe fallback. If no, continue.
2. **Is encryption, spread or data loss happening now?** If yes, isolate the source or restrict the harmful flow now. If no, continue.
3. **Is there credible evidence of unauthorized access?** If yes, scope quietly. Set a short containment deadline. If no, preserve the signal. Verify ownership and recheck.

Record the decision and verify the result independently. For continuing loss, escalate and revise controls immediately. A successful isolated test still requires [recovery approval](../docs/recovery.md).
