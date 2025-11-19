# -*- coding: utf-8 -*-

from odoo import models, fields, api
from odoo.exceptions import ValidationError

class cq_plaque(models.Model):
     _name = 'cq_plaque.cq_plaque'
     _inherit = ['mail.thread', 'mail.activity.mixin']

     valeurs_ids = fields.One2many('cq_plaque_calcule.cq_plaque_calcule', 'plaque_id',
                                   string='Valeur',ondelete='restrict')
     controller_id = fields.Many2one("res.users", "Approuvé(e) par ")
     state_checked = fields.Selection([('no', 'Non'), ('yes', 'Oui')], 'Approbation', default='no')
     @api.one
     def approuver(self):
         self.controller_id = self.env.user
         self.state_checked = 'yes'
         return True
     state = fields.Selection([('progress', 'Encours'), ('done', 'Validé')], 'State', default='progress')
     @api.one
     def valider(self):
         self.state = 'done'
         self.controller_id = self.env.user
         return True
     @api.one
     def progress(self):
         self.state = 'progress'
         return True
     name = fields.Char(string='Sequence', default=lambda self: self._get_next_purchasename(),
                                store=True, readonly=True)
     @api.model
     def _get_next_purchasename(self):
         sequence = self.env['ir.sequence'].search([('code', '=', 'code_plaque')])
         next = sequence.get_next_char(sequence.number_next_actual)
         return next

     @api.model
     def create(self, vals):
         vals['name'] = self.env['ir.sequence'].next_by_code('code_plaque')
         result = super(cq_plaque, self).create(vals)
         return result

     @api.one
     def unlink(self):
         if self.state=='done':
             raise ValidationError("Vous ne pouvez pas supprimer un TEST validé.")
         return super(cq_plaque, self).unlink()

     controle_id = fields.Many2one('cq.table.lss', 'N° Controle',ondelete='restrict')
     lot_id_mp = fields.Many2one('stock.production.lot', related='controle_id.lot_id_mp', store=True,
                                 string='Lot CPE')
     lot_id_mylar = fields.Many2one('stock.production.lot', related='controle_id.lot_id_mylar', store=True,
                                 string='Lot Mylar')
     product_id = fields.Many2one('product.product', related='controle_id.product_id', store=True,
                                 string='Article')
     lot_id = fields.Char(related='controle_id.lot_id', store=True,
                                 string='Lot PF')
     lot_id_pso = fields.Char(related='controle_id.lot_id_pso', store=True,
                                 string='Lot PSO')
     lot_id_enz = fields.Many2one('stock.production.lot', related='controle_id.lot_id_enz', store=True,
                                 string='Lot ENZ')
     val_z = fields.Float(related='controle_id.val_z', store=True,string='Z',digits=(4,2))
     val_k = fields.Float(related='controle_id.val_k', store=True,string='K3',digits=(4,2))
     date = fields.Date(related='controle_id.date', store=True,string='Date de Controle')
     val_v = fields.Float("V", digits=(4, 2))
     val_p = fields.Float("P", digits=(4, 2))
     num_cpe = fields.Char('Numero Plaque')
     code_meter = fields.Integer('Code Meter',default=122,readonly=True)
     note = fields.Text('Description')
     state_test = fields.Selection([('conforme', 'Confrome'),('nonconforme', 'Non confrome'),
                                    ('sousreserves', 'Sous réserves')], 'Résultat')
     analyste_id = fields.Many2one('res.users', 'Analyste',default=lambda self: self._get_default_user())
     @api.model
     def _get_default_user(self):
         return self.env.user







class plaque_test(models.Model):
    _inherit = 'cq_plaque_calcule.cq_plaque_calcule'
    plaque_id = fields.Many2one('cq_plaque.cq_plaque', "Plaque",index=True, ondelete='cascade')
    controle_id = fields.Many2one('cq.table.lss', 'N° Controle',related='plaque_id.controle_id', store=True )
    lot_id_mp = fields.Many2one('stock.production.lot', related='plaque_id.lot_id_mp', store=True,string='Lot CPE')
    lot_id_mylar = fields.Many2one('stock.production.lot', related='plaque_id.lot_id_mylar', store=True,string='Lot Mylar')
    product_id = fields.Many2one('product.product', related='plaque_id.product_id', store=True,string='Article')
    lot_id = fields.Char(related='plaque_id.lot_id', store=True,string='Lot PF')
    lot_id_pso = fields.Char(related='plaque_id.lot_id_pso', store=True,string='Lot PSO')
    lot_id_enz = fields.Many2one('stock.production.lot', related='plaque_id.lot_id_enz', store=True,string='Lot ENZ')
    val_z = fields.Float(related='plaque_id.val_z', store=True, string='Z', digits=(4, 2))
    val_k = fields.Float(related='plaque_id.val_k', store=True, string='K3', digits=(4, 2))
    date = fields.Date(related='plaque_id.date', store=True, string='Date de Controle')
    val_v = fields.Float("V", digits=(4, 2),related='plaque_id.val_v', store=True,)
    val_p = fields.Float("P", digits=(4, 2),related='plaque_id.val_p', store=True,)
    num_cpe = fields.Char('Numero Plaque',related='plaque_id.num_cpe', store=True,)
