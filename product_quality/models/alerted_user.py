from odoo import models, fields, api, _


class AlertedUser(models.Model):
    _name = 'alerted.user'

    users_ids = fields.Many2many('res.users', string="Users")
    name = fields.Char(string="Name", related="users_ids.name")
    email = fields.Char(string="email", related="users_ids.email")
