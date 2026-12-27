/** @odoo-module **/

import { registry } from "@web/core/registry";

const row = (name) => `.o_data_row:contains("${name}")`;
const check = (name, amount) => ({
    content: `${name} shows ${amount}`,
    trigger: `${row(name)} td[name="price_subtotal"]:not(.o_hidden):contains("${amount}")`,
    isCheck: true,
});
// The cell shows "$\u00a00.00". The non-breaking space keeps "0.00" from matching "30.00".
const checks = [check("Section A", "230.00"), check("Section B", "30.00"), check("Section C", "\u00a00.00")];

registry.category("web_tour.tours").add("section_wise_subtotal_check", {
    test: true,
    steps: () => checks,
});

registry.category("web_tour.tours").add("section_wise_subtotal_sale", {
    test: true,
    steps: () => [
        ...checks,
        { content: "Edit the quantity", trigger: `${row("Line B1")} td[name="product_uom_qty"]` },
        {
            content: "Set the quantity to 5",
            trigger: '.o_selected_row td[name="product_uom_qty"] input',
            run: "text 5",
        },
        { content: "Leave the row", trigger: `${row("Section C")} td[name="price_subtotal"]` },
        check("Section B", "50.00"),
        check("Section A", "230.00"),
        { content: "Save", trigger: ".o_form_button_save" },
        { content: "Saved", trigger: ".o_form_saved", isCheck: true },
    ],
});
