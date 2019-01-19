from odoo import models, fields, api


class AnalyseFolder(models.Model):
    _name = 'analyse.folder'
    _description = 'Analyse folder'

    name = fields.Integer('Folder number')
    analyse_ids = fields.One2many('analyse.analyse', 'analyse_folder_id',
                                  'Analyses', readonly=True)
    reference = fields.Char('Reference', readonly=True)

    @api.model
    def create(self, vals):
        seq = self.env['ir.sequence'].next_by_code('analyse.folder') or '/'
        vals['reference'] = seq
        return super(AnalyseFolder, self).create(vals)
