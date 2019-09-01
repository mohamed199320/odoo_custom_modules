# -*- coding: utf-8 -*-

from odoo import models, fields


class TrackLot(models.Model):
    _name = "track.lot"
    _description = "track lot"

    track_lot_line = fields.One2many('mrp.track.lot', 'track_lot',
                                     string='Track lot', copy=False,
                                     auto_join=True)
    production = fields.Many2one('mrp.production', 'Production')


class MrpTrackLot(models.Model):
    _name = "mrp.track.lot"
    _description = "mrp track lot"

    track_lot = fields.Many2one('track.lot', 'track lot')
    component = fields.Many2one('product.product', 'Component')
    component_lot = fields.Many2many('stock.production.lot',
                                     string='Component Lot')
    st_move = fields.Many2one('stock.move', 'Stock Move')

    product = fields.Many2one('product.product',
                              related='track_lot.production.product_id',
                              string='Final Product', store=True)
    product_categ = fields.Many2one('product.category',
                                    related='product.categ_id',
                                    string='Category', store=True)
    product_name = fields.Char(related='product_categ.name',
                                    string='Category', store=True)
    product_lot = fields.Many2one('stock.production.lot',
                                  related='track_lot.production.lot_id',
                                  string='Final Product Lot', store=True)
    production = fields.Many2one('mrp.production',
                                 related='track_lot.production',
                                 string='Production', store=True)
