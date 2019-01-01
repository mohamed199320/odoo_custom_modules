from odoo import models, fields, api


class AnalyseFile(models.Model):
    _name = 'analyse.file'
    _rec_name = 'file_number'

    file_number = fields.Integer('File number')
    analyse_ids = fields.One2many('analyse.analyse', 'analyse_file_id', 'Analyses', readonly=True)
    reference = fields.Char('Reference', readonly=True)

    @api.model
    def create(self, vals):
        seq = self.env['ir.sequence'].next_by_code('analyse.file') or '/'
        vals['reference'] = seq
        return super(AnalyseFile, self).create(vals)
