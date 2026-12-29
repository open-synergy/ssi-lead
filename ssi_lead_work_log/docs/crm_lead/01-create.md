# Create Lead

> **Module:** `ssi_lead_work_log`\
> **Extends:** ssi_lead — model `crm.lead`, action `01-create`

## Additional Pre-Condition

- **Module:** `ssi_lead_work_log` is installed.
- **Access:** User is in group _Work log — User_ to add work log lines.
- **Config:** The allowed **Analytic Account** list is configured on the **Document
  Type** of `crm.lead`. Only needed to add work log lines.
- **Data:** The user has an employee record and a timesheet in **On Progress** status
  that covers the date to be logged. Only needed to add work log lines.

## Additional Fields

The lead form gains a **Work Log** tab. The fields the user can change on it:

- **Estimation**: The estimated work duration of the lead. Optional.
- **Work Log Analytic Account**: The analytic account of the lead work log. Optional.
- **Work Logs**: The work performed on the lead. Optional.

The **Total**, **Remaining** and **Excess** durations on the tab are computed from the
work log lines and are read-only.

## Modified Flow

- Anchor: after Flow step 5 (_Select the **Customer**_) and before step 11 (_Click
  **Save**_), open the **Work Log** tab. Type the **Estimation** and select the **Work
  Log Analytic Account** if they are known, then click **Add a line** for each work
  already performed and fill in the dialog. All of it is optional; nothing has to be
  entered on this tab to create the lead.
  - **Description** _(required)_: Short description of the work performed.
  - **Date** _(required)_: Defaults to today.
  - **Analytic Account** _(required)_: One of the allowed analytic accounts.
  - **Duration** _(required)_: Hours spent.
  - **Tags**: Work log tags. Optional.
