# -*- coding: utf-8 -*-

from odoo import models, fields, api

class procedure_inherited(models.Model):
     _inherit = 'document.page'

     code = fields.Char('Code')

     version = fields.Char(string="Version")
     motif = fields.Char(string="Motif de modification")

     date_cr = fields.Date('Date de création')

     date_mt = fields.Date('Date de Modification')

     sector_id = fields.Char('Ref')

     structure_id = fields.Many2one('hr.department', string="Structure")
     type_doc = fields.Selection([('interne','Interne'),('externe','Externe')], string="Typde du document")
     category = fields.Selection([('manuel','Manuel'),('procedure','Procedure'),('instruction','Instruction'),
     								('mo','Mode Operatoire'),('norme','Norme'),('reglementation','Réglementation'),
                                             ('fournisseur','Fournisseur'),('autres','Autres')], 
     									string="Catégorie du document")


