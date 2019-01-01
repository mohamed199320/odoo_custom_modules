from odoo import models, fields, api


class Analyse(models.Model):
    _name = 'analyse.analyse'

    file_number_id = fields.Many2one('analyse.file', 'File number')
    analyse_file_id = fields.Many2one('analyse.file', 'File')
    analyse_sheet_id = fields.Many2one('analyse.sheet', 'Analyse')
    analyse_sheet_item_ids = fields.One2many('analyse.sheet.items', 'analyse_id', 'Analyses')
    sequence = fields.Char('Sequence', readonly=True)
    manufacturing_order_id = fields.Many2one('mrp.production', 'Manufacturing order')
    product_id = fields.Many2one(related="manufacturing_order_id.product_id", string='Article', store=True)
    lot_id = fields.Many2one(related='manufacturing_order_id.lot_id', string='Lot', store=True)
    lot_life_date = fields.Datetime(related='manufacturing_order_id.lot_life_date', string='Life date', store=True)

    @api.model
    def create(self, vals):
        seq = self.env['ir.sequence'].next_by_code('analyse.analyse') or '/'
        vals['sequence'] = seq
        return super(Analyse, self).create(vals)

    @api.onchange('analyse_sheet_id')
    def _onchange_analyse(self):
        vals = []
        for analyse in self.analyse_sheet_id:
            for analyse_measure in analyse.analyse_sheet_item_ids:
                if analyse_measure.type == "measure":
                    vals.append((0, 0, {
                        'analyse_type_id': analyse_measure.analyse_type_id.id,
                        'type': 'measure',
                        'norm_uom_id': analyse_measure.norm_uom_id,
                        'tolerance_min': analyse_measure.tolerance_min,
                        'tolerance_max': analyse_measure.tolerance_max
                    }))
                else:
                    vals.append((0, 0, {
                        'type': 'pass_fail',
                        'analyse_type_id': analyse_measure.analyse_type_id.id,
                        'is_conform': analyse_measure.is_conform,
                    }))
            self.analyse_sheet_item_ids = vals

    @api.onchange('analyse_sheet_item_ids')
    def _onchange_status(self):
        for analyse in self.analyse_sheet_item_ids:
            if analyse.type == 'measure':
                if analyse.tolerance_min <= analyse.result <= analyse.tolerance_max:
                    analyse.state = 'pass'
                else:
                    analyse.state = 'fail'
            else:
                if analyse.is_conform_result:
                    analyse.state = 'pass'
                else:
                    analyse.state = 'fail'
