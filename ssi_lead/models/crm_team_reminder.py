# Copyright 2023 OpenSynergy Indonesia
# Copyright 2023 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl-3.0-standalone.html).

from odoo import api, fields, models
from odoo.osv import expression


class CrmTeamReminder(models.Model):  # pylint: disable=too-few-public-methods
    """
    Reminder template of a sales team, copied into the reminders of each
    lead created for that team.
    """

    _name = "crm.team.reminder"
    _description = "CRM Sales Team Reminder"
    _order = "stage_id, days_on_stage, hours_on_stage"

    team_id = fields.Many2one(
        string="Sales Team",
        comodel_name="crm.team",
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
    user_ids = fields.Many2many(
        string="Users",
        comodel_name="res.users",
        relation="rel_team_reminder_2_res_users",
        column1="reminder_id",
        column2="user_id",
        required=True,
    )

    def name_get(self):
        """Name each reminder after its team and stage.

        :return: list of ``(id, name)`` tuples
        """
        result = []
        for record in self:
            name = "%s - %s" % (
                record.team_id.name or "/",
                record.stage_id.name or "/",
            )
            result.append((record.id, name))
        return result

    @api.model
    def _name_search(
        self, name, args=None, operator="ilike", limit=100, name_get_uid=None
    ):
        """Search reminders by team or stage name.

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
            ("team_id.name", operator, name),
            ("stage_id.name", operator, name),
        ]
        return self._search(
            expression.AND([domain, args or []]),
            limit=limit,
            access_rights_uid=name_get_uid,
        )
