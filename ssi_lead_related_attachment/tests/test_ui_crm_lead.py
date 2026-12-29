# Copyright 2026 OpenSynergy Indonesia
# Copyright 2026 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo.tests import HttpSavepointCase, tagged


@tagged("post_install", "-at_install")
class TestUiCrmLeadRelatedAttachment(HttpSavepointCase):
    """Tour tests for the related attachment delta of ``crm.lead``."""

    def test_create(self):
        """Run the create delta tour of ``crm.lead``.

        IK: docs/crm_lead/01-create.md
        """
        self.start_tour(
            "/web", "ssi_lead_related_attachment_crm_lead_create", login="admin"
        )
