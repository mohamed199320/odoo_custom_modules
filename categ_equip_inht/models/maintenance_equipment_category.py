# -*- coding: utf-8 -*-

from odoo import models, fields, api


class categ_equip_inht(models.Model):
     _inherit = 'maintenance.equipment.category'
     active = fields.Boolean(string="Actif", default=True)
