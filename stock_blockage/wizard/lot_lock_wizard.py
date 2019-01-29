# -*- coding: utf-8 -*-

from odoo import models, fields, api, _
from odoo.exceptions import UserError


class LotBlockageWizard(models.TransientModel):
    _name = 'lot.lock.wizard'

    blockage_type = fields.Selection(
        [('total', 'Total'), ('partial', 'Partial')],
        'Lock Type',
        default='partial'
    )
    lot_id = fields.Many2one(
        'stock.production.lot',
        'Lot'
    )
    product_id = fields.Many2one(
        'product.product',
        'Product',
        related='lot_id.product_id'
    )
    location_id = fields.Many2one(
        'stock.location',
        'Location'
    )
    warehouse_id = fields.Many2one(
        'stock.warehouse',
        'Warehouse'
    )
    quantity = fields.Float(
        'Quantity to lock'
    )
    available_quantity = fields.Float(
        'Available Quantity',
        compute='compute_available_qty'
    )
    description = fields.Char(
        'Description'
    )
    reserved_line_ids = fields.Many2many(
        'stock.quant.reserved.line',
        string='Reserved quantities',
        compute='compute_reserved_quantities'
    )

    @api.onchange('blockage_type')
    def on_blockage_type_change(self):
        self.location_id = self.warehouse_id = False
        self.quantity = self.available_quantity = 0

    @api.onchange('location_id', 'warehouse_id', 'lot_id')
    @api.depends('location_id', 'warehouse_id', 'lot_id')
    def compute_reserved_quantities(self):
        self.ensure_one()
        if self.lot_id and (self.location_id or self.warehouse_id):
            quants = self.env['stock.quant']._gather(
                    product_id=self.lot_id.product_id,
                    location_id=self.warehouse_id.view_location_id if self.blockage_type == 'total' else self.location_id,
                    lot_id=self.lot_id,
                )
            self.reserved_line_ids = quants.mapped('reserved_line_ids')

    @api.onchange('location_id', 'warehouse_id')
    @api.depends('location_id', 'warehouse_id')
    def compute_available_qty(self):
        if self.location_id or self.warehouse_id:
            quant_object = self.env['stock.quant']
            location = self.location_id or self.warehouse_id.view_location_id
            if location:
                self.available_quantity = quant_object._get_available_quantity(
                    product_id=self.product_id,
                    lot_id=self.lot_id,
                    location_id=location,
                    strict=(self.blockage_type == 'partial')
                )
            else:
                self.available_quantity = 0

    @api.multi
    def action_lock(self):
        self.ensure_one()
        quant_object = self.env['stock.quant']
        location = self.location_id or self.warehouse_id.view_location_id
        available_quantity = 0
        if location:
            available_quantity = quant_object._get_available_quantity(
                product_id=self.product_id,
                lot_id=self.lot_id,
                location_id=location,
                strict=(self.blockage_type == 'partial')
            )
        if available_quantity <= 0:
            raise UserError(
                _('No quantity available on this lot.')
            )
        if self.blockage_type == 'partial':
            if self.quantity == 0:
                raise UserError(
                    _('Please enter the quantity you want to block.')
                )
            if self.quantity > self.available_quantity:
                raise UserError(
                    _('The quantity you want to block (%s) is unavailable on %s.') % (
                        self.quantity, self.location_id.display_name)
                )

        blockage_operation = self.env.ref('stock_blockage.blocked_stock')
        now = fields.datetime.now()
        location_src_id = self.warehouse_id.view_location_id if self.blockage_type == 'total' else self.location_id
        picking = {
            'picking_type_id': blockage_operation.id,
            'location_id': location_src_id.id,
            'location_dest_id': blockage_operation.default_location_dest_id.id,
            'scheduled_date': now,
            'company_id': self.env.user.company_id.id,
            'move_type': 'direct',
            'origin': self.description or '%s (%s) - %s' % (self.lot_id.name, self.product_id.display_name, _('LOCK'))
        }
        picking = self.env['stock.picking'].create(picking)
        move = {
            'product_id': self.product_id.id,
            'product_uom_qty': available_quantity if self.blockage_type == 'total' else self.quantity,
            'location_id': location_src_id.id,
            'location_dest_id': blockage_operation.default_location_dest_id.id,
            'date_expected': now,
            'date': now,
            'picking_id': picking.id,
            'picking_type_id': blockage_operation.id,
            'company_id': self.env.user.company_id.id,
            'name': self.description or self.product_id.name,
            'product_uom': self.product_id.uom_id.id,
            'procure_method': 'make_to_stock'
        }
        move = self.env['stock.move'].create(move)
        move_line = {
            'product_id': self.product_id.id,
            'product_uom_id': self.product_id.uom_id.id,
            'product_uom_qty': available_quantity if self.blockage_type == 'total' else self.quantity,
            'qty_done': available_quantity if self.blockage_type == 'total' else self.quantity,
            'location_id': location_src_id.id,
            'location_dest_id': blockage_operation.default_location_dest_id.id,
            'date_expected': now,
            'date': now,
            'move_id': move.id,
            'lot_id': self.lot_id.id,
            'picking_id': picking.id,
        }
        picking.with_context(dict(self._context,
                                  blocked_move_line_values=move_line if self.blockage_type == 'partial' else False,
                                  total_block=(self.blockage_type == 'total'),
                                  blocked_lot_id=self.lot_id.id,
                                  blocked_warehouse_id=self.warehouse_id.id,
                                  )
                             ).action_assign()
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
