# -*- coding: utf-8 -*-

from odoo import models, fields, api
class cq_table_lss(models.Model):
    _name = 'cq.table.lss'
    _order = "date desc"
    _inherit = ['mail.thread']
    name = fields.Char(string='N° Controle')

    state = fields.Selection([('progress', 'Encours'),('done', 'Validé')], 'State',default='progress')
    @api.one
    def valider(self):
        self.state='done'
        return True
    @api.one
    def progress(self):
        self.state='progress'
        return True


    num_controle = fields.Char(string='Sequence', default=lambda self: self._get_next_purchasename(),
                       store=True, readonly=True)
    product_id = fields.Many2one('product.product', 'Article',
                                 domain="[('categ_id.name', '=','PF/Production')]")
    #lot_id = fields.Many2one('stock.production.lot', 'Lot PF',domain="[('product_id', '=',product_id)]")
    #lot_id_pso = fields.Many2one('stock.production.lot', 'Lot PF',domain="[('product_id.categ_id.name', '=','PSO')]")
    lot_id = fields.Char('Lot PF')
    lot_id_pso = fields.Char('Lot PSO')
    lot_id_mp = fields.Many2one('stock.production.lot', 'Lot CPE',
                             domain="[('product_id.name','=','CPE-300')]")

    lot_id_mylar = fields.Many2one('stock.production.lot', 'Lot Mylar',
                             domain="[('product_id.categ_id.name','=','MP')]")

    lot_id_enz = fields.Many2one('stock.production.lot', 'Lot ENZ',
                             domain="[('product_id.name','=','Solution enzymatique')]")
    val_z = fields.Float("Z",digits=(4,2))
    val_k = fields.Float("K3",digits=(4,2))
    date = fields.Date('Date de Controle')
    note = fields.Text('Description')


    @api.model
    def _get_next_purchasename(self):
        sequence = self.env['ir.sequence'].search([('code', '=', 'code_controle')])
        next = sequence.get_next_char(sequence.number_next_actual)
        return next

    @api.model
    def create(self, vals):
        vals['num_controle'] = self.env['ir.sequence'].next_by_code('code_controle')
        result = super(cq_table_lss, self).create(vals)
        return result
