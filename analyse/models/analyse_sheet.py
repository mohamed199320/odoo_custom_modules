# -*- coding: utf-8 -*-


from odoo import models, fields, api


class AnalyseSheet(models.Model):
    _name = 'analyse.sheet'
    _inherit = ['portal.mixin', 'mail.thread', 'mail.activity.mixin']
    _description = 'Analyse sheet'
    _rec_name = 'analyse_type_id'

    analyse_type_id = fields.Many2one('analyse.type', string='Analyse name',
                                      copy=False, track_visibility='onchange')
    product_id = fields.Many2one('product.template', string='Product',
                                 copy=False, track_visibility='onchange')
    analyse_sheet_item_ids = fields.One2many('analyse.sheet.items',
                                             'analyse_sheet_id',
                                             string='Analyses',
                                             track_visibility='onchange')
    company_id = fields.Many2one('res.company', string='Company',
                                 change_default=True,
                                 required=True, readonly=True,
                                 default=lambda self: self.env[
                                     'res.company']._company_default_get(
                                     'analyse.sheet'))

    _sql_constraints = [
        ('number_uniq', 'unique(analyse_type_id, company_id, product_id)',
         'Analyse Number must be unique per Company!'),
    ]


class AnalyseSheetItems(models.Model):
    _name = 'analyse.sheet.items'
    _description = 'Analyse sheet items'
    _order = 'sequence'

    name = fields.Char('Name')
    type = fields.Selection([
        ('pass_fail', 'Pass Fail'),
        ('measure', 'Measure'),
    ],
        string="Type")
    sequence = fields.Integer(string='Sequence', default=10)
    norm_uom_id = fields.Many2one('uom.uom', string='UoM')
    tolerance_min = fields.Float(string='Tolerance min')
    tolerance_max = fields.Float(string='Tolerance max')
    is_conform = fields.Boolean(string='Conform')
    is_conform_result = fields.Boolean(string='Conformity')
    analyse_sheet_id = fields.Many2one('analyse.sheet', string='Analyse')
