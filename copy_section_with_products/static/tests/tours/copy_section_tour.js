/** @odoo-module **/

import { registry } from "@web/core/registry";

registry.category("web_tour.tours").add("copy_section_with_products", {
    test: true,
    steps: () => [
        {
            content: "Lines without a section have no copy icon",
            trigger: '.o_data_row:contains("Line A1"):not(:has(.fa-copy:visible))',
            isCheck: true,
        },
        { content: "Copy the section", trigger: '.o_data_row:contains("Section A") .fa-copy' },
        { content: "Confirm", trigger: ".modal-footer .btn-primary" },
        {
            content: "The copy is displayed",
            trigger: '.o_data_row:contains("Section A (copy)")',
            isCheck: true,
        },
    ],
});
