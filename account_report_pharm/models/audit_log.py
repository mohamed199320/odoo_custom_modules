# -*- coding: utf-8 -*-

from odoo import models, fields, api, _


class AuditLog(models.Model):
    _name = 'audit.log'

    user_id = fields.Many2one(
        'res.users', string='User'
    )
    record_model = fields.Char(
        string='Record Model'
    )
    record_id = fields.Integer(
        string='Record ID'
    )
    note = fields.Text(
        string='Note'
    )
    old_values = fields.Char(
        string='Old values'
    )
    new_values = fields.Char(
        string='New values'
    )
