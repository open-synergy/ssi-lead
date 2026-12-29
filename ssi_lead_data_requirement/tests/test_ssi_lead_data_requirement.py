# Copyright 2024 OpenSynergy Indonesia
# Copyright 2024 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestSsiLeadDataRequirement(YamlTransactionCase):
    """Scenario tests for data requirements on ``crm.lead``."""

    def test_ssi_lead_data_requirement(self):
        """Create a lead that carries the data requirement mixin."""
        self.run_yaml_scenario("test_data_ssi_lead_data_requirement.yaml")
