# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestSsiLeadRelatedAttachment(YamlTransactionCase):
    """Scenario tests for related attachments on ``crm.lead``."""

    def test_ssi_lead_related_attachment(self):
        """Run the related attachment status lifecycle scenario."""
        self.run_yaml_scenario("test_data_ssi_lead_related_attachment.yaml")
