# Create Lead

> **Module:** `ssi_lead_data_requirement`\
> **Extends:** ssi_lead — model `crm.lead`, action `01-create`\
> **Inline Actions:** `action_open_data_requirement` (Open Data Requirements)

## Additional Pre-Condition

- **Module:** `ssi_lead_data_requirement` is installed.

## Additional Fields

The lead form gains a **Data Requirements** tab, placed after the **Reminders** tab. Its
status fields are not filled in by the user:

- **Allowed Partner**: The commercial partner of the **Customer**. Read-only.
- **Data Requirement Status**: **Not Needed**, **In Progress** or **Done**, derived from
  the data requirements linked to the lead. Read-only.
- **Data Requirements**: The data requirements linked to the lead.

## Modified Flow

- Anchor: after Flow step 5 (_Select the **Customer**_) and before step 11 (_Click
  **Save**_), open the **Data Requirements** tab to see the **Allowed Partner** and
  **Data Requirement Status** fields and the list of linked data requirements. Nothing
  has to be entered on this tab to create the lead.
- Once the lead is saved, the tab button **Open Data Requirements** opens the list of
  the data requirements linked to the lead.
- The tab also shows the buttons **Create Data Requirements** and **Add Data
  Requirements**. They are not supported for a lead: a lead has no data requirement
  template and no contact field, so do not use them.

## Additional Post-Condition

- The **Data Requirement Status** field of a saved lead shows **Not Needed** while no
  data requirement is linked to it.
