# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiCrmLeadOperatingUnit(HttpSavepointCase):
    """Tour tests for the operating unit delta of ``crm.lead``."""

    @classmethod
    def setUpClass(cls):
        """Give the tour user access to the Operating Unit field."""
        super().setUpClass()
        group = cls.env.ref("operating_unit.group_multi_operating_unit")
        cls.env.ref("base.user_admin").write({"groups_id": [(4, group.id)]})

    def test_create(self):
        """Run the create delta tour of ``crm.lead``.

        IK: docs/crm_lead/01-create.md
        """
        self.start_tour(
            "/web", "ssi_lead_operating_unit_crm_lead_create", login="admin"
        )
