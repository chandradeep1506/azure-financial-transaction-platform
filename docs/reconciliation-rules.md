# Reconciliation Rules

## Matching key

The sample implementation matches by `settlement_reference` and `currency`. Real systems may need acquirer, merchant, batch, transaction lifecycle, fee and FX dimensions.

## Outcomes

- `MATCHED`: internal capture and settlement total agree, one settlement record.
- `MISSING_SETTLEMENT`: internal capture has no settlement record.
- `AMOUNT_MISMATCH`: both sides exist but amounts differ.
- `DUPLICATE_SETTLEMENT`: multiple settlement IDs resolve to one reference/currency.
- `SETTLEMENT_WITHOUT_TRANSACTION`: settlement exists without a corresponding internal capture.

## Important accounting caveat

A settlement amount may be net of fees, reserves, chargebacks or FX. The sample compares gross amounts only to demonstrate matching mechanics. Production matching must model gross/net amounts and fee components explicitly.
