# -*- coding: utf-8 -*-

from odoo import models, fields, api
import pdb


class MrpProduction(models.Model):
    _inherit = 'mrp.production'

    @api.depends('state')
    def _track_lot(self):
        mrp_track_obj = self.env['track.lot']
        mrp_track_lot_obj = self.env['mrp.track.lot']
        for prod in self:
            if prod.state == 'done':
                vals = {
                    'production': prod.id
                }
                track_id = mrp_track_obj.sudo().create(vals)
                prod.track_lot_id = track_id.id
                for move in prod.move_raw_ids:
                    component_lot = move.manual_move_line_ids.mapped(
                        'lot_id').filtered(
                        lambda r: r.product_id == move.product_id)
                    vals = {
                        'track_lot': track_id.id,
                        'component': move.product_id.id,
                        'component_lot': [(6, 0, component_lot.ids)],
                        'st_move': move.id

                    }
                    mrp_track_lot_obj.sudo().create(vals)

    track_lot_id = fields.Many2one('track.lot',
                                   compute='_track_lot',
                                   string="Track Production Lots", store=True)
