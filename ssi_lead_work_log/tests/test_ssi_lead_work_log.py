# Copyright 2024 OpenSynergy Indonesia
# Copyright 2024 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestSsiLeadWorkLog(YamlTransactionCase):
    """Test the work log integration of ``crm.lead``."""

    def test_ssi_lead_work_log(self):
        """Run the lead creation scenario with the work log mixin."""
        self.run_yaml_scenario("test_data_ssi_lead_work_log.yaml")
