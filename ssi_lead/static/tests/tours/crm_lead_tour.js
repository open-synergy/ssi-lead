odoo.define("ssi_lead.crm_lead_tour", function (require) {
    "use strict";

    var tour = require("web_tour.tour");

    // IK: docs/crm_lead/01-create.md
    tour.register(
        "ssi_lead_crm_lead_create",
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
                run: "text TOUR LEAD CREATE",
            },
            // Step 5: Select the Customer.
            {
                content: "Type the Customer",
                trigger: ".o_field_many2one[name='partner_id'] input",
                run: "text TOUR LEAD CUSTOMER",
            },
            {
                content: "Pick the Customer",
                trigger:
                    ".ui-autocomplete .ui-menu-item a:contains(TOUR LEAD CUSTOMER)",
                in_modal: false,
            },
            // Step 6: Select the Contractor.
            {
                content: "Type the Contractor",
                trigger: ".o_field_many2one[name='contractor_id'] input",
                run: "text TOUR LEAD CONTRACTOR",
            },
            {
                content: "Pick the Contractor",
                trigger:
                    ".ui-autocomplete .ui-menu-item a:contains(TOUR LEAD CONTRACTOR)",
                in_modal: false,
            },
            // Step 7: Select the Contact's Contact.
            {
                content: "Type the Contact's Contact",
                trigger: ".o_field_many2one[name='contact_contractor_id'] input",
                // Shown only once the contractor onchange has been applied, so
                // the contact list is already restricted to its contacts.
                extra_trigger:
                    ".o_field_many2one[name='contractor_id'] .o_external_button",
                run: "text TOUR LEAD PIC",
            },
            {
                content: "Pick the Contact's Contact",
                trigger: ".ui-autocomplete .ui-menu-item a:contains(TOUR LEAD PIC)",
                in_modal: false,
            },
            // Step 8: Add the reference contacts.
            {
                content: "Open the References tab",
                trigger: ".o_notebook .nav-link:contains(References)",
                extra_trigger: ".o_form_view.o_form_editable",
            },
            {
                content: "Click Add a line on the References tab",
                trigger: ".tab-pane.active .o_field_x2many_list_row_add a",
                extra_trigger: ".o_form_view.o_form_editable",
            },
            {
                content: "Select the reference contact in the dialog",
                trigger:
                    ".o_data_row:contains(AAA TOUR LEAD REFERENCE) .o_data_cell:contains(AAA TOUR LEAD REFERENCE)",
            },
            {
                content: "Reference contact is added",
                trigger:
                    ".tab-pane.active .o_data_row:contains(AAA TOUR LEAD REFERENCE)",
                run: function () {
                    // Assertion only.
                },
            },
            // Step 9: Select the Pricelist and add the products.
            {
                content: "Open the Products tab",
                trigger: ".o_notebook .nav-link:contains(Products)",
                extra_trigger: ".o_form_view.o_form_editable",
            },
            {
                content: "Type the Pricelist",
                trigger:
                    ".tab-pane.active .o_field_many2one[name='pricelist_id'] input",
                run: "text TOUR LEAD PRICELIST",
            },
            {
                content: "Pick the Pricelist",
                trigger:
                    ".ui-autocomplete .ui-menu-item a:contains(TOUR LEAD PRICELIST)",
                in_modal: false,
            },
            {
                content: "Click Add a line on the Products tab",
                trigger: ".tab-pane.active .o_field_x2many_list_row_add a",
                extra_trigger:
                    ".tab-pane.active .o_field_many2one[name='pricelist_id'] .o_external_button",
            },
            {
                content: "Select the product in the dialog",
                trigger:
                    ".o_data_row:contains(TOUR LEAD PRODUCT) .o_data_cell:contains(TOUR LEAD PRODUCT)",
            },
            {
                content: "Product is added",
                trigger: ".tab-pane.active .o_data_row:contains(TOUR LEAD PRODUCT)",
                run: function () {
                    // Assertion only.
                },
            },
            // Step 10: Add a reminder line.
            {
                content: "Open the Reminders tab",
                trigger: ".o_notebook .nav-link:contains(Reminders)",
                extra_trigger: ".o_form_view.o_form_editable",
            },
            {
                content: "Click Add a line on the Reminders tab",
                trigger: ".tab-pane.active .o_field_x2many_list_row_add a",
                extra_trigger: ".o_form_view.o_form_editable",
            },
            {
                content: "Fill in Days on Stage",
                trigger:
                    ".tab-pane.active .o_selected_row .o_field_widget[name='days_on_stage']",
                run: "text 1",
            },
            {
                content: "Type the Stage",
                trigger:
                    ".tab-pane.active .o_selected_row .o_field_many2one[name='stage_id'] input",
                run: "text TOUR LEAD STAGE",
            },
            {
                content: "Pick the Stage",
                trigger: ".ui-autocomplete .ui-menu-item a:contains(TOUR LEAD STAGE)",
                in_modal: false,
            },
            {
                content: "Type the Email Template",
                trigger:
                    ".tab-pane.active .o_selected_row .o_field_many2one[name='email_template_id'] input",
                run: "text TOUR LEAD TEMPLATE",
            },
            {
                content: "Pick the Email Template",
                trigger:
                    ".ui-autocomplete .ui-menu-item a:contains(TOUR LEAD TEMPLATE)",
                in_modal: false,
            },
            {
                content: "Type the user to be reminded",
                trigger:
                    ".tab-pane.active .o_selected_row .o_field_many2manytags[name='user_ids'] input",
                run: "text TOUR LEAD USER",
            },
            {
                content: "Pick the user to be reminded",
                trigger: ".ui-autocomplete .ui-menu-item a:contains(TOUR LEAD USER)",
                in_modal: false,
            },
            {
                content: "User tag is added",
                trigger:
                    ".tab-pane.active .o_field_many2manytags[name='user_ids'] .o_badge_text:contains(TOUR LEAD USER)",
                run: function () {
                    // Assertion only.
                },
            },
            // Step 11: Click Save.
            {
                content: "Save the record",
                trigger: ".o_form_button_save",
                extra_trigger: ".o_form_view.o_form_editable",
            },
            // Post-Condition: the lead is saved and its initial stage is logged.
            {
                content: "Lead is saved",
                trigger:
                    ".o_control_panel .breadcrumb-item.active:contains(TOUR LEAD CREATE)",
                extra_trigger: ".o_form_view.o_form_readonly",
                run: function () {
                    // Assertion only.
                },
            },
            {
                content: "Open the Stage History tab",
                trigger: ".o_notebook .nav-link:contains(Stage History)",
            },
            {
                content: "The initial stage is logged",
                trigger: ".tab-pane.active .o_data_row",
                run: function () {
                    // Assertion only.
                },
            },
        ]
    );
});
