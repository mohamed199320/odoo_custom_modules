# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.exceptions import ValidationError


class NonConfInheritedState(models.Model):
    _inherit = 'mgmtsystem.nonconformity'

    @api.multi
    def write(self, values):
        # If 'stage_id' is being updated, perform the check
        if 'stage_id' in values:
            for record in self:
                old_stage_id = record.stage_id.id  # Get the old value of 'stage_id'
                # Check if the old value is 5 or 6
                if old_stage_id in (5, 6):
                    # Call the validation method
                    record._check_state_ncf()

        # Proceed with the original write operation
        return super(NonConfInheritedState, self).write(values)

    def _check_state_ncf(self):
        # Get all users who belong to the 'mgmtsystem.group_mgmtsystem_manager' group
        managers_ids = self.env['res.users'].search([]).filtered(
            lambda u: u.has_group('mgmtsystem.group_mgmtsystem_manager')
        )
        emails = managers_ids.mapped("login")  # Get the login emails of the managers

        # If the current user is not part of the manager group, raise an error
        if self.env.user.login not in emails:
            raise ValidationError("Seul le service AQ et MQ peuvent changer l'état de la NCFo.")
