# -*- coding:utf-8 -*-

from odoo import models, fields, api, _


class StockMove(models.Model):
    _inherit = "stock.move"

    manual_selected_lot_ids = fields.Many2many(
        'stock.production.lot',
        string='Reserved Lots',
        store=True,
        readonly=False,
        compute='compute_selected_lot_ids'
    )
    manual_move_line_ids = fields.One2many(
        'stock.move.line',
        'move_id'
    )

    product_display_name = fields.Char(
        string='Product',
        compute="compute_product_display_name",
        readonly=True,
    )

    @api.depends('product_id')
    def compute_product_display_name(self):
        for move in self:
            if move.product_id:
                move.product_display_name = '%s %s %s' % (
                    '[%s]' % move.product_id.default_code if move.product_id.default_code else '',
                    move.product_id.name,
                    ('(%s)' % move.product_id.attribute_value_ids[0].name) if move.product_id.attribute_value_ids else '',
                )
            else:
                move.product_display_name = False

    @api.onchange('active_move_line_ids')
    @api.depends('active_move_line_ids')
    def compute_selected_lot_ids(self):
        for move in self:
            lot_ids = move.active_move_line_ids.mapped('lot_id')
            if lot_ids:
                move.manual_selected_lot_ids = lot_ids

    def action_show_details(self):
        view_id = self._context.get('view_id')
        if view_id:
            view = self.env.ref(view_id)
            return {
                'name': _('Detailed Operations'),
                'type': 'ir.actions.act_window',
                'view_type': 'form',
                'view_mode': 'form',
                'res_model': 'stock.move',
                'views': [(view.id, 'form')],
                'view_id': view.id,
                'target': 'new',
                'res_id': self.id,
                'context': dict(
                    self.env.context,
                    show_lots_m2o=self.has_tracking != 'none' and (
                            self.picking_type_id.use_existing_lots or self.state == 'done' or self.origin_returned_move_id.id),
                    # able to create lots, whatever the value of ` use_create_lots`.
                    show_lots_text=self.has_tracking != 'none' and self.picking_type_id.use_create_lots and not self.picking_type_id.use_existing_lots and self.state != 'done' and not self.origin_returned_move_id.id,
                    show_source_location=self.location_id.child_ids and self.picking_type_id.code != 'incoming',
                    show_destination_location=self.location_dest_id.child_ids and self.picking_type_id.code != 'outgoing',
                    show_package=not self.location_id.usage == 'supplier',
                    show_reserved_quantity=self.state != 'done'
                ),
            }
        return super(StockMove, self).action_show_details()
