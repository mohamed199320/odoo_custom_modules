# -*- coding:utf-8 -*-

from odoo import models, fields, api, _
from odoo.addons import decimal_precision as dp
from odoo.exceptions import ValidationError


class Production(models.Model):
    _inherit = "mrp.production"

    amm = fields.Float(
        string='A.M.M',
        related="bom_id.amm",
        readonly=True,
        store=True,
        digits=dp.get_precision('Product Price')
    )
    ppa = fields.Float(
        string='P.P.A',
        related="product_id.ppa",
        readonly=True,
        store=True,
        digits=dp.get_precision('Product Price')
    )
    move_raw_ids = fields.One2many(
        'stock.move', 'raw_material_production_id', 'Raw Materials', oldname='move_lines',
        copy=False, states={'done': [('readonly', True)], 'cancel': [('readonly', True)]},
        domain=[('scrapped', '=', False)])
    lot_id = fields.Many2one(
        'stock.production.lot',
        'Produced Lot',
        store=True,
        readonly=True
    )
    lot_life_date = fields.Datetime(
        'Life date',
    )
    lot_production_date = fields.Datetime(
        'Production date',
    )
    transfer_asked_ids = fields.One2many(
        'stock.picking',
        'mrp_production_id',
        string='Asked transfers'
    )
    transfer_asked_count = fields.Integer(
        'Asked transfers count',
        compute="compute_asked_transfers"
    )
    need_transfer = fields.Boolean(
        'Need transfer',
        compute="compute_need_transfer"
    )

    @api.depends('transfer_asked_ids')
    def compute_asked_transfers(self):
        for production in self:
            production.transfer_asked_count = len(production.transfer_asked_ids)

    @api.depends('transfer_asked_ids')
    def compute_need_transfer(self):
        for production in self:
            production.need_transfer = False
            for move in production.move_raw_ids.filtered(lambda m: m.state not in (
                    'assigned', 'done', 'cancel') and (m.product_uom_qty - m.reserved_availability) > 0):
                if not any(move.product_id == m.product_id for m in
                           production.transfer_asked_ids.mapped('move_ids_without_package')):
                    production.need_transfer = True
                    break

    @api.multi
    def action_assign(self):
        move_line_object = self.env['stock.move.line']
        for production in self:
            for move in production.move_raw_ids.filtered(lambda m: m.state not in ('assigned', 'done', 'cancel')):
                product_uom_qty = move.product_uom_qty
                if move.manual_selected_lot_ids:
                    for lot in move.manual_selected_lot_ids:
                        move_line_object.create({
                            'date': fields.datetime.now(),
                            'move_id': move.id,
                            'lot_id': lot.id,
                            'product_id': move.product_id.id,
                            'location_dest_id': production.picking_type_id.default_location_dest_id.id,
                            'location_id': production.picking_type_id.default_location_src_id.id,
                            'production_id': move.raw_material_production_id.id,
                            'workorder_id': move.workorder_id.id,
                            'product_uom_id': move.product_uom.id,
                            'product_uom_qty': product_uom_qty if lot.product_qty > product_uom_qty else lot.product_qty,
                        })
                        product_uom_qty -= lot.product_qty
                        if product_uom_qty <= 0:
                            move.state = 'assigned'
                            break
                    if 0 < product_uom_qty < move.product_uom_qty:
                        move.state = 'partially_available'
                else:
                    move._action_assign()
        return True

    @api.multi
    def action_ask_for_transfer(self):
        picking_ids = []
        picking_object = self.env['stock.picking']
        move_object = self.env['stock.move']
        for production in self:
            move_ids = []
            for move in production.move_raw_ids:
                qty = move.product_uom_qty - move.reserved_availability
                if qty > 0 and not any(
                                move.product_id == m.product_id for m in
                                production.transfer_asked_ids.mapped('move_ids_without_package')):
                    move_id = move_object.create({
                        'name': '/',
                        'state': 'waiting',
                        'company_id': self.env.user.company_id.id,
                        'product_id': move.product_id.id,
                        'product_uom_qty': qty,
                        'product_uom': move.product_id.uom_id.id,
                        'date': fields.datetime.now(),
                        'date_expected': production.date_planned_start,
                        'location_dest_id': production.bom_id.transfer_type_id.default_location_dest_id.id,
                        'location_id': production.bom_id.transfer_type_id.default_location_src_id.id,
                    })
                    move_ids.append(move_id)
            if move_ids:
                picking_id = picking_object.create({
                    'company_id': self.env.user.company_id.id,
                    'location_dest_id': production.bom_id.transfer_type_id.default_location_src_id.id,
                    'location_id': production.bom_id.transfer_type_id.default_location_dest_id.id,
                    'picking_type_id': production.bom_id.transfer_type_id.id,
                    'mrp_production_id': production.id,
                    'origin': production.name
                })

                for move in move_ids:
                    move.picking_id = picking_id

                picking_id.action_confirm()
                picking_id.action_assign()
                picking_ids.append(picking_id.id)

    @api.onchange('lot_life_date')
    def on_lot_life_date(self):
        if self.lot_id:
            self.lot_id.life_date = self.lot_life_date

    @api.multi
    def action_open_transfer_list(self):
        tree_view = self.env.ref('stock.vpicktree')
        form_view = self.env.ref('stock.view_picking_form')
        return {
            'name': _('Picking'),
            'view_mode': 'tree,form',
            'res_model': 'stock.picking',
            'domain': [('id', 'in', self.mapped('transfer_asked_ids.id'))],
            'view_id': False,
            'views': [
                (tree_view.id, 'tree'),
                (form_view.id, 'form'),
            ],
            'type': 'ir.actions.act_window',
        }

    @api.model
    def create(self, vals_list):
        product_id = self.env['product.product'].browse(vals_list['product_id'])
        if product_id.tracking == 'lot':
            sequence_id = product_id.produced_lot_sequence_id or product_id.categ_id.produced_lot_sequence_id
            if not sequence_id:
                raise ValidationError(
                    _('You must setup the produced lot sequence on the product (%s) form.') % product_id.name
                )
            lot_id = self.env['stock.production.lot'].create({
                'name': sequence_id.next_by_id(),
                'product_id': product_id.id,
                'life_date': vals_list.get('lot_life_date')
            })
            vals_list['lot_id'] = lot_id.id
        return super(Production, self).create(vals_list)

    @api.multi
    def _generate_workorders(self, exploded_boms):
        workorders = super(Production, self)._generate_workorders(exploded_boms)
        if self.lot_id:
            workorders.filtered(lambda work: not work.final_lot_id).write({
                'final_lot_id': self.lot_id.id
            })
        return workorders
