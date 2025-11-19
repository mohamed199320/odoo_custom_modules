# -*- coding: utf-8 -*-

from odoo import models, fields, api
import pdb

"""

class reservations_manis_manufactering(models.Model):
    _inherit="mrp.production"

    @api.constrains('state')
    def _substraction_reservations(self):
        if self.state =='done':
            pdb.set_trace()

class reservations_manis_transfert(models.Model):
    _inherit="stock.picking"

    @api.constrains('state')
    def _substraction_reservations2(self):
        if self.state =='done':
            for move in self.move_ids_without_package:
                for line in move.move_line_ids:
                    pdb.set_trace()

"""


class cancel_resarvetion(models.Model):
    _inherit = 'stock.quant'

    @api.one
    def cancel_all_all(self):
        quant_obj = self.env['stock.quant'].search([('id', '!=', False)])
        for quant in quant_obj:
            quant.cancel_all_one()
