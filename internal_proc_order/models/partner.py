# -*- coding:utf-8 -*-

from odoo import models, fields, api,exceptions
from datetime import datetime
from dateutil.relativedelta import relativedelta


class PartnerActivite(models.Model):
    _description = 'activite Tags'
    _name = 'partner.activite'

    name = fields.Char(string='Nom', required=True, translate=True)
    color = fields.Integer(string='Color Index')
    active = fields.Boolean(default=True)


class ResPartner(models.Model):
    _inherit ="res.partner"
    activite_id = fields.Many2one('partner.activite', string='Activite')


class ResCompany(models.Model):
    _inherit = 'res.company'

    procurment_order_max_value = fields.Monetary("Approbation du demande d'approvisionnement à partir de")
    user_dg_id = fields.Many2one('res.users', 'Directeur général')