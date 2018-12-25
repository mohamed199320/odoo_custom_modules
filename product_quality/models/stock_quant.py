# -*- coding: utf-8 -*-

from odoo import models, fields, api, _


class StockQuant(models.Model):
    _inherit = "stock.quant"

    expiry_state = fields.Selection(
        selection=[('expired', 'Expired'),
                   ('alert', 'In alert'),
                   ('normal', 'Normal'),
                   ('to_remove', 'To remove'),
                   ('best_before', 'After the best before')],
        string="Expiry State",
        compute="get_lot_state",
        store=True,
    )

    usage = fields.Selection(related='location_id.usage', store=True, string='Usage')
    dci_id = fields.Many2one('product.dci', related="product_id.dci", store=True, string='D.C.I')
    categ_id = fields.Many2one('product.category', related="product_id.categ_id", store=True)
    product_tmpl_id = fields.Many2one('product.template', related="product_id.product_tmpl_id", store=True)
    type = fields.Char('product.type_id', related="product_id.type_id", store=True, string='Type')

    @api.multi
    @api.depends('lot_id.life_date')
    def get_lot_state(self):
        for quant in self:
            quant.expiry_state = self.env['stock.production.lot']._get_status(quant.mapped('lot_id'))
