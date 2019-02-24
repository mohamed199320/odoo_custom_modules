# -*- coding:utf-8 -*-

from odoo import models, fields, api, _


class StockMoveLine(models.Model):
    _inherit = 'stock.move.line'

    def create(self, vals_list):
        if not vals_list.get('product_uom_id'):
            vals_list['product_uom_id'] = self.env['product.product'].browse(vals_list.get('product_id')).uom_id.id
        return super(StockMoveLine, self).create(vals_list)
