# -*- coding: utf-8 -*-

from odoo import models, fields, api

class num_bc_client(models.Model):
     _inherit = 'sale.order'
     num_bc_client = fields.Text('Num BC Client')
