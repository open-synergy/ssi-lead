# Create Lead

> **Module:** `ssi_lead_project`\
> **Extends:** ssi_lead — model `crm.lead`, action `01-create`\
> **Inline Actions:** `action_open_task` (Tasks)

## Additional Pre-Condition

- **Module:** `ssi_lead_project` is installed.
- **Data:** The project tasks to be linked to the lead exist. Optional.
- **Access:** User is in group _Project — User_ (or higher) to pick tasks.

## Additional Fields

The lead form gains a **Related Task(s)** tab, placed after the first tab. The fields
the user can change on it:

- **Need Task**: Marks that the lead needs tasks. Optional.
- **Tasks**: The project tasks linked to the lead. Optional.

The task counters, **Task Done** and the **Initial Timebox** and **Latest Timebox**
fields on the tab are computed from the linked tasks and are read-only.

## Modified Flow

- Anchor: after Flow step 5 (_Select the **Customer**_) and before step 11 (_Click
  **Save**_), open the **Related Task(s)** tab. Tick **Need Task** if the lead needs
  tasks, then click **Add a line** and select the tasks in the dialog. Both are
  optional; nothing has to be entered on this tab to create the lead.
- The tab button **Tasks** opens the list of the project tasks linked to the lead. Use
  it once the lead is saved.
