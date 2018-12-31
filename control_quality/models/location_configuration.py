from odoo import models, fields, api


class LocationConfiguration(models.Model):
    _name = 'location.configuration'

    location_id = fields.Many2one('stock.location',
                                  'location',
                                  default=lambda self: self.env.ref("control_quality.laboratory_location"),
                                  )
