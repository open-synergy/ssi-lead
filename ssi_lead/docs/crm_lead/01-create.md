# Create Lead

> **Module:** `ssi_lead`\
> **Model:** `crm.lead`\
> **Menu:** CRM > Sales > My Pipeline\
> **Actor:** user in group _Sales — User_ and _CRM Lead — User_

## Pre-Condition

- **Config:** The **Standard** sequence template of `crm.lead` shipped by this module is
  active.
- **Data:** At least one CRM stage exists.
- **Data:** The customer, the contractor (a company), a contact of that contractor, a
  reference contact, a pricelist and a product to be used on the lead exist.
- **Data:** An email template for `crm.lead` and a user to be reminded exist.
- **Access:** User is in group _Sales — User: Own Documents Only_ (or higher) and in
  group _CRM Lead — User_ (or higher).

## Flow

1. Open the **CRM > Sales > My Pipeline** menu.
2. Switch to the list view with the view switcher.
3. Click the **New** button. **(14.0: "Create")**
4. Type a title in **Opportunity**. If it is left as `/`, a number is assigned on save.
5. Select the **Customer**.
6. Select the **Contractor**. Optional; only contacts without a parent company can be
   picked.
7. Select the **Contact's Contact**. Optional; the list only holds the contacts of the
   selected **Contractor**.
8. On the **References** tab, click **Add a line** and select the reference contacts in
   the dialog:
   - **References**: A contact referring to this lead.
9. On the **Products** tab, select the **Pricelist** used to price the products, then
   click **Add a line** and select the products in the dialog:
   - **Products**: A product offered to the customer.
10. On the **Reminders** tab, click **Add a line** and fill in the line. Optional; the
    reminders of the sales team are also copied to the lead on save:
    - **Days on Stage**: Days the lead stays on the stage before the reminder is sent.
    - **Stage** _(required)_: Stage the reminder applies to.
    - **Email Template** _(required)_: Template of the reminder message.
    - **Users** _(required)_: Users to be reminded.
11. Click **Save**.

## Post-Condition

- The lead is saved with the entered values.
- The **Stage History** tab holds a log of the initial stage.
