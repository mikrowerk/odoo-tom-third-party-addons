from odoo.addons.sale.tests.common import SaleCommon
from odoo.tests import tagged
from odoo.tests.common import HttpCase, new_test_user


@tagged("post_install", "-at_install")
class TestCopySection(SaleCommon, HttpCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.user = new_test_user(
            cls.env, login="copy_section_user", groups="sales_team.group_sale_salesman_all_leads"
        )
        cls.taxes = cls.env["account.tax"].create(
            [{"name": f"Section tax {amount}", "amount": amount, "type_tax_use": "sale"} for amount in (7, 19)]
        )
        rows = [
            {"display_type": "line_section", "name": "Section A"},
            {
                "name": "Line A1",
                "product_id": cls.product.id,
                "product_uom_qty": 2,
                "price_unit": 100,
                "discount": 10,
                "tax_id": [(6, 0, cls.taxes.ids)],
            },
            {"display_type": "line_note", "name": "Note A"},
            {
                "name": "Line A2",
                "product_id": cls.product.id,
                "product_uom_qty": 1,
                "price_unit": 50,
                "tax_id": [(6, 0, cls.taxes[0].ids)],
            },
            {"display_type": "line_section", "name": "Section B"},
            {
                "name": "Line B1",
                "product_id": cls.product.id,
                "product_uom_qty": 3,
                "price_unit": 10,
                "tax_id": [(5, 0, 0)],
            },
        ]
        cls.order = cls.env["sale.order"].create(
            {
                "partner_id": cls.partner.id,
                "user_id": cls.user.id,
                "order_line": [(0, 0, dict(row, sequence=10 + index)) for index, row in enumerate(rows)],
            }
        )

    def _values(self, lines):
        return [
            (
                line.display_type,
                line.name,
                line.product_id,
                line.product_uom_qty,
                line.price_unit,
                line.discount,
                line.tax_id,
                line.price_subtotal,
            )
            for line in lines
        ]

    def _check_copy(self, start, count):
        """The copy follows the existing lines and equals its source, apart from the section name."""
        lines = self.order.order_line.sorted("sequence")
        self.assertEqual(len(lines), 6 + count)
        source, copy = self._values(lines[start : start + count]), self._values(lines[6:])
        self.assertEqual(copy[0][1], source[0][1] + " (copy)")
        self.assertEqual(copy[0][:1] + copy[0][2:], source[0][:1] + source[0][2:])
        self.assertEqual(copy[1:], source[1:])

    def _copy(self, line):
        self.env["sale.order"].with_user(self.user).copy_section_with_products(order_id=self.order.id, line_id=line.id)
        self.env.invalidate_all()

    def test_copy_first_section(self):
        total = self.order.amount_untaxed
        self._copy(self.order.order_line[0])
        self._check_copy(0, 4)
        self.assertEqual((total, self.order.amount_untaxed), (260, 490))

    def test_copy_last_section(self):
        self._copy(self.order.order_line[4])
        self._check_copy(4, 2)

    def test_copy_in_the_browser(self):
        action = self.env.ref("sale.action_quotations")
        url = f"/web#id={self.order.id}&model=sale.order&view_type=form&action={action.id}"
        self.start_tour(url, "copy_section_with_products", login=self.user.login)
        self.env.invalidate_all()
        self._check_copy(0, 4)
