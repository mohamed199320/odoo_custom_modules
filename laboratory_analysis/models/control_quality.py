from odoo import models, fields, api


class ControlQuality(models.Model):
    _name = 'control.quality'

    product_id = fields.Many2one('product.product', "Article")
    lot_id = fields.Many2one('stock.production.lot', "Lot")
    location_id = fields.Many2one('stock.location',
                                  'location',
                                  default=lambda self: self.env.ref("laboratory_analysis.laboratory_location"),
                                  readonly=True)
    control_point_id = fields.Many2one('control.point', "Control point")
    note = fields.Html('Note')
    norm_ids = fields.One2many('control.point.measure', 'control_point_id', "Norms")
    conformity_ids = fields.One2many('control.point.conformity', 'control_point_id', "Norms")

    @api.onchange('control_point_id')
    def _onchange_analyse_result(self):
        pass
