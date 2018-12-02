# -*- coding: utf-8 -*-

from odoo import fields, models


class ResPartner(models.Model):
    _inherit = 'res.partner'

    region = fields.Selection([
        ('east', 'East'),
        ('west', 'West'),
        ('north', 'North'),
        ('south', 'South')
    ],
        string='Region',
        track_tracability=True
    )

    nif = fields.Char(
        string=u"N.I.F"
    )
    rc = fields.Char(
        string=u"R.C"
    )
    ai = fields.Char(
        string=u"N° d'Article"
    )
    nis = fields.Char(
        string=u"N.I.S"
    )
