# -*- coding:utf-8 -*-

from odoo import models, api


class StockProductionLot(models.Model):
    _inherit = 'stock.production.lot'

    @api.model
    def _search(self, args, offset=0, limit=None, order=None, count=False, access_rights_uid=None):
        context = self.env.context
        if context.get('production'):
            results = super(StockProductionLot, self)._search(args=args)
            quant_object = self.env['stock.quant']
            product_id = self.env['product.product'].browse(context.get('production_product_id'))
            location_id = self.env['stock.location'].browse(context.get('production_location_id'))
            lot_ids = self.env['stock.production.lot'].browse(results)
            return lot_ids.filtered(
                lambda lot: lot.expiry_state not in ['expired', 'to_remove'] and quant_object._get_available_quantity(
                    product_id=product_id,
                    location_id=location_id,
                    lot_id=lot) > 0
            ).ids
        return super(StockProductionLot, self)._search(
            args=args,
            offset=offset,
            limit=limit,
            order=order,
            count=count,
            access_rights_uid=access_rights_uid
        )
