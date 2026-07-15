# -*- coding: utf-8 -*-
from odoo import models, fields, api, _


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    bundle_ids = fields.Many2many(
        'product.bundle', string='Applied Bundles', readonly=True, copy=False,
    )
    bundle_savings = fields.Float(
        string='Bundle Savings', compute='_compute_bundle_savings', store=True,
    )

    @api.depends('order_line.discount', 'order_line.price_unit', 'order_line.product_uom_qty')
    def _compute_bundle_savings(self):
        for order in self:
            savings = 0.0
            for line in order.order_line:
                if line.bundle_applied and line.discount:
                    savings += line.price_unit * line.product_uom_qty * line.discount / 100
            order.bundle_savings = savings

    def action_apply_bundles(self):
        for order in self:
            order.bundle_ids = [(5, 0, 0)]
            for line in order.order_line:
                line.bundle_applied = False
                line.bundle_name = False

            all_bundles = self.env['product.bundle'].search([('active', '=', True)])
            order_products = {line.product_id.id: line for line in order.order_line}

            for bundle in all_bundles:
                if not bundle._is_valid_today():
                    continue
                required = {bl.product_id.id: bl.min_qty for bl in bundle.line_ids}
                if all(
                    pid in order_products and order_products[pid].product_uom_qty >= qty
                    for pid, qty in required.items()
                ):
                    order.bundle_ids = [(4, bundle.id)]
                    for pid in required:
                        line = order_products[pid]
                        line.bundle_applied = True
                        line.bundle_name = bundle.name
                        if bundle.discount_type == 'percent':
                            line.discount = max(line.discount, bundle.discount_percent)

            if order.bundle_ids:
                order.message_post(body=_(
                    "Bundle pricing applied: %s"
                ) % ', '.join(order.bundle_ids.mapped('name')))


class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    bundle_applied = fields.Boolean(string='Bundle Applied', default=False, copy=False)
    bundle_name = fields.Char(string='Bundle', copy=False)
