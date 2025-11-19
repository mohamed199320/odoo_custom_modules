# -*- coding: utf-8 -*-

from odoo import models, fields, api

class stock_non_conf(models.Model):
     _inherit = 'stock.production.lot'
     non_conf_id= fields.Many2one('mgmtsystem.nonconformity','Non conformité  ID')	

class stock_non_conf_product(models.Model):
     _inherit = 'product.template'
     non_conf_product= fields.Many2one('mgmtsystem.nonconformity','Non conformité  ID')	

class non_conf_inherit(models.Model):
    _inherit = 'mgmtsystem.nonconformity'

    responsible_secondaire_ids = fields.Many2many('res.users',string='Responsables (Secondaire)')
    
    departement_id=fields.Many2one('hr.department','Structure')
    nature = fields.Selection([('sqm','SQM'),('hse','HSE'),('mp','Matière MP'),('ac','Matière AC'),('ax','Matière AX'),
                               ('autrem','Autre Matière'),('pso','PSO'),('pf','PF'),('act','Accident de Travail'),
                               ('atm','Accident environnemental'),('autre','Autre')],string="Nature")
    revue_id = fields.Selection([('st','Satisfaisante'),('sp','Partiellement Satisfaisante'),('it','Insatifisante')],string="Efficacité")
    #capa_ids = fields.Many2many('mgmtsystem.action','capa_relatins','nonconf_id','capa_id','CAPAs')
    capa_ids = fields.Many2many('mgmtsystem.action',string='CAPAs')

    product_id = fields.One2many('product.template','non_conf_product',string='Article')

    is_capa = fields.Boolean(string='Ouverture des CAPAs !?', default=False)

    lot_ids= fields.One2many('stock.production.lot',
     						   'non_conf_id',
     						   string='Lots')