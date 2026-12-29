/* Copyright 2026 OpenSynergy Indonesia
 * Copyright 2026 PT. Simetri Sinergi Indonesia
 * License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl). */
odoo.define("ssi_lead_work_log.crm_lead_tour", function (require) {
    "use strict";

    var tour = require("web_tour.tour");

    // IK: docs/crm_lead/01-create.md
    // Delta tour: Flow steps 1-5 come from the base IK of ssi_lead, then the
    // Work Log tab is asserted. Saving belongs to the base tour.
    tour.register(
        "ssi_lead_work_log_crm_lead_create",
        {
            test: true,
            url: "/web",
        },
        [
            // Step 1: Open the CRM > Sales > My Pipeline menu.
            tour.stepUtils.showAppsMenuItem(),
            {
                content: "Open the CRM app",
                trigger: '.o_app[data-menu-xmlid="crm.crm_menu_root"]',
            },
            {
                content: "Pipeline is displayed as the app landing page",
                trigger: ".o_control_panel .breadcrumb-item.active:contains(Pipeline)",
                extra_trigger: ".o_kanban_view",
                run: function () {
                    // Assertion only; do not trigger the default click action.
                },
            },
            {
                content: "Open the Sales menu",
                trigger: '.o_menu_sections [data-menu-xmlid="crm.crm_menu_sales"]',
            },
            {
                content: "Open the My Pipeline menu",
                trigger:
                    '.o_menu_sections [data-menu-xmlid="crm.menu_crm_opportunities"]',
                run: function (actions) {
                    // My Pipeline is the landing action, so the reload is
                    // identical: mark the old control panel to detect the new one.
                    $(".o_control_panel").addClass("oe_tour_stale");
                    actions.click();
                },
            },
            {
                content: "My Pipeline is remounted",
                trigger:
                    ".o_control_panel:not(.oe_tour_stale) .breadcrumb-item.active:contains(Pipeline)",
                extra_trigger: ".o_kanban_view",
                run: function () {
                    // Assertion only.
                },
            },
            // Step 2: Switch to the list view.
            {
                content: "Switch to the list view",
                trigger: "button.o_switch_view.o_list",
            },
            {
                content: "List view is displayed",
                trigger: "button.o_switch_view.o_list.active",
                extra_trigger: ".o_list_view",
                run: function () {
                    // Assertion only.
                },
            },
            // Step 3: Click the New button.
            {
                content: "Click Create",
                trigger: ".o_list_button_add",
                extra_trigger: ".o_list_view",
            },
            {
                content: "Form is open in edit mode",
                trigger: ".o_form_view.o_form_editable",
                run: function () {
                    // Assertion only.
                },
            },
            // Step 4: Type a title in Opportunity.
            {
                content: "Type the Opportunity title",
                trigger: ".o_field_widget[name='name']",
                extra_trigger: ".o_form_view.o_form_editable",
                run: "text TOUR WORKLOG LEAD",
            },
            // Step 5: Select the Customer.
            {
                content: "Type the Customer",
                trigger: ".o_field_many2one[name='partner_id'] input",
                run: "text TOUR WORKLOG CUSTOMER",
            },
            {
                content: "Pick the Customer",
                trigger:
                    ".ui-autocomplete .ui-menu-item a:contains(TOUR WORKLOG CUSTOMER)",
                in_modal: false,
            },
            // Modified Flow: open the Work Log tab.
            {
                content: "Open the Work Log tab",
                trigger: '.o_notebook .nav-link:contains("Work Log")',
                // Shown only once the Customer has been applied to the form.
                extra_trigger:
                    ".o_field_many2one[name='partner_id'] .o_external_button",
            },
            {
                content: "Estimation is displayed",
                trigger: ".tab-pane.active .o_field_widget[name='work_estimation']",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Work Log Analytic Account is displayed",
                trigger:
                    ".tab-pane.active .o_field_many2one[name='work_log_analytic_account_id']",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Work log lines can be added",
                trigger:
                    ".tab-pane.active .o_field_one2many[name='work_log_ids'] .o_field_x2many_list_row_add a",
                run: function () {
                    // Assertion only.
                },
            },
        ]
    );
});
