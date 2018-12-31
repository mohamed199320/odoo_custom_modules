from odoo import models, fields, api


class Analyse(models.Model):
    _name = 'analyse.analyse'

    file_number_id = fields.Many2one('analyse.file', 'File number')
    analyse_file_id = fields.Many2one('analyse.file', 'File')
    analyse_sheet_id = fields.Many2one('analyse.sheet', 'Analyse')
    analyse_sheet_item_ids = fields.One2many('analyse.sheet.items', 'analyse_id', 'Analyses')
    sequence = fields.Char('Sequence', readonly=True)
    manufacturing_order_id = fields.Many2one('mrp.production', 'Manufacturing order')
    product_id = fields.Many2one(related="manufacturing_order_id.product_id", string='Article')
    lot_id = fields.Many2one(related='manufacturing_order_id.lot_id', string='Lot', store=True)
    lot_life_date = fields.Datetime(related='manufacturing_order_id.lot_life_date', string='Life date', store=True)

    @api.model
    def create(self, vals):
        seq = self.env['ir.sequence'].next_by_code('analyse.analyse') or '/'
        vals['sequence'] = seq
        return super(Analyse, self).create(vals)
