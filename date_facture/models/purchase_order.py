# -*- coding: utf-8 -*-

from odoo import models, fields, api

class date_facture(models.Model):
     _inherit = 'purchase.order'

     date_facture = fields.Date('Date de Facture')
