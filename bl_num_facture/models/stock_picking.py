# -*- coding: utf-8 -*-

from odoo import models, fields, api

class bl_num_facture(models.Model):
     _inherit = 'stock.picking'
     facture_number = fields.Char('Numero Facture')
     date_facture= fields.Date('Date Facture')
