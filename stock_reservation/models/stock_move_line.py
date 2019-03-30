# -*- coding: utf-8 -*-

from odoo import models, api


class StockMoveLine(models.Model):
    _inherit = "stock.move.line"

    @api.model
    def create(self, vals_list):
        mls = super(StockMoveLine, self).create(vals_list)
        if not self.env.context.get('dont_reserve_at_create'):
            import pdb
            pdb.set_trace()
            for move in mls.filtered(lambda m: m.move_id.state not in ["draft", "cancel", "done"]):
                if move.product_uom_qty:
                    self.env['stock.quant']._update_reserved_quantity(
                        move.product_id,
                        move.location_id,
                        move.product_uom_qty,
                        lot_id=move.lot_id,
                        package_id=move.package_id,
                        owner_id=move.owner_id,
                        strict=True
                    )
        return mls


class StockMove(models.Model):
    _inherit = "stock.move"

    def _action_assign(self):
        return super(StockMove, self.with_context(dont_reserve_at_create = True))._action_assign()
