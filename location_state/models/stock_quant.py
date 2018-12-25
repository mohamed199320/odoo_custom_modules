from odoo import fields, api, _, models


class StockQuant(models.Model):
    _inherit = 'stock.quant'

    operation_type = fields.Selection([('free', 'Free'),
                                       ('quarantine', 'Quarantine'),
                                       ('no_conform', 'No conform')],
                                      related="location_id.type",
                                      string="Type")
