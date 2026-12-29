# Copyright 2023 OpenSynergy Indonesia
# Copyright 2023 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl-3.0-standalone.html).

from odoo import api, fields, models
from odoo.osv import expression


class CrmLeadReminder(models.Model):  # pylint: disable=too-few-public-methods
    """
    Reminder schedule of one lead: which users to notify, with which
    email template, after how long on a given stage and how many times.
    Records are copied from the sales team reminders when the lead is
    created.
    """

    _name = "crm.lead.reminder"
    _description = "CRM Lead Reminder"
    _order = "stage_id, days_on_stage, hours_on_stage"

    lead_id = fields.Many2one(
        string="Lead",
        comodel_name="crm.lead",
        required=True,
        ondelete="cascade",
    )
    stage_id = fields.Many2one(
        string="Stage",
        comodel_name="crm.stage",
        required=True,
        ondelete="restrict",
    )
    days_on_stage = fields.Integer(
        string="Days on Stage",
        default=0,
    )
    hours_on_stage = fields.Integer(
        string="Hours on Stage",
        default=0,
    )
    email_template_id = fields.Many2one(
        string="Email Template",
        comodel_name="mail.template",
        required=True,
        ondelete="restrict",
    )
    number_of_reminder = fields.Integer(
        string="Number of Reminder",
        default=1,
    )
    message_ids = fields.Many2many(
        string="Sent Messages",
        comodel_name="mail.message",
        relation="rel_lead_reminder_2_mail_message",
        column1="reminder_id",
        column2="message_id",
        readonly=True,
    )
    reminder_count = fields.Integer(
        string="Reminder Count",
        default=0,
        readonly=True,
        copy=False,
    )
    user_ids = fields.Many2many(
        string="Users",
        comodel_name="res.users",
        relation="rel_lead_reminder_2_res_users",
        column1="reminder_id",
        column2="user_id",
        required=True,
    )

    def _send_notification(self, lead):
        """
        Post one reminder message on the lead to the reminder users.

        Do nothing when the email template or the users are missing.
        When a message is posted, link it to ``message_ids``, increment
        ``reminder_count`` and commit the current database transaction
        (``self.env.cr.commit()``).

        :param lead: ``crm.lead`` record the message is posted on
        """
        self.ensure_one()
        if not self.email_template_id or not self.user_ids:
            return
        mail_values = self.email_template_id.generate_email(
            lead.id, ["subject", "body_html"]
        )
        partner_ids = self.user_ids.mapped("partner_id").ids
        message = lead.message_post(
            body=mail_values.get("body_html", ""),
            subject=mail_values.get("subject", ""),
            message_type="comment",
            subtype_xmlid="mail.mt_comment",
            partner_ids=partner_ids,
        )
        if message:
            self.message_ids = [(4, message.id)]
            self.write({"reminder_count": self.reminder_count + 1})
            self.env.cr.commit()  # pylint: disable=invalid-commit

    def name_get(self):
        """Name each reminder after its lead and stage.

        :return: list of ``(id, name)`` tuples
        """
        result = []
        for record in self:
            name = "%s - %s" % (
                record.lead_id.name or "/",
                record.stage_id.name or "/",
            )
            result.append((record.id, name))
        return result

    @api.model
    def _name_search(
        self, name, args=None, operator="ilike", limit=100, name_get_uid=None
    ):
        """Search reminders by lead or stage name.

        An empty ``name`` or a negative operator is left to the standard
        search.

        :param name: text typed by the user
        :param args: extra search domain
        :param operator: comparison operator applied to ``name``
        :param limit: maximum number of records
        :param name_get_uid: user used for the access rights check
        :return: ids of the matching records
        """
        if not name or operator in expression.NEGATIVE_TERM_OPERATORS:
            return super()._name_search(
                name,
                args=args,
                operator=operator,
                limit=limit,
                name_get_uid=name_get_uid,
            )
        domain = [
            "|",
            ("lead_id.name", operator, name),
            ("stage_id.name", operator, name),
        ]
        return self._search(
            expression.AND([domain, args or []]),
            limit=limit,
            access_rights_uid=name_get_uid,
        )
