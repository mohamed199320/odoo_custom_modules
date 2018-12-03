# -*- coding:utf-8 -*-

from odoo import models, fields, api


class ResUser(models.Model):
    _inherit ="res.users"
    responsable_user = fields.Many2one('res.users', "Responsable")