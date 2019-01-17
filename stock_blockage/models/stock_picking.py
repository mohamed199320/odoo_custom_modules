from odoo import fields, api, models


class StockPicking(models.Model):
    _inherit = 'stock.picking'

    picking_type_id = fields.Many2one(
        'stock.picking.type', 'Operation Type',
        required=True,
        readonly=True,
        states={'draft': [('readonly', False)]},
    )
    picking_type_id_ref = fields.Char(
        'Picking type ref',
        readonly=True
    )

    @api.onchange('picking_type_id_ref')
    def on_picking_type_id_ref_change(self):
        if self.picking_type_id_ref:
            self.picking_type_id = self.env.ref(self.picking_type_id_ref)

    @api.onchange('picking_type_id', 'partner_id')
    def onchange_picking_type(self):
        super(StockPicking, self).onchange_picking_type()
        if self._context.get("blocked"):
            self.location_id = False
        if self._context.get("block_release"):
            self.location_dest_id = False

    @api.onchange('picking_type_id')
    def _onchange_picking_location(self):
        res = {}
        locations = [self.env.ref("stock_liberation.liberation_pf_location").id,
                     self.env.ref("stock_liberation.liberation_mp_location").id
                     ]
        if self.picking_type_id == self.env.ref('stock_blockage.blocked_stock'):
            res['domain'] = {'location_id': [('id', 'in', locations)]}

        elif self.picking_type_id == self.env.ref('stock_blockage.blocked_stock_liberation'):
            res['domain'] = {'location_dest_id': [('id', 'in', locations)]}

        return res
