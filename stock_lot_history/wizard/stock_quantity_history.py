# -*- coding: utf-8 -*-
from odoo import models, fields, _


class StockQuantityHistory(models.TransientModel):
    _inherit = 'stock.quantity.history'

    display_per_lot = fields.Boolean('Display history per lot')

    def open_table(self):
        self.ensure_one()
        if self.display_per_lot:
            tree_view_id = self.env.ref('stock.view_stock_quant_tree').id
            form_view_id = self.env.ref('stock.view_stock_quant_form').id
            action = {
                'type': 'ir.actions.act_window',
                'views': [(tree_view_id, 'tree'), (form_view_id, 'form')],
                'view_mode': 'tree,form',
                'name': '%s %s' % (_('Stock history at:'), str(self.date)),
                'res_model': 'stock.quant',
                'domain': "[('location_id.usage', '=', 'internal')]",
                'context': dict(
                    self.env.context,
                    search_default_productgroup=1,
                    search_default_Lot_Serial_number=2,
                    search_default_locationgroup=3,
                )
            }
            if self.compute_at_date:
                action['context'] = dict(
                    action['context'],
                    to_date=self.date,
                    display_old_qty=True
                )
            return action
        return super(StockQuantityHistory, self).open_table()
