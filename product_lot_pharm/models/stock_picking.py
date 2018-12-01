# -*- coding: utf-8 -*-

from odoo import models, api, fields, _
from odoo.exceptions import ValidationError


class StockPicking(models.Model):
    _inherit = 'stock.picking'

    @api.multi
    def button_validate(self):
        self.ensure_one()
        if not self.location_dest_id.allow_expired_lot_transfer:
            for line in [self.move_line_ids,
                         self.move_line_ids_without_package]:
                if line.lot_id.life_date and \
                        line.lot_id.life_date < fields.datetime.today():
                    raise ValidationError(
                        _(
                            "You are not allowed to transfer "
                            "the expiry lot: {0} to location: {1}"
                        ).format(line.lot_id.name,
                                 self.location_dest_id.name)
                    )
        return super(StockPicking, self).button_validate()
