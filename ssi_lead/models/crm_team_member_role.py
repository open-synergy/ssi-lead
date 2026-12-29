# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import api, fields, models
from odoo.osv import expression


class CrmTeamMemberRole(models.Model):
    """
    Represents the assignment of one or more users to a role within a
    sales team, e.g. Team X has 3 users playing the "Presales" role.
    """

    _name = "crm.team.member_role"
    _description = "CRM Sales Team Member Role"
    _order = "team_id, role_id"

    team_id = fields.Many2one(
        string="Sales Team",
        comodel_name="crm.team",
        required=True,
        ondelete="cascade",
        help="Sales team this role assignment belongs to.",
    )
    role_id = fields.Many2one(
        string="Role",
        comodel_name="crm_team_role",
        required=True,
        ondelete="restrict",
        help="Role played by the assigned users within the sales team.",
    )
    user_ids = fields.Many2many(
        string="Users",
        comodel_name="res.users",
        relation="rel_crm_team_member_role_2_res_users",
        column1="member_role_id",
        column2="user_id",
        required=True,
        help="Users filling this role.",
    )

    def name_get(self):
        """Name each assignment after its team and role.

        :return: list of ``(id, name)`` tuples
        """
        result = []
        for record in self:
            name = "%s - %s" % (
                record.team_id.name or "/",
                record.role_id.name or "/",
            )
            result.append((record.id, name))
        return result

    @api.model
    def _name_search(
        self, name, args=None, operator="ilike", limit=100, name_get_uid=None
    ):
        """Search assignments by team or role name.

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
            ("role_id.name", operator, name),
        ]
        return self._search(
            expression.AND([domain, args or []]),
            limit=limit,
            access_rights_uid=name_get_uid,
        )
