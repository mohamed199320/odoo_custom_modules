from odoo import models, fields, api


class AnalyseSheet(models.Model):
    _name = 'analyse.sheet'
    _rec_name = 'name'

    name = fields.Char('Name')

    analyse_sheet_item_ids = fields.One2many('analyse.sheet.items', 'analyse_sheet_id', 'Analyses')


class AnalyseSheetItems(models.Model):
    _name = 'analyse.sheet.items'

    analyse_type_id = fields.Many2one('analyse.type', 'Analyse name')
    type = fields.Selection([
        ('pass_fail', 'Pass Fail'),
        ('measure', 'Measure'),
    ],
        string="Type",
        required=True,
    )
    norm_uom_id = fields.Many2one('uom.uom', "UoM")
    tolerance_min = fields.Float('Tolerance min')
    tolerance_max = fields.Float('Tolerance max')
    is_conform = fields.Boolean('Conform')
    is_conform_result = fields.Boolean('Conformity')
    result = fields.Float('Result')
    state = fields.Selection([
        ('empty', 'Grey'),
        ('pass', 'Green'),
        ('fail', 'Red'),
    ],
        default='empty',
        string="State",
    )
    analyse_id = fields.Many2one('analyse.analyse', 'Analyse')
    analyse_sheet_id = fields.Many2one('analyse.sheet', 'Analyse')
