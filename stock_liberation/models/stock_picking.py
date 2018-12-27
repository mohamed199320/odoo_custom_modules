from odoo import fields, api, _, models


class StockPicking(models.Model):
    _inherit = 'stock.picking'

    is_liberation_operation = fields.Boolean('is liberation operation',
                                             related="picking_type_id.is_liberation_operation",
                                             store=True)

    def get_default_picking_type(self):
        if self._context.get("liberation_pf"):
            return self.env.ref("stock_liberation.liberation_pf")

        elif self._context.get("liberation_mp"):
            return self.env.ref("stock_liberation.liberation_mp")

    picking_type_id = fields.Many2one(
        'stock.picking.type', 'Operation Type',
        required=True,
        readonly=True,
        states={'draft': [('readonly', False)]},
        default=get_default_picking_type
    )


class PickingType(models.Model):
    _inherit = 'stock.picking.type'

    is_liberation_operation = fields.Boolean('is liberation operation')
