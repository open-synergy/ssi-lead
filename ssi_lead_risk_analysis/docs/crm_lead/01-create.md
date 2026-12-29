# Create Lead

> **Module:** `ssi_lead_risk_analysis`\
> **Extends:** ssi_lead — model `crm.lead`, action `01-create`

## Additional Pre-Condition

- **Module:** `ssi_lead_risk_analysis` is installed.
- **Data:** Optional. A risk analysis that is not cancelled exists for the company of
  the customer. It is only needed to select **# Risk Analysis**.

## Additional Fields

The lead form gains a **Risk Analysis** tab:

- **# Risk Analysis**: The risk analysis of the lead. Optional. The list only holds the
  risk analyses that are not cancelled and whose partner is the commercial partner of
  the **Customer**; it is empty while no **Customer** is selected.
- **State**: The state of the selected risk analysis. Read-only.
- **Risk Analysis Result**: The result of the selected risk analysis. Read-only; filled
  only once that risk analysis is **Done**.

## Modified Flow

- Anchor: after Flow step 5 (_Select the **Customer**_) and before step 11 (_Click
  **Save**_), open the **Risk Analysis** tab and select **# Risk Analysis**. Optional.
- Changing the **Customer** clears **# Risk Analysis**, so select the **Customer**
  first.

## Additional Post-Condition

- A saved lead with a **# Risk Analysis** shows the **State** of that risk analysis, and
  **Risk Analysis Result** once it is **Done**.
