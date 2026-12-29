# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError
from odoo.osv import expression


class CrmTeamStageRestriction(models.Model):
    """
    Represents a stage-transition restriction rule scoped to one sales
    team: leads belonging to that team may not move from
    `from_stage_id` to `to_stage_id`. Either field may be left empty to
    match "any stage" on that side of the transition, but at least one
    of the two must be set.
    """

    _name = "crm.team.stage_restriction"
    _description = "CRM Sales Team Stage Restriction"
    _order = "team_id, from_stage_id, to_stage_id"

    team_id = fields.Many2one(
        string="Sales Team",
        comodel_name="crm.team",
        required=True,
        ondelete="cascade",
        help="Sales team this stage restriction applies to.",
    )
    from_stage_id = fields.Many2one(
        string="From Stage",
        comodel_name="crm.stage",
        ondelete="restrict",
        help="Restriction applies when the lead is currently in this "
        "stage. Leave empty to match any origin stage.",
    )
    to_stage_id = fields.Many2one(
        string="To Stage",
        comodel_name="crm.stage",
        ondelete="restrict",
        help="Restriction applies when the lead is being moved into "
        "this stage. Leave empty to match any destination stage.",
    )
    role_ids = fields.Many2many(
        string="Allowed Roles",
        comodel_name="crm_team_role",
        relation="rel_crm_team_stage_restriction_2_role",
        column1="restriction_id",
        column2="role_id",
        required=True,
        help="Only users assigned to at least one of these roles within "
        "the sales team may perform this stage transition. At least one "
        "role is required.",
    )

    @api.model_create_multi
    def create(self, vals_list):
        """
        Create restrictions and run both constraint checks explicitly.

        Overridden because ``@api.constrains`` only fires for fields
        present in the values, so a rule created without stages or roles
        would otherwise skip validation.

        :param vals_list: list of field value dicts
        :return: the created ``crm.team.stage_restriction`` records
        :raises ValidationError: if a rule has no stage or no role
        """
        records = super().create(vals_list)
        records._check_from_or_to_stage_required()
        records._check_role_required()
        return records

    @api.constrains("from_stage_id", "to_stage_id")
    def _check_from_or_to_stage_required(self):
        """
        Require at least one of ``from_stage_id`` and ``to_stage_id``.

        :raises ValidationError: if both fields are empty
        """
        for record in self:
            if not record.from_stage_id and not record.to_stage_id:
                error_message = (
                    _(
                        """
Context: Configure sales team stage restriction
Database ID: %s
Problem: Both "From Stage" and "To Stage" are empty.
Solution: Fill in at least one of "From Stage" or "To Stage".
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)

    @api.constrains("role_ids")
    def _check_role_required(self):
        """
        Require at least one allowed role on the restriction.

        :raises ValidationError: if ``role_ids`` is empty
        """
        for record in self:
            if not record.role_ids:
                error_message = (
                    _(
                        """
Context: Configure sales team stage restriction
Database ID: %s
Problem: No allowed role is set on this stage restriction.
Solution: Add at least one role under "Allowed Roles".
"""
                    )
                    % (record.id,)
                )
                raise ValidationError(error_message)

    def name_get(self):
        """Name each rule after its team and stages, ``*`` meaning any stage.

        :return: list of ``(id, name)`` tuples
        """
        result = []
        for record in self:
            name = "%s: %s -> %s" % (
                record.team_id.name or "/",
                record.from_stage_id.name or "*",
                record.to_stage_id.name or "*",
            )
            result.append((record.id, name))
        return result

    @api.model
    def _name_search(
        self, name, args=None, operator="ilike", limit=100, name_get_uid=None
    ):
        """Search restrictions by team or stage name.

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
            "|",
            ("team_id.name", operator, name),
            ("from_stage_id.name", operator, name),
            ("to_stage_id.name", operator, name),
        ]
        return self._search(
            expression.AND([domain, args or []]),
            limit=limit,
            access_rights_uid=name_get_uid,
        )
