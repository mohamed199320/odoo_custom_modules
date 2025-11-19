# -*- coding: utf-8 -*-

import pdb
from odoo import models, fields, api


class mrp_production_route(models.Model):
     _inherit = 'mrp.production'

     @api.onchange('bom_id')
     def bom_route(self):
         if self.bom_id:
             self.picking_type_id = self.bom_id.transfer_type_id[0].id
