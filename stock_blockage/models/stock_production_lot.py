from odoo import api, _, models, fields
from odoo.exceptions import UserError


class StockProductionLot(models.Model):
    _inherit = 'stock.production.lot'

    blocked_quantity = fields.Float(
        'Blocked Quantity',
        compute='compute_blocked_and_available_quantities'
    )
    available_quantity = fields.Float(
        'Available Quantity',
        compute='compute_blocked_and_available_quantities'
    )

    def compute_blocked_and_available_quantities(self):
        quants = self.env['stock.quant']
        block_location = self.env.ref('stock_blockage.stock_blocked_location')
        for lot in self:
            lot.blocked_quantity = quants._get_available_quantity(
                product_id=lot.product_id,
                lot_id=lot,
                location_id=block_location
            )
            lot.available_quantity = lot.product_qty - lot.blocked_quantity

    @api.multi
    def action_lock(self):
        if self.product_qty <= 0:
            raise UserError(
                _('No quantity available on this lot.')
            )
        return {
            'name': _('Lot lock'),
            'view_mode': 'form',
            'res_model': 'lot.lock.wizard',
            'view_id': False,
            'views': [
                (self.env.ref('stock_blockage.lot_lock_wizard_form_view').id, 'form'),
            ],
            'target': 'new',
            'type': 'ir.actions.act_window',
            'context': {
                'default_lot_id': self.id
            }
        }

    @api.multi
    def action_unlock(self):
        if self.blocked_quantity <= 0:
            raise UserError(
                _('Not locked quantity on this lot.')
            )
        return {
            'name': _('Lot Unlock'),
            'view_mode': 'form',
            'res_model': 'lot.unlock.wizard',
            'view_id': False,
            'views': [
                (self.env.ref('stock_blockage.lot_unlock_wizard_form_view').id, 'form'),
            ],
            'target': 'new',
            'type': 'ir.actions.act_window',
            'context': {
                'default_lot_id': self.id,
                'default_quantity': self.blocked_quantity,
                'default_locked_quantity': self.blocked_quantity,
            }
        }
