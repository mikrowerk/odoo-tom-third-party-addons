import { registry } from "@web/core/registry";

// From 18 on, the title of a section is the value of an input, so rows are found by their position.
const section = (index) => `.o_data_row.o_is_line_section:eq(${index})`;
const lineB1 = ".o_data_row:not(.o_is_line_section):not(.o_is_line_note):eq(2)";
const check = (index, amount) => ({
    content: `Section ${index} shows ${amount}`,
    trigger: `${section(index)} td[name="price_subtotal"]:not(.o_hidden):contains("${amount}")`,
});
// The currency sign keeps "0.00" from matching "30.00".
const checks = [check(0, "230.00"), check(1, "30.00"), check(2, "$ 0.00")];

registry.category("web_tour.tours").add("section_wise_subtotal_check", {
    steps: () => checks,
});

registry.category("web_tour.tours").add("section_wise_subtotal_sale", {
    steps: () => [
        ...checks,
        {
            content: "Edit the quantity",
            trigger: `${lineB1} td[name="product_uom_qty"]`,
            run: "click",
        },
        {
            content: "Set the quantity to 5",
            trigger: '.o_selected_row td[name="product_uom_qty"] input',
            run: "edit 5",
        },
        {
            content: "Leave the row",
            trigger: `${section(2)} td[name="price_subtotal"]`,
            run: "click",
        },
        check(1, "50.00"),
        check(0, "230.00"),
        { content: "Save", trigger: ".o_form_button_save", run: "click" },
        { content: "Saved", trigger: ".o_form_saved" },
    ],
});

registry.category("web_tour.tours").add("section_wise_subtotal_duplicate", {
    steps: () => [
        ...checks,
        {
            content: "Open the menu of the section",
            trigger: `${section(0)} .o_list_section_options button`,
            run: "click",
        },
        {
            content: "Duplicate",
            trigger: '.o-dropdown--menu .o-dropdown-item:contains("Duplicate")',
            run: "click",
        },
        check(1, "230.00"),
        { content: "Save", trigger: ".o_form_button_save", run: "click" },
        { content: "Saved", trigger: ".o_form_saved" },
    ],
});
