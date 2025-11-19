# -*- coding: utf-8 -*-

from odoo import models, fields, api

class rebut_trs(models.Model):
     _name = 'rebut.trs'
     _description = 'LS Rebut TyPe'
     _order = 'date_cr,name'
     _inherit = ['mail.thread']

     name = fields.Char(string='Numero', default=lambda self: self._get_next_purchasename(),
                        store=True, readonly=True)
     date_cr = fields.Date('Date de Creation')
     rebut_ids= fields.One2many('rebut.trs.sm','rebut_id',string='Type des Rebuts')

     product_id = fields.Many2one('product.product', 'PSO',domain="[('categ_id.name','=','PSO')]")

     lot_id = fields.Many2one('stock.production.lot', string='Lot',
                              domain="[('product_id','=',product_id)]")

     product_id2 = fields.Many2one('product.product', 'MP',domain="[('categ_id.name','=','MP')]")

     lot_id2 = fields.Many2one('stock.production.lot', string='Lot CPE',
                               domain="[('product_id','=',product_id2)]")

     @api.model
     def _get_next_purchasename(self):
        sequence = self.env['ir.sequence'].search([('code','=','trs_rebut')])
        next= sequence.get_next_char(sequence.number_next_actual)
        return next

     @api.model
     def create(self, vals):
        vals['name'] = self.env['ir.sequence'].next_by_code('trs_rebut')
        result = super(rebut_trs, self).create(vals)
        return result


class mrp_slect_error(models.Model):
    _inherit = 'rebut.trs.sm'
    rebut_id = fields.Many2one('rebut.trs', "Rebut model",index=True, ondelete='cascade')

    date_cr = fields.Date(string='Date de Creation',related='rebut_id.date_cr',store= True)
    lot_id = fields.Char(string='Lot MP',related='rebut_id.lot_id2.name',store= True)
    lot_id_pso = fields.Char(string='Lot PSO',related='rebut_id.lot_id.name',store= True)
    lot_id_ref = fields.Char(string='N Lot Fabricant',related='rebut_id.lot_id2.ref',store= True)
