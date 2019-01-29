# -*- coding: utf-8 -*-

from odoo import models, fields, api, _
from odoo.exceptions import UserError


class LotUnlockWizard(models.TransientModel):
    _name = 'lot.unlock.wizard'

    lot_id = fields.Many2one(
        'stock.production.lot',
        'Lot'
    )
    location_id = fields.Many2one(
        'stock.location',
        'Destination Location',
        required=True
    )
    # location_id = fields.Many2one(
    #     'stock.location',
    #     'Destination Location',
    #     required=True, domain=lambda self: [('id', 'in', [self.env.ref("stock_liberation.liberation_pf_location").id,
    #                                                       self.env.ref("stock_liberation.liberation_mp_location").id])]
    # )
    product_id = fields.Many2one(
        'product.product',
        'Product',
        related='lot_id.product_id'
    )
    quantity = fields.Float(
        'Quantity to unlock', required=True
    )
    locked_quantity = fields.Float(
        'Locked Quantity',
        compute='compute_available_qty'
    )

    @api.onchange('lot_id')
    @api.depends('lot_id')
    def compute_available_qty(self):
        if self.lot_id:
            quant_object = self.env['stock.quant']
            location = self.env.ref('stock_blockage.stock_blocked_location')
            self.locked_quantity = quant_object._get_available_quantity(
                product_id=self.lot_id.product_id,
                lot_id=self.lot_id,
                location_id=location,
            )
        else:
            self.locked_quantity = 0

    @api.multi
    def action_unlock(self):
        self.ensure_one()

        if self.locked_quantity <= 0:
            raise UserError(
                _('Not locked quantity on this lot.')
            )

        if self.quantity == 0:
            raise UserError(
                _('Please enter the quantity you want to unlock.')
            )
        if self.quantity > self.locked_quantity:
            raise UserError(
                _('The quantity you want to unlock (%s) is heigher than the locked quantity (%s).') % (
                    self.quantity, self.locked_quantity)
            )

        unlock_operation = self.env.ref('stock_blockage.blocked_stock_liberation')
        now = fields.datetime.now()
        location_src_id = unlock_operation.default_location_src_id
        picking = {
            'picking_type_id': unlock_operation.id,
            'location_id': location_src_id.id,
            'location_dest_id': self.location_id.id,
            'scheduled_date': now,
            'company_id': self.env.user.company_id.id,
            'move_type': 'direct',
            'origin': '%s (%s) - %s' % (self.lot_id.name, self.product_id.display_name, _('UNLOCK'))
        }
        picking = self.env['stock.picking'].create(picking)
        move = {
            'product_id': self.product_id.id,
            'product_uom_qty': self.quantity,
            'location_id': location_src_id.id,
            'location_dest_id': self.location_id.id,
            'date_expected': now,
            'date': now,
            'picking_id': picking.id,
            'picking_type_id': unlock_operation.id,
            'company_id': self.env.user.company_id.id,
            'name': self.product_id.name,
            'product_uom': self.product_id.uom_id.id,
            'procure_method': 'make_to_stock'
        }
        move = self.env['stock.move'].create(move)
        move_line = {
            'product_id': self.product_id.id,
            'product_uom_id': self.product_id.uom_id.id,
            'product_uom_qty': self.quantity,
            'qty_done': self.quantity,
            'location_id': location_src_id.id,
            'location_dest_id': self.location_id.id,
            'date_expected': now,
            'date': now,
            'move_id': move.id,
            'lot_id': self.lot_id.id,
            'picking_id': picking.id,
        }
        picking.with_context(dict(self._context, unlocked_move_line_values=move_line)).action_assign()
        picking.action_done()
        return {
            'name': self.lot_id.name,
            'view_mode': 'form',
            'res_model': 'stock.production.lot',
            'view_id': False,
            'views': [
                (self.env.ref(self._context.get('lot_view_id')).id, 'form'),
            ],
            'type': 'ir.actions.act_window',
        }
