from odoo import models, fields, api


class AnalyseFile(models.Model):
    _name = 'analyse.file'

    file_number = fields.Integer('File number')
    analyse_ids = fields.One2many('analyse.analyse', 'analyse_file_id', 'Analyses')
    reference = fields.Char('Reference', readonly=True)

    @api.model
    def create(self, vals):
        seq = self.env['ir.sequence'].next_by_code('analyse.file') or '/'
        vals['reference'] = seq
        return super(AnalyseFile, self).create(vals)
