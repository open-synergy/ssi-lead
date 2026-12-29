# Copyright 2024 OpenSynergy Indonesia
# Copyright 2024 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo_yaml_test import YamlTransactionCase

from odoo.tests import tagged


@tagged("post_install", "-at_install")
class TestSsiLead(YamlTransactionCase):
    """Tests of the lead enhancement models."""

    def test_ssi_lead(self):
        """Run the YAML scenarios of the lead enhancement models."""
        self.run_yaml_scenario("test_data_ssi_lead.yaml")

    def test_stage_restriction(self):
        """Run the YAML scenarios of the team stage restrictions."""
        self.run_yaml_scenario("test_data_ssi_lead_stage_restriction.yaml")

    def test_reminder_count_persists_to_db(self):
        """The reminder count is persisted and still caps the next cron run.

        Python test, trigger ``P14`` (``L-27``): the ORM cache must be empty
        before the second call of ``_check_and_send_reminders``.

        reminder_count must be written to DB after _send_notification so that
        a fresh ORM env (simulating the next cron run) still sees the cap.

        The YAML scenario 'Reminder count caps notifications' passes even with
        the bug because all three _check_and_send_reminders calls share the same
        ORM cache — reminder_count stays correct in-memory even if it was never
        flushed to DB.  This test reproduces the cross-transaction failure by
        calling env.invalidate_all() between checks, forcing a DB read.
        """
        stage = self.env["crm.stage"].create(
            {"name": "DB Persist Reminder Stage", "sequence": 99}
        )
        model_id = self.env["ir.model"].search([("model", "=", "crm.lead")], limit=1).id
        tpl = self.env["mail.template"].create(
            {
                "name": "DB Persist Reminder Template",
                "model_id": model_id,
                "subject": "Reminder",
                "body_html": "<p>Reminder body.</p>",
            }
        )
        lead = self.env["crm.lead"].create(
            {"name": "DB Persist Lead", "stage_id": stage.id}
        )
        reminder = self.env["crm.lead.reminder"].create(
            {
                "lead_id": lead.id,
                "stage_id": stage.id,
                "days_on_stage": 0,
                "hours_on_stage": 0,
                "email_template_id": tpl.id,
                "number_of_reminder": 1,
                "user_ids": [(6, 0, [self.env.ref("base.user_admin").id])],
            }
        )

        # First check — threshold met immediately (0 hours), should send once.
        lead._check_and_send_reminders()

        # Simulate a fresh cron transaction: discard ORM cache so the next
        # read comes from DB, not from in-memory.
        # Note: invalidate_all() is Odoo 16+; in Odoo 14 use invalidate_cache()
        reminder.invalidate_cache(["reminder_count", "message_ids"])

        self.assertEqual(
            reminder.reminder_count,
            1,
            "reminder_count must be 1 in DB after the first send",
        )

        # Second check — cache was cleared, so guard reads reminder_count from
        # DB.  If the fix is correct, reminder_count == 1 >= number_of_reminder
        # == 1, so no notification is sent.
        lead._check_and_send_reminders()
        reminder.invalidate_cache(["reminder_count", "message_ids"])

        self.assertEqual(
            reminder.reminder_count,
            1,
            "reminder_count must NOT increase beyond number_of_reminder after "
            "the cache is cleared between checks",
        )

    def _create_naming_records(self):
        """Create one record of each detail model of a lead and its team.

        :return: dict of the created records keyed by short name
        """
        stage = self.env["crm.stage"].create({"name": "Naming Stage"})
        role = self.env["crm_team_role"].create(
            {"name": "Naming Role", "code": "NAMING-ROLE"}
        )
        team = self.env["crm.team"].create({"name": "Naming Team"})
        lead = self.env["crm.lead"].create({"name": "Naming Lead"})
        template = self.env["mail.template"].create(
            {
                "name": "Naming Template",
                "model_id": self.env.ref("crm.model_crm_lead").id,
            }
        )
        user_ids = [(6, 0, [self.env.ref("base.user_admin").id])]
        reminder_values = {
            "stage_id": stage.id,
            "email_template_id": template.id,
            "user_ids": user_ids,
        }
        return {
            "lead_reminder": self.env["crm.lead.reminder"].create(
                dict(reminder_values, lead_id=lead.id)
            ),
            "log": self.env["crm.lead.stage.log"].create(
                {
                    "lead_id": lead.id,
                    "stage_id": stage.id,
                    "date": "2026-03-01 10:30:00",
                }
            ),
            "member_role": self.env["crm.team.member_role"].create(
                {"team_id": team.id, "role_id": role.id, "user_ids": user_ids}
            ),
            "team_reminder": self.env["crm.team.reminder"].create(
                dict(reminder_values, team_id=team.id)
            ),
            "restriction": self.env["crm.team.stage_restriction"].create(
                {
                    "team_id": team.id,
                    "to_stage_id": stage.id,
                    "role_ids": [(6, 0, [role.id])],
                }
            ),
        }

    def test_detail_models_display_name(self):
        """Each detail model is named after its parent and distinguisher.

        Python test, trigger ``P1`` (``L-01``/``L-02``): the value returned
        by ``name_get`` is asserted.
        """
        records = self._create_naming_records()
        expected = {
            "lead_reminder": "Naming Lead - Naming Stage",
            "log": "Naming Lead - Naming Stage (2026-03-01 17:30)",
            "member_role": "Naming Team - Naming Role",
            "team_reminder": "Naming Team - Naming Stage",
            "restriction": "Naming Team: * -> Naming Stage",
        }
        for key, name in expected.items():
            record = records[key].with_context(tz="Asia/Jakarta")
            self.assertEqual(record.display_name, name)

    def test_detail_models_name_search(self):
        """Each detail model is found by the names that make up its label.

        Python test, trigger ``P1`` (``L-01``/``L-02``): the value returned
        by ``name_search`` is asserted.
        """
        records = self._create_naming_records()
        searches = {
            "Naming Lead": ["lead_reminder", "log"],
            "Naming Team": ["member_role", "team_reminder", "restriction"],
            "Naming Role": ["member_role"],
            "Naming Stage": [
                "lead_reminder",
                "log",
                "team_reminder",
                "restriction",
            ],
        }
        for text, keys in searches.items():
            for key in keys:
                record = records[key]
                found = [res[0] for res in record.name_search(text)]
                self.assertIn(record.id, found, "%s by %s" % (key, text))
        for record in records.values():
            self.assertFalse(record.name_search("No Such Naming Text"))
