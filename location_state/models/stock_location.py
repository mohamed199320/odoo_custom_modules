from odoo import fields, api, _, models


class StockLocation(models.Model):
    _inherit = "stock.location"

    type = fields.Selection([('free', 'Free'),
                             ('quarantine', 'Quarantine'),
                             ('no_conform', 'No conform')],
                            string="Type")
