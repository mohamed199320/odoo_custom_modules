# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.exceptions import  ValidationError
import pdb



class MaintenanceEquipment(models.Model):
    _inherit = 'maintenance.equipment'
    _order = 'name'
    default_code = fields.Char('Code de la machine')
    active = fields.Boolean('Active?', default=True)
    sequence = fields.Integer('Sequence')
    type_eq = fields.Integer('Production  1 Autre 0', default=0)
    machine_type = fields.Many2one('maint.cat.error', 'Machine Or Utilité')
    line_prod = fields.Many2one('maintenance.ligne', 'Ligne de Production')
    date_acquisition = fields.Date("Date d'acquisition")
    service_dare = fields.Date('Date de mise en service')
    contrat = fields.Text('Contrat de maintenance avec  la societé')
    marque_m = fields.Char('Marque')
    rebut_date = fields.Date('Date de mise au rebut')
    date_debut = fields.Date('Date de debut')
    date_fin = fields.Date('Date de fin')

    @api.one
    def calcul_result(self):
        report_ids = self.env['maint.slect.error'].search([('error_id.id','=',self.id),
                                                           ('dis_id.date_int','>',self.date_debut),
                                                           ('dis_id.date_int','<',self.date_fin)])
        return  report_ids




class MaintenanceEquipment(models.Model):
    _name = 'maintenance.ligne'
    _order='sequence'
    name = fields.Char('Code de la ligne')
    id = fields.Text('ID de la ligne')
    sequence = fields.Integer('Sequence')


