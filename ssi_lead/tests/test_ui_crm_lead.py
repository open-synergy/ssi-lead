# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiCrmLead(HttpSavepointCase):
    """Tour tests for the ``crm.lead`` work instructions."""

    @classmethod
    def setUpClass(cls):
        """Create the records the lead creation tour picks."""
        super().setUpClass()
        partner = cls.env["res.partner"]
        partner.create({"name": "TOUR LEAD CUSTOMER", "is_company": True})
        contractor = partner.create(
            {"name": "TOUR LEAD CONTRACTOR", "is_company": True}
        )
        partner.create(
            {
                "name": "TOUR LEAD PIC",
                "parent_id": contractor.id,
                "type": "contact",
            }
        )
        partner.create({"name": "AAA TOUR LEAD REFERENCE"})
        cls.env["product.pricelist"].create({"name": "TOUR LEAD PRICELIST"})
        # The internal reference sorts the product first in the dialog.
        cls.env["product.product"].create(
            {"name": "TOUR LEAD PRODUCT", "default_code": "000-TOUR-LEAD"}
        )
        cls.env["crm.stage"].create({"name": "TOUR LEAD STAGE", "sequence": 100})
        cls.env["mail.template"].create(
            {
                "name": "TOUR LEAD TEMPLATE",
                "model_id": cls.env.ref("crm.model_crm_lead").id,
            }
        )
        cls.env["res.users"].with_context(no_reset_password=True).create(
            {"name": "TOUR LEAD USER", "login": "tour_lead_user"}
        )

    def test_create(self):
        """Run the create tour of ``crm.lead``.

        IK: docs/crm_lead/01-create.md
        """
        self.start_tour("/web", "ssi_lead_crm_lead_create", login="admin")
