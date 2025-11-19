# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.exceptions import  ValidationError




class MaintenanceEquipment(models.Model):
    _inherit = 'maintenance.equipment'
    _order='sequence'
    default_code = fields.Char('Code de la machine')
    active = fields.Boolean('Active?', default=True)
    sequence = fields.Integer('Sequence')
    type_eq = fields.Integer('Production  1 Autre 0', default=0)
    machine_type = fields.Many2one('maint.cat.error', 'Machine Or Utilité')
    line_prod = fields.Many2one('maintenance.ligne', 'Ligne de Production')



class MaintenanceEquipment(models.Model):
    _name = 'maintenance.ligne'
    _order='sequence'
    name = fields.Char('Code de la ligne')
    id = fields.Text('ID de la ligne')
    sequence = fields.Integer('Sequence')


