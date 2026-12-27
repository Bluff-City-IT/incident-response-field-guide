# Should we restrict this identity?

[Safety checks, limits and authority](../docs/containment-decisions.md) · [Open graphic](./identity.svg)

```mermaid
flowchart TD
    A{"Is the only clean administrator at risk?"}
    A -->|Yes| D["Engage recovery support now. Block active harm upstream."]
    A -->|No| B{"Is this account or an app being misused?"}
    B -->|Yes| E["Block the principal and revoke affected sessions."]
    B -->|No| C{"Is credential exposure credible?"}
    C -->|Yes| F["Coordinate rotation and check app grants and devices."]
    C -->|No| G["Confirm the activity independently. Review at a set time."]
```

1. **Is the only clean administrator at risk?** If yes, engage recovery support now. Block active harm upstream. If no, continue.
2. **Is this account or an app being misused?** If yes, block the principal and revoke affected sessions. If no, continue.
3. **Is credential exposure credible?** If yes, coordinate rotation and check app grants and devices. If no, confirm the activity independently. Review at a set time.

Record the decision and verify the result independently. For continuing loss, escalate and revise controls immediately. A successful isolated test still requires [recovery approval](../docs/recovery.md).
