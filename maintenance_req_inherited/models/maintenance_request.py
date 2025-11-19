# -*- coding: utf-8 -*-

from odoo import models, fields, api
from datetime import datetime
from odoo.exceptions import  ValidationError

class maintenance_req_inherited(models.Model):
     _inherit = 'maintenance.request'
     name = fields.Char(string='Numero', default=lambda self: self._get_next_purchasename(), store=True,
                        readonly=True)
     treated = fields.Boolean(string="Traité", default=False)
     date_recue = fields.Datetime(string='Date de Réception')
     department_id = fields.Many2one('hr.department', 'Department',store=True, related='employee_id.department_id')
     job_id = fields.Many2one('hr.job', 'Poste Occupé',store=True, related='employee_id.job_id')
     line_prod = fields.Many2one('maintenance.ligne', 'Ligne de Production')
     action = fields.Text('Actions faites')

     @api.model
     def _get_next_purchasename(self):
         sequence = self.env['ir.sequence'].search([('code', '=', 'maint_request')])
         next = sequence.get_next_char(sequence.number_next_actual)
         return next

     @api.model
     def create(self, vals):
         vals['name'] = self.env['ir.sequence'].next_by_code('maint_request')
         vals['schedule_date'] = datetime.today()
         result = super(maintenance_req_inherited, self).create(vals)
         return result



     @api.one
     @api.constrains('stage_id')
     def check_state(self):
         if self.stage_id.id == 4:
             managers_ids = self.env['res.users'].search([]).filtered(
                 lambda u: u.has_group('maint_dis.group_maintenance_super_user'))
             emails = ",".join(managers_ids.mapped("login"))
             emails = emails.split(',')
             if self.env.user.login not in emails:
                 raise ValidationError("Merci de contacter le Responsable de Maintenance.")