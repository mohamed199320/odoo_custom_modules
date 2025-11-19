# -*- coding: utf-8 -*-

from odoo import models, fields, api

class sale_order(models.Model):
     _inherit = 'sale.order'

     @api.multi
     def correct_value(self):
         for s in self:
             if len(s.picking_ids)>1:
                 


class putrchase_order(models.Model):
     _inherit = 'picking_corection.picking_corection'

