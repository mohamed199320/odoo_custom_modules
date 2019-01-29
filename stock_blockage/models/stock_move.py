from odoo import models, api
from odoo.exceptions import UserError
from odoo.tools.float_utils import float_compare, float_is_zero


class StockMove(models.Model):
    _inherit = 'stock.move'

    def _prepare_move_line_vals(self, quantity=None, reserved_quant=None):
        move_line_values = self._context.get('blocked_move_line_values') or self._context.get(
            'unlocked_move_line_values')
        if move_line_values:
            if any(line.product_id.id == move_line_values.get('product_id') and line.lot_id.id == move_line_values.get(
                    'lot_id') and line.product_uom_qty == move_line_values.get(
                'product_uom_qty') and line.location_id.id == move_line_values.get(
                'location_id') and line.location_dest_id.id == move_line_values.get('location_dest_id') for line in
                   self.mapped('move_line_ids')):
                return False
            return move_line_values
        elif self._context.get('total_block'):
            warehouse_id = self.env['stock.warehouse'].browse(self._context.get('blocked_warehouse_id'))
            lot_id = self.env['stock.production.lot'].browse(self._context.get('blocked_lot_id'))
            quants = self.env['stock.quant']._gather(
                product_id=lot_id.product_id,
                location_id=warehouse_id.view_location_id,
                lot_id=lot_id,
            )
            vals_list = []
            for quant in quants:
                vals = super(StockMove, self)._prepare_move_line_vals(quantity=quantity, reserved_quant=quant)
                vals['qty_done'] = vals['product_uom_qty']
                vals_list.append(vals)
            return vals_list
        return super(StockMove, self)._prepare_move_line_vals(quantity=quantity, reserved_quant=reserved_quant)

    def _update_reserved_quantity(self, need, available_quantity, location_id, lot_id=None, package_id=None,
                                  owner_id=None, strict=True):

        self.ensure_one()
        move_line_values = self._context.get('blocked_move_line_values') or self._context.get(
            'unlocked_move_line_values')
        lot = move_line_values.get('lot_id') if move_line_values else self._context.get('blocked_lot_id')
        if lot:
            if not lot_id:
                lot_id = self.env['stock.production.lot'].browse(lot)
            if not package_id:
                package_id = self.env['stock.quant.package']
            if not owner_id:
                owner_id = self.env['res.partner']
            taken_quantity = min(available_quantity, need)
            if not strict:
                taken_quantity_move_uom = self.product_id.uom_id._compute_quantity(taken_quantity, self.product_uom,
                                                                                   rounding_method='DOWN')
                taken_quantity = self.product_uom._compute_quantity(taken_quantity_move_uom, self.product_id.uom_id,
                                                                    rounding_method='HALF-UP')
            quants = []
            if self.product_id.tracking == 'serial':
                rounding = self.env['decimal.precision'].precision_get('Product Unit of Measure')
                if float_compare(taken_quantity, int(taken_quantity), precision_digits=rounding) != 0:
                    taken_quantity = 0
            try:
                if not float_is_zero(taken_quantity, precision_rounding=self.product_id.uom_id.rounding):
                    quants = self.env['stock.quant']._update_reserved_quantity(
                        self.product_id, location_id, taken_quantity, lot_id=lot_id,
                        package_id=package_id, owner_id=owner_id, strict=strict
                    )
            except UserError:
                taken_quantity = 0
            for reserved_quant, quantity in quants:
                to_update = self.move_line_ids.filtered(lambda m: m.product_id.tracking != 'serial' and
                                                                  m.location_id.id == reserved_quant.location_id.id and m.lot_id.id == reserved_quant.lot_id.id and m.package_id.id == reserved_quant.package_id.id and m.owner_id.id == reserved_quant.owner_id.id)
                if not to_update:
                    if self.product_id.tracking == 'serial':
                        for i in range(0, int(quantity)):
                            self.env['stock.move.line'].create(
                                self._prepare_move_line_vals(quantity=1, reserved_quant=reserved_quant))
                    else:
                        self.env['stock.move.line'].create(
                            self._prepare_move_line_vals(quantity=quantity, reserved_quant=reserved_quant))
            return taken_quantity
        return super(StockMove, self)._update_reserved_quantity(
            need=need,
            available_quantity=available_quantity,
            location_id=location_id,
            lot_id=lot_id,
            package_id=package_id,
            owner_id=owner_id,
            strict=strict
        )


class StockMoveLine(models.Model):
    _inherit = 'stock.move.line'

    @api.model_create_multi
    def create(self, vals_list):
        if not vals_list:
            return
        return super(StockMoveLine, self).create(vals_list)
