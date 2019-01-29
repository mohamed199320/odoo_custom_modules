from odoo import models, fields, api


class ResConfigSettings(models.TransientModel):
    _inherit = 'res.config.settings'

    default_location_id = fields.Many2one('stock.location',
                                          'Location',
                                          default_model='control.point',
                                          default=lambda self: self.env.ref(
                                              "control_quality.laboratory_location"),
                                          )
