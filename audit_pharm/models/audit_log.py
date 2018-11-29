# -*- coding: utf-8 -*-

from odoo import models, fields, api, _


class AuditLog(models.Model):
    _name = 'audit.log'

    user_id = fields.Many2one('res.users', 'User')
    record_model = fields.Char('Record Model')
    record_id = fields.Integer('Record ID')
    note = fields.Text('Note')
    old_values = fields.Char('Old values')
    new_values = fields.Char('New values')

