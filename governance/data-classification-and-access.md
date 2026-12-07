# Data Classification and Access Model

## Classification

| Field category | Example | Classification | Handling |
|---|---|---|---|
| Direct identity | Name, email, phone | Restricted | Excluded from this synthetic dataset; tokenise/mask in real sources |
| Account reference | Account number | Restricted | Tokenise; tightly scoped access |
| Customer token | `CUS-T-001` | Confidential | Pseudonymous; still potentially linkable |
| Transaction amount | Amount/currency | Confidential | Least-privilege access and audit |
| Merchant and channel | Merchant ID/channel | Internal | Governed analytical use |
| Aggregates | Daily counts and values | Internal | Re-identification review for small groups |

## Controls

- Use managed identities for Azure service-to-service access.
- Store Event Hubs and storage credentials in Key Vault; never commit secrets.
- Grant catalog, schema, volume and table privileges to groups, not individuals where practical.
- Separate engineering, data steward, analyst and auditor roles.
- Apply dynamic masking or secure views to restricted columns in production.
- Enable audit logs and retain access events according to approved policy.
- Define retention and deletion policies for raw, curated and quarantine data.
- Treat pseudonymised data as sensitive; it is not automatically anonymous.

This is a design checklist, not a claim that controls have been configured in a live environment.
