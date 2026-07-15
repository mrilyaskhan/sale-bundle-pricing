# -*- coding: utf-8 -*-
from odoo import models, fields


class ProductBundleLine(models.Model):
    _name = 'product.bundle.line'
    _description = 'Product Bundle Line'

    bundle_id = fields.Many2one('product.bundle', string='Bundle',
                                 required=True, ondelete='cascade')
    product_id = fields.Many2one('product.product', string='Product', required=True)
    min_qty = fields.Float(string='Min Quantity', default=1.0,
                            help='Minimum quantity of this product required to trigger the bundle.')
