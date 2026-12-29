# Create Lead

> **Module:** `ssi_lead_operating_unit`\
> **Extends:** ssi_lead — model `crm.lead`, action `01-create`

## Additional Pre-Condition

- **Module:** `ssi_lead_operating_unit` is installed.
- **Access:** User is in group _Multiple Operating Unit_. Without it the **Operating
  Unit** field is not shown.

## Additional Fields

The lead form gains one field, placed in the header section next to **Company**:

- **Operating Unit**: The operating unit the lead belongs to. Optional. Defaults to the
  default operating unit of the user.

## Modified Flow

- Anchor: after Flow step 3 (_Click the **New** button_) and before step 11 (_Click
  **Save**_), check the **Operating Unit** field in the header section of the form and
  change it if the lead belongs to another operating unit.

## Modified — Record Visibility

- A user in the lead data ownership group _Operating Unit_ only sees the leads of the
  operating units assigned to that user (record rule). This is not a Flow step.
