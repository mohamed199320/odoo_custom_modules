# -*- encoding: utf-8 -*-
# Part of Odoo IT now.See LICENSE file for full copyright and licensing details
from odoo import fields, models, api, _
import odoo.addons.decimal_precision as dp


class ProductProduct(models.Model):
    _inherit = "product.product"

    bom_cost = fields.Float(
        'BOM Cost',
        digits=dp.get_precision('Product Price'),
        groups="base.group_user", compute="_compute_bom_cost")

    def _compute_bom_cost(self):
        for product in self:
            product.bom_cost = sum(self.env['mrp.bom'].search(
                [('product_id', '=', product.id)]).mapped('total_bom_cost'))


class ProductTemplate(models.Model):
    _inherit = "product.template"

    bom_cost = fields.Float(
        'BOM Cost', compute='_compute_bom_cost',
        inverse='_set_bom_cost', search='_search_bom_cost',
        digits=dp.get_precision('Product Price'), groups="base.group_user")

    @api.depends('product_variant_ids', 'product_variant_ids.bom_cost')
    def _compute_bom_cost(self):
        unique_variants = self.filtered(
            lambda template: len(template.product_variant_ids) == 1)
        for template in unique_variants:
            if not template.product_variant_ids.bom_cost:
                template.bom_cost = sum(self.env['mrp.bom'].search(
                    [('product_tmpl_id', '=', template.id)]).mapped(
                    'total_bom_cost'))
            else:
                template.bom_cost = template.product_variant_ids.bom_cost
        for template in (self - unique_variants):
            template.bom_cost = 0.0

    @api.one
    def _set_bom_cost(self):
        if len(self.product_variant_ids) == 1:
            self.product_variant_ids.bom_cost = self.bom_cost

    def _search_bom_price(self, operator, value):
        products = self.env['product.product'].search(
            [('bom_cost', operator, value)], limit=None)
        return [('id', 'in', products.mapped('product_tmpl_id').ids)]
