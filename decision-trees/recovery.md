# Can this service return?

[Safety checks, limits and authority](../docs/containment-decisions.md) · [Open graphic](./recovery.svg)

```mermaid
flowchart TD
    A{"Are backups, host or identity controls still suspect?"}
    A -->|Yes| D["Protect separate copies. Get specialist help now."]
    A -->|No| B{"Is the entry path closed and trusted access restored?"}
    B -->|Yes| E["Test an isolated restore. Confirm data and monitoring."]
    B -->|No| C{"Can the affected service stay offline safely?"}
    C -->|Yes| F["Keep it isolated. Fix the entry path and retest."]
    C -->|No| G["Activate a safe fallback with the service owner."]
```

1. **Are backups, host or identity controls still suspect?** If yes, protect separate copies. Get specialist help now. If no, continue.
2. **Is the entry path closed and trusted access restored?** If yes, test an isolated restore. Confirm data and monitoring. If no, continue.
3. **Can the affected service stay offline safely?** If yes, keep it isolated. Fix the entry path and retest. If no, activate a safe fallback with the service owner.

Record the decision and verify the result independently. For continuing loss, escalate and revise controls immediately. A successful isolated test still requires [recovery approval](../docs/recovery.md).
