# -*- coding: utf-8 -*-

from odoo import models, fields, api

class maint_slect_error(models.Model):
    _name = 'maint.slect.error'


    time = fields.Integer(string='Temps (minutes)',required="True")
    note = fields.Text(string='Note:')

    cat_id = fields.Many2one('maintenance.equipment.category',
                             string="Catégorie",
                             required="True"
                             )

    error_id = fields.Many2one('maintenance.equipment',
                               domain="[('category_id', '=', cat_id)]",
                               string = "Machine",
                               required="True"
                               )

    ligne_id = fields.Many2one('maintenance.ligne', related='error_id.line_prod', string='Ligne', store=True, readonly=True)

    maint_user = fields.Many2many('res.users',
                                 string='Responsable'
                                )

    piece_ids = fields.One2many('maint.piece', 'piece_id'
                            #    domain="[('ligne_id', '=', ligne_prod)]"
                                )



class maint_piece(models.Model):
    _inherit = 'maint.piece'
    piece_id = fields.Many2one('maint.slect.error', "Pieces",index=True, ondelete='cascade')
    #stage_state = fields.Char(related='error_id.name', string='Arret')









