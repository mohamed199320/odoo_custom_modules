# -*- coding: utf-8 -*-

from odoo import models, fields, api


class SaleOrder(models.Model):
    _inherit = "sale.order"

    is_not_applicable = fields.Boolean('Not applicable')


class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"

    @api.multi
    @api.onchange('product_id')
    def product_id_change_discount(self):
        if self.product_id:
            self.discount = self.product_id.discount

    pph = fields.Float(related='product_id.pph', string='P.PH')
    ppa = fields.Float(related='product_id.ppa', string='PPA')
    shp = fields.Float(related='product_id.shp', string='SHP')
    discount = fields.Float(string='Discount')
    lot_id = fields.Many2one('stock.production.lot', 'Lot', store=True)
    life_date = fields.Datetime('Life Date', store=True, related='lot_id.life_date')

    @api.onchange('product_id')
    @api.depends('product_id')
    def _compute_life_date(self):
        location_id = self.env['stock.warehouse'].browse(self._context.get('default_warehouse_id')).view_location_id
        quants = self.env['stock.quant']._gather(self.product_id, location_id)
        self.lot_id = quants[len(quants) - 1].lot_id if quants else False
