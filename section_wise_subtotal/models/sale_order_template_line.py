# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.

from odoo import api, models


class SaleOrderTemplateLine(models.Model):
    _inherit = "sale.order.template.line"

    @api.model_create_multi
    def create(self, vals_list):
        """Use the product name when a line has no description, so that the order does too."""
        for vals in vals_list:
            if not vals.get("name") and vals.get("product_id"):
                vals["name"] = self.env["product.product"].browse(vals["product_id"]).name
        return super().create(vals_list)
