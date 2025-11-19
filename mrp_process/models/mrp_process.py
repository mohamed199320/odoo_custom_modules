# -*- coding: utf-8 -*-

from odoo import models, fields, api

class mrp_process(models.Model):
    _name = 'mrp.process'

    name = fields.Char(string='Process',required=True)
    machine_id = fields.Many2one('maintenance.equipment',string='Machine',required=True)
    nrb_equipe = fields.Integer(string='Nbr equipe',required=True)
    capacity = fields.Float(string='Capacité par minute',digits=(7,2),required=True)
    #presence = fields.Integer(string='Temps de Présence (par minute)',required=True)
