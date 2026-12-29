# Copyright 2023 OpenSynergy Indonesia
# Copyright 2023 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl-3.0-standalone.html).

from odoo import api, fields, models
from odoo.osv import expression


class CrmLeadStageLog(models.Model):  # pylint: disable=too-few-public-methods
    """
    History of the stage moves of a lead: which stage it entered, when,
    and which user moved it.
    """

    _name = "crm.lead.stage.log"
    _description = "CRM Lead Stage Log"
    _order = "date desc"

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
    date = fields.Datetime(
        string="Date",
        required=True,
        default=fields.Datetime.now,
    )
    user_id = fields.Many2one(
        string="Moved By",
        comodel_name="res.users",
        required=True,
        ondelete="restrict",
        default=lambda self: self.env.user,
        help="User who performed this stage transition.",
    )

    def name_get(self):
        """Name each log after its lead, stage and date in the user timezone.

        :return: list of ``(id, name)`` tuples
        """
        result = []
        for record in self:
            date = fields.Datetime.context_timestamp(record, record.date)
            name = "%s - %s (%s)" % (
                record.lead_id.name or "/",
                record.stage_id.name or "/",
                date.strftime("%Y-%m-%d %H:%M"),
            )
            result.append((record.id, name))
        return result

    @api.model
    def _name_search(
        self, name, args=None, operator="ilike", limit=100, name_get_uid=None
    ):
        """Search stage logs by lead or stage name.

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
