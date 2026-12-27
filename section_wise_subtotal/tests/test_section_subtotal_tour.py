from odoo.addons.account.tests.common import AccountTestInvoicingCommon
from odoo.tests import tagged
from odoo.tests.common import HttpCase, new_test_user


@tagged("post_install", "-at_install")
class TestSectionSubtotalTour(AccountTestInvoicingCommon, HttpCase):
    """The section row shows the total of its lines, for a user without administration rights."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.env.user.group_ids |= cls.env.ref("sales_team.group_sale_manager")
        cls.user = new_test_user(
            cls.env,
            login="section_user",
            groups="sales_team.group_sale_salesman_all_leads,purchase.group_purchase_user,"
            "account.group_account_invoice",
            company_id=cls.env.company.id,
            company_ids=[(6, 0, cls.env.company.ids)],
        )
        cls.product = cls.env["product.product"].create({"name": "Service", "type": "service", "list_price": 10})

    def _lines(self, quantity_field):
        """Section A 230.00 (180 with discount, note, 50), section B 30.00, section C is empty."""

        def line(name, quantity, price, discount=0):
            return {
                "name": name,
                "product_id": self.product.id,
                quantity_field: quantity,
                "price_unit": price,
                "discount": discount,
            }

        rows = [
            {"display_type": "line_section", "name": "Section A"},
            line("Line A1", 2, 100, 10),
            {"display_type": "line_note", "name": "Note A"},
            line("Line A2", 1, 50),
            {"display_type": "line_section", "name": "Section B"},
            line("Line B1", 3, 10),
            {"display_type": "line_section", "name": "Section C"},
        ]
        for index, row in enumerate(rows):
            row["sequence"] = 10 + index
            if "product_id" in row:
                row["tax_ids"] = [(5, 0, 0)]
            elif quantity_field == "product_qty":
                row["product_qty"] = 0
        return [(0, 0, row) for row in rows]

    def _start(self, record, action, tour):
        if "subject" in record._fields:  # required by jobcontrol
            record.subject = "Section subtotal"
        action = self.env.ref(action)
        url = f"/odoo/action-{action.id}/{record.id}"
        self.start_tour(url, tour, login=self.user.login)

    def test_sale_order(self):
        order = self.env["sale.order"].create(
            {"partner_id": self.partner_a.id, "user_id": self.user.id, "order_line": self._lines("product_uom_qty")}
        )
        self._start(order, "sale.action_quotations", "section_wise_subtotal_sale")
        self.assertEqual(order.order_line.filtered(lambda line: line.name == "Line B1").product_uom_qty, 5)

    def test_purchase_order(self):
        order = self.env["purchase.order"].create(
            {"partner_id": self.partner_a.id, "order_line": self._lines("product_qty")}
        )
        self._start(order, "purchase.purchase_rfq", "section_wise_subtotal_check")

    def test_invoice(self):
        invoice = self.env["account.move"].create(
            {
                "move_type": "out_invoice",
                "partner_id": self.partner_a.id,
                "invoice_line_ids": self._lines("quantity"),
            }
        )
        self._start(invoice, "account.action_move_out_invoice_type", "section_wise_subtotal_check")

    def test_duplicate_section(self):
        """The core function replaces copy_section_with_products.

        The browser copies the fields it displays: without the right to see discounts, the copy has none.
        """
        self.user.group_ids |= self.env.ref("sale.group_discount_per_so_line")
        taxes = self.env["account.tax"].create(
            [{"name": f"Section tax {amount}", "amount": amount, "type_tax_use": "sale"} for amount in (7, 19)]
        )
        lines = self._lines("product_uom_qty")
        lines[1][2]["tax_ids"] = [(6, 0, taxes.ids)]
        order = self.env["sale.order"].create(
            {"partner_id": self.partner_a.id, "user_id": self.user.id, "order_line": lines}
        )
        self._start(order, "sale.action_quotations", "section_wise_subtotal_duplicate")
        self.env.invalidate_all()
        values = [
            (
                line.display_type,
                line.name,
                line.product_id,
                line.product_uom_qty,
                line.price_unit,
                line.discount,
                line.tax_ids,
                line.price_subtotal,
            )
            for line in order.order_line.sorted("sequence")
        ]
        self.assertEqual(len(values), 11)
        self.assertEqual(values[4:8], values[:4])
        self.assertEqual(order.amount_untaxed, 490)
