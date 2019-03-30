# -*- coding: utf-8 -*-

from odoo import api, models


class MrpWorkorder(models.Model):
    _inherit = 'mrp.workorder'

    @api.multi
    def record_production(self):
        return super(MrpWorkorder, self.with_context(dont_reserve_at_create=True)).record_production()
