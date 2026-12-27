from odoo.tests import tagged
from odoo.tests.common import TransactionCase


@tagged("post_install", "-at_install")
class TestQuotationTemplate(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.product = cls.env["product.product"].create({"name": "Banner", "description_sale": "Long text"})
        cls.template = cls.env["sale.order.template"].create(
            {
                "name": "Campaign",
                "sale_order_template_line_ids": [
                    (0, 0, {"display_type": "line_section", "name": "Print", "sequence": 1}),
                    (0, 0, {"product_id": cls.product.id, "product_uom_qty": 3, "sequence": 2}),
                    (0, 0, {"product_id": cls.product.id, "name": "Own text", "sequence": 3}),
                    (0, 0, {"display_type": "line_note", "name": "Remark", "sequence": 4}),
                ],
            }
        )

    def test_missing_description_is_the_product_name(self):
        self.assertEqual(
            self.template.sale_order_template_line_ids.mapped("name"), ["Print", "Banner", "Own text", "Remark"]
        )

    def test_order_from_template(self):
        partner = self.env["res.partner"].create({"name": "Customer"})
        order = self.env["sale.order"].create({"partner_id": partner.id, "sale_order_template_id": self.template.id})
        order._onchange_sale_order_template_id()
        self.assertEqual(
            [(line.display_type, line.name, line.product_uom_qty) for line in order.order_line],
            [
                ("line_section", "Print", 0),
                (False, "Banner", 3),
                (False, "Own text", 1),
                ("line_note", "Remark", 0),
            ],
        )
