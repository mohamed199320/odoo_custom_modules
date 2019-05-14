# -*- coding: utf-8 -*-

from odoo import models, fields, api


class MrpProduction(models.Model):
    _inherit = 'mrp.production'

    @api.depends('state', 'move_raw_ids', 'scrap_ids')
    def _compute_production(self):
        for production in self:
            realisation = sum(production.mapped('finished_move_line_ids.qty_done'))
            rebut = sum(production.mapped('scrap_ids.scrap_qty'))
            production.realisation = realisation
            production.rebut = rebut
            production.total = realisation - rebut

    realisation = fields.Float(
        string='Realisation',
        store=True,
        readonly=True,
        compute='_compute_production',
        track_visibility='always'
    )
    rebut = fields.Float(
        string='Scrap',
        store=True,
        readonly=True,
        compute='_compute_production',
        track_visibility='always'
    )
    total = fields.Float(
        string='Total',
        store=True,
        readonly=True,
        compute='_compute_production',
        track_visibility='always'
    )
