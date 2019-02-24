# -*- coding:utf-8 -*-

from odoo import models, api


class StockMoveLine(models.Model):
    _inherit = 'stock.move.line'

    @api.model
    def create(self, vals_list):
        if not vals_list.get('product_uom_id'):
            vals_list['product_uom_id'] = self.env['product.product'].browse(vals_list.get('picking_type_id')).uom_id.id
        return super(StockMoveLine, self).create(vals_list)


class StockPicking(models.Model):
    _inherit = 'stock.picking'

    @api.model
    def create(self, vals_list):
        picking_type_id = self.env['stock.picking.type'].browse(vals_list.get('picking_type_id'))
        if picking_type_id:
            if not vals_list.get('location_id'):
                vals_list['location_id'] = picking_type_id.default_location_src_id.id
                if not vals_list.get('location_dest_id'):
                    vals_list['location_dest_id'] = picking_type_id.default_location_dest_id.id
        return super(StockMoveLine, self).create(vals_list)
