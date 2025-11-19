# -*- coding: utf-8 -*-

from odoo import models, fields, api

class pdr_product(models.Model):
     _inherit = 'product.product'

     marque = fields.Char('Marque')
     code_ext = fields.Char('Code Externe')
     type_pdr = fields.Char('Type PDR')
     machine = fields.Char('Machine Name')
     machine_id = fields.Many2one('maintenance.equipment','Machine ID')
