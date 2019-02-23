# -*- coding: utf-8 -*-

from odoo import models, fields, api


class StockQuant(models.Model):
    _inherit = "stock.quant"

    expiry_state = fields.Selection(
        selection=[('expired', 'Expired'),
                   ('alert', 'In alert'),
                   ('normal', 'Normal')],
        string="Expiry State",
        compute="get_lot_state",
        store=True,
    )

    usage = fields.Selection(related='location_id.usage', store=True, string="Usage")
    dci_id = fields.Many2one('product.dci', related="product_id.dci", store=True, string="D.C.I")
    categ_id = fields.Many2one('product.category', related="product_id.categ_id", store=True)
    product_tmpl_id = fields.Many2one('product.template', related="product_id.product_tmpl_id", store=True)
    type = fields.Char('Type', related="product_id.type_id", store=True)

    @api.multi
    @api.depends('lot_id.life_date')
    def get_lot_state(self):
        for quant in self:
            quant.expiry_state = self.env['stock.production.lot']._get_status(quant.mapped('lot_id'))

    def _search(self, args, offset=0, limit=None, order=None, count=False, access_rights_uid=None):
        location_ref = self.env.context.get('filter_by_location')
        if location_ref:
            location_id = self.env.ref(location_ref)
            args.append(('location_id', '=', location_id.id))
            args.append(('quantity', '!=', 0))
        return super(StockQuant, self)._search(
            args,
            offset=offset,
            limit=limit,
            order=order,
            count=count,
            access_rights_uid=access_rights_uid
        )
