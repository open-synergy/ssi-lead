# Copyright 2023 OpenSynergy Indonesia
# Copyright 2023 PT. Simetri Sinergi Indonesia
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

{
    "name": "Lead Enhancement",
    "version": "14.0.2.19.5",
    "website": "https://simetri-sinergi.id",
    "author": "OpenSynergy Indonesia, PT. Simetri Sinergi Indonesia",
    "contributors": [
        "Andhitia Rama <andhitia.r@gmail.com>",
    ],
    "license": "AGPL-3",
    "installable": True,
    "application": False,
    "depends": [
        "crm",
        "web_tour",
        "ssi_master_data_mixin",
        "ssi_sequence_mixin",
        "ssi_product",
    ],
    "data": [
        "security/ir_module_category/opportunity_management.xml",
        "security/ir_module_category/crm_lead.xml",
        "security/res_groups/crm_lead.xml",
        "security/res_groups/crm_team_role.xml",
        "security/ir_model_access/crm_lead.xml",
        "security/ir_model_access/crm_lead_stage_log.xml",
        "security/ir_model_access/crm_lead_reminder.xml",
        "security/ir_model_access/crm_team_reminder.xml",
        "security/ir_model_access/crm_team_role.xml",
        "security/ir_model_access/crm_team_member_role.xml",
        "security/ir_model_access/crm_team_stage_restriction.xml",
        "security/ir_rule/crm_lead.xml",
        "data/ir_sequence_data.xml",
        "data/sequence_template_data.xml",
        "data/ir_cron_data.xml",
        "views/assets.xml",
        "views/crm_lead_views.xml",
        "views/crm_team_role_views.xml",
        "views/crm_team_views.xml",
    ],
    "demo": [],
}
