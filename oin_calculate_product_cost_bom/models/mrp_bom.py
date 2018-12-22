# -*- encoding: utf-8 -*-
# Part of Odoo IT now.See LICENSE file for full copyright and licensing details
import odoo.addons.decimal_precision as dp
from odoo import fields, models, api


class MrpBom(models.Model):
    _inherit = 'mrp.bom'

    total_bom_cost = fields.Float(compute='_compute_bom_cost',
                                  string="Total BOM Cost")

    @api.depends('bom_line_ids.product_qty', 'bom_line_ids.cost_unit',
                 'bom_line_ids.product_uom_id')
    def _compute_bom_cost(self):
        for bom in self:
            bom.update(
                {'total_bom_cost': sum([
                    (line.cost_unit * line.product_qty
                     ) * (line.product_uom_id.factor or 1
                          ) for line in bom.bom_line_ids])}
            )


class MrpBomLine(models.Model):
    _inherit = 'mrp.bom.line'

    cost_unit = fields.Float(
        string='Unit Cost',
        digits=dp.get_precision('Product Price'),
        default=0.0,
        compute='_get_product_cost',
        inverse='_get_product_cost_inverse',
        store=True

    )
    cost_total = fields.Float(
        compute='_compute_cost',
        string='Total Cost',
        readonly=True,
        store=True
    )

    @api.multi
    @api.depends('product_id.standard_price')
    def _get_product_cost(self):
        for rec in self:
            rec.cost_unit = rec.product_id.standard_price

    def _get_product_cost_inverse(self):
        """
        Does nothing, but required to be able to set also manually the unit
        price if needed
        """
        pass

    @api.depends('product_qty', 'cost_unit')
    def _compute_cost(self):
        for line in self:
            line.update({
                'cost_total': line.cost_unit * line.product_qty
            })
