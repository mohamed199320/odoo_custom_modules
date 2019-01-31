from odoo import models, fields, api, _


class MrpBom(models.Model):
    _inherit = 'mrp.bom'

    @api.model
    def create(self, values):
        record = super(MrpBom, self).create(values)
        record.update({
            'active': False
        })
        return record
