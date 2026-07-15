# -*- coding: utf-8 -*-
from odoo import models, fields, api, _


class ProductBundle(models.Model):
    _name = 'product.bundle'
    _description = 'Product Bundle'
    _order = 'name'

    name = fields.Char(string='Bundle Name', required=True)
    active = fields.Boolean(default=True)
    discount_type = fields.Selection([
        ('percent', 'Percentage Discount'),
        ('fixed', 'Fixed Bundle Price'),
    ], string='Discount Type', required=True, default='percent')
    discount_percent = fields.Float(string='Discount %',
                                     help='Applied to each product line in the bundle.')
    fixed_price = fields.Float(string='Fixed Bundle Price',
                                help='Total price for all bundle items combined.')
    date_from = fields.Date(string='Valid From')
    date_to = fields.Date(string='Valid Until')
    line_ids = fields.One2many('product.bundle.line', 'bundle_id', string='Bundle Products')
    currency_id = fields.Many2one('res.currency',
                                   default=lambda self: self.env.company.currency_id)
    notes = fields.Text(string='Notes')

    @api.constrains('line_ids')
    def _check_min_products(self):
        for bundle in self:
            if len(bundle.line_ids) < 2:
                raise models.ValidationError(
                    _("A bundle must have at least 2 products.")
                )

    def _is_valid_today(self):
        today = fields.Date.context_today(self)
        if self.date_from and today < self.date_from:
            return False
        if self.date_to and today > self.date_to:
            return False
        return True
