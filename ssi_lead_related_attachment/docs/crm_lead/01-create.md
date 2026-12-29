# Create Lead

> **Module:** `ssi_lead_related_attachment`\
> **Extends:** ssi_lead — model `crm.lead`, action `01-create`\
> **Inline Actions:** `action_reload_rel_attachment_template` (Template),
> `action_reload_rel_attachment_detail` (Attachments)

## Additional Pre-Condition

- **Module:** `ssi_lead_related_attachment` is installed.
- **Config:** Optional. A related attachment template for `crm.lead` that lists the
  required documents exists. Without it, the lead needs no related attachment.

## Additional Fields

The lead form gains a **Related Attachment** tab:

- **Template**: The related attachment template that lists the documents required for
  the lead. Optional; if it is left empty, the first template whose condition matches
  the lead is used on save.
- **All**, **Verified**, **Unverified**: The number of related attachments of the lead.
  Read-only.
- **State**: **Not Needed**, **In Progress** or **Done**, derived from the related
  attachments of the lead. Read-only.
- **Related Attachments**: One line per document required by the template. Read-only:
  lines cannot be added by hand.

## Modified Flow

- Anchor: after Flow step 4 (_Type a title in **Opportunity**_) and before step 11
  (_Click **Save**_), open the **Related Attachment** tab and select the **Template**.
  Optional.
- After step 11, the **Template** button on the tab sets **Template** to the first
  template whose condition matches the lead and rebuilds the document lines. Saving a
  new lead without a template already does this once, and the template can also be
  selected by hand. The button replaces a template selected by hand, and clears
  **Template** and the lines when no template matches. Skipping it keeps the current
  template.
- After step 11, the **Attachments** button on the tab rebuilds the document lines from
  the selected **Template**. Saving a new lead already does this once, and there is no
  way to add a line by hand. Skip it and the lines stay as they are, so they do not
  follow a **Template** changed after the lead was created.

## Additional Post-Condition

- A saved lead with a **Template** lists one related attachment line per document of
  that template, and **State** shows **In Progress** while any of them is not verified.
- A saved lead without related attachment lines shows **State** **Not Needed**.
