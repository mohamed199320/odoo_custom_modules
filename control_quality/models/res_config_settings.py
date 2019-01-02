from odoo import models, fields, api


class ResConfigSettings(models.TransientModel):
    _name = 'res.config.settings'

    control_quality_location_id = fields.Many2one('stock.location',
                                                  'location',
                                                  default=lambda self: self.env.ref(
                                                      "control_quality.laboratory_location"),
                                                  )
