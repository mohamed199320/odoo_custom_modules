from odoo import models, fields


class StockPicking(models.Model):
    _inherit = 'stock.picking'

    def get_default_picking_type(self):
        if self._context.get("development_consumption"):
            return self.env.ref("control_quality.development_consumption_picking")
        elif self._context.get("laboratory_consumption"):
            return self.env.ref("control_quality.laboratory_consumption_picking")
        elif self._context.get("liberation_pf"):
            return self.env.ref("stock_liberation.liberation_pf")
        elif self._context.get("liberation_mp"):
            return self.env.ref("stock_liberation.liberation_mp")
        elif self._context.get("laboratory_transfer"):
            return self.env.ref("control_quality.laboratory_transfer_picking")
        elif self._context.get("development_transfer"):
            return self.env.ref("control_quality.development_transfer_picking")

    def get_default_location_dest_type(self):
        if self._context.get("laboratory_transfer"):
            return self.env.ref("control_quality.laboratory_transfer_picking").default_location_dest_id
        elif self._context.get("development_transfer"):
            return self.env.ref("control_quality.development_transfer_picking").default_location_dest_id
        return self.env['stock.picking.type'].browse(self._context.get('default_picking_type_id')).default_location_dest_id



    location_dest_id = fields.Many2one(
        'stock.location', "Destination Location",
        default=get_default_location_dest_type,
        readonly=True, required=True,
        states={'draft': [('readonly', False)]}
    )

    picking_type_id = fields.Many2one(
        'stock.picking.type', 'Operation Type',
        required=True,
        readonly=True,
        states={'draft': [('readonly', False)]},
        default=get_default_picking_type
    )
