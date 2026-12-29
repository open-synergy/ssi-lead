# Create Lead

> **Module:** `ssi_lead_promotion`\
> **Extends:** ssi_lead — model `crm.lead`, action `01-create`

## Additional Pre-Condition

- **Module:** `ssi_lead_promotion` is installed.
- **Data:** The promotion codes claimed by the lead exist and are in the _Open_ state.
  Optional.

## Additional Fields

The lead form gains one field, placed right after **Sales Team**:

- **Promotion Codes**: The valid promotion codes claimed on this lead. Only promotion
  codes in the _Open_ state can be picked. Optional. It is claim information only: it
  does not redeem the codes, does not create any promotion code usage, and does not
  deduct any amount.

## Modified Flow

- Anchor: after Flow step 5 (_Select the **Customer**_) and before step 6 (_Select the
  **Contractor**_), select the **Promotion Codes**. Optional; nothing has to be entered
  to create the lead.
