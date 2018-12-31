from odoo import models, fields, api


class ControlQuality(models.Model):
    _name = 'control.quality'

    product_id = fields.Many2one('product.product', "Article")
    lot_id = fields.Many2one('stock.production.lot', "Lot")
    location_id = fields.Many2one('stock.location',
                                  'location',
                                  default=lambda self: self.env.ref("control_quality.laboratory_location"),
                                  readonly=True)
    type = fields.Selection(related='control_point_id.type', string='Type', store=True)
    control_point_id = fields.Many2one('control.point', "Control point")
    note = fields.Html('Note')
    norm_ids = fields.One2many('control.point.measure', 'control_point_id', "Norms")
    conformity_ids = fields.One2many('control.point.conformity', 'control_point_id', "Norms")
    is_conform = fields.Boolean('Is conform', compute="_check_conformity")
    source = fields.Char('Source')

    @api.onchange('control_point_id')
    def _onchange_analyse_result(self):
        vals = []
        for control_point in self.control_point_id:
            if control_point.type == "measure":
                for norm in control_point.norm_ids:
                    vals.append((0, 0, {
                        'norm': norm.norm,
                        'norm_uom_id': norm.norm_uom_id,
                        'tolerance_min': norm.tolerance_min,
                        'tolerance_max': norm.tolerance_max
                    }))
                self.norm_ids = vals
            elif control_point.type == "pass_fail":
                for conformity in control_point.conformity_ids:
                    vals.append((0, 0, {
                        'pass_fail': conformity.pass_fail,

                    }))
                self.conformity_ids = vals

    @api.depends('norm_ids')
    def _check_conformity(self):
        for norm in norm_ids:
            if norm.result:
                self.is_conform = norm.tolerance_min < norm.result < norm.tolerance_max
            elif norm.pass_fail_result:
                self.is_conform = norm.pass_fail_result == norm.pass_fail
