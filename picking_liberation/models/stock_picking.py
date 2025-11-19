# -*- coding: utf-8 -*-
import pdb

from odoo import models, fields, api
from odoo.exceptions import ValidationError

class picking_liberation_location(models.Model):
    _inherit = 'stock.location'
    only_in = fields.Boolean('Emplacement de sortie uniquement', default=False)

class picking_liberation(models.Model):
    _inherit = 'stock.picking'

    @api.model
    def create(self, values):
        # Custom logic before creating the record
        new_record = super(picking_liberation, self).create(values)
        new_record._checkAuto()  # Check validation after creation
        return new_record
    """
    def write(self, values):
        # Custom logic before writing the record
        result = super(picking_liberation, self).write(values)
        self._checkAuto()  # Check validation after update
        return result
    """
    def _checkAuto(self):
        # Get the users who are part of the "group_liberateur"
        maint_user_ids = self.env['res.users'].search([]).filtered(lambda u: u.has_group('picking_liberation.group_liberateur'))
        user_ids = [user.id for user in maint_user_ids]

        # If the location type is 'quarantine' or 'no_conform' and the current user is not authorized, raise a ValidationError
        if self.location_id.type in ('quarantine', 'no_conform') and self.env.user.id not in user_ids:
            raise ValidationError("Vous n'êtes pas autorisé à effectuer cette opération")

