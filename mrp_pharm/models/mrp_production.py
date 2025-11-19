# -*- coding:utf-8 -*-

from odoo import models, fields, api, _
from odoo.addons import decimal_precision as dp
from odoo.exceptions import ValidationError
from odoo.tools.float_utils import float_is_zero


class Production(models.Model):
    _inherit = "mrp.production"

    amm = fields.Float(
        string='Lot size',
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
    lot_name = fields.Char('Produced Lot')
    lot_life_date = fields.Datetime(
        'Life date',
    )

    @api.one
    @api.constrains('lot_life_date')
    def _update_date(self):
        self.lot_id.life_date=self.lot_life_date

    real_produced_qty = fields.Float(
        'Produced quantity',
        digits=dp.get_precision('Product Unit of Measure'),
        default=1.0,
        readonly=True,
        compute="compute_real_produced_qty",
        store=True,
        track_visibility='onchange',
        states={'done': [('readonly', True)]}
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

    unreserve_visible = fields.Boolean(
        'Allowed to Unreserve Inventory', compute='_compute_unreserve_visible',
        store=True,
        help='Technical field to check when we can unreserve')

    @api.depends('finished_move_line_ids', 'scrap_ids')
    def compute_real_produced_qty(self):
        for production in self:
            qty = sum(production.finished_move_line_ids.mapped('qty_done')) \
                  - sum(production.scrap_ids.mapped('scrap_qty'))
            production.real_produced_qty = qty if qty >= 0 else 0

    @api.onchange('product_qty')
    def on_product_qty_change(self):
        self.real_produced_qty = self.product_qty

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
        for production in self:
            for move in production.move_raw_ids.filtered(lambda m: m.state not in ('assigned', 'done', 'cancel')):
                if move.manual_move_line_ids:
                    move.state = 'assigned'
                    for line in move.manual_move_line_ids:
                        taken_quantity = line.product_uom_qty
                        if not float_is_zero(taken_quantity, precision_rounding=self.product_id.uom_id.rounding):
                            self.env['stock.quant']._update_reserved_quantity(
                                move.product_id,
                                line.location_id,
                                taken_quantity,
                                lot_id=line.lot_id,
                                strict=True
                            )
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
                    transfer = production.bom_id.transfer_type_id
                    if not (transfer.default_location_dest_id and transfer.default_location_dest_id):
                        raise ValidationError(_(
                            'Please setup the transfer type on the bill of material (%s) configuration then try again.'
                            % (production.bom_id.code or production.bom_id.product_id.name)
                        ))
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
                    'location_dest_id': production.bom_id.transfer_type_id.default_location_dest_id.id,
                    'location_id': production.bom_id.transfer_type_id.default_location_src_id.id,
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
            lot_name = vals_list.get('lot_life_date')
            if lot_name:
                lot_id = self.env['stock.production.lot'].create({
                    'name': vals_list.get('lot_name'),
                    'product_id': product_id.id,
                    'life_date': lot_name
                })
                vals_list['lot_id'] = lot_id.id
        record = super(Production, self).create(vals_list)
        picking_type_id = record.product_id.categ_id.production_picking_type_id
        if picking_type_id:
            record.write({
                'picking_type_id': picking_type_id.id,
                'location_dest_id': picking_type_id.default_location_dest_id.id,
            })
        return record

    @api.multi
    def _generate_workorders(self, exploded_boms):
        workorders = super(Production, self)._generate_workorders(exploded_boms)
        if self.lot_id:
            workorders.filtered(lambda work: not work.final_lot_id).write({
                'final_lot_id': self.lot_id.id
            })
        return workorders

    @api.multi
    def post_inventory(self):
        for order in self:
            moves_to_finish = order.move_finished_ids.filtered(lambda x: x.state not in ('done', 'cancel'))
            moves_to_finish.mapped('move_line_ids').filtered(lambda line: line.lot_id == order.lot_id).update({
                'qty_done': order.real_produced_qty
            })
            order.move_raw_ids.mapped('active_move_line_ids').filtered(lambda m: not m.lot_produced_id).write({
                'lot_produced_id': order.lot_id.id
            })
        return super(Production, self).post_inventory()

    @api.multi
    def unreserve_confirmed_orders(self):
        orders = self.filtered(lambda order: order.state == 'confirmed')
        for order in orders:
            try:
                order.do_unreserve()
            except:
                pass
        return True

    @api.onchange('product_id')
    def on_product_change(self):
        picking_type_id = self.product_id.categ_id.production_picking_type_id
        if picking_type_id:
            self.picking_type_id = picking_type_id

    @api.multi
    @api.depends('workorder_ids.state', 'move_finished_ids', 'is_locked')
    def _get_produced_qty(self):
        for production in self:
            done_moves = production.move_finished_ids.filtered(lambda x: x.state != 'cancel' and x.product_id.id == production.product_id.id)
            qty_produced = sum(done_moves.mapped('quantity_done'))
            wo_done = True
            if any([x.state not in ('done', 'cancel') for x in production.workorder_ids]):
                wo_done = False
            production.check_to_done = production.is_locked and done_moves and (production.state not in ('done', 'cancel')) and wo_done
            production.qty_produced = qty_produced
        return True
