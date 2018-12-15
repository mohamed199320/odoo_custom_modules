# -*- coding:utf-8 -*-

from odoo import models, fields, api


class PurchaseOrder(models.Model):
    _inherit = "purchase.order"

    @api.model
    def create(self, vals):
        if vals.get('devis', 'Devis') == 'Devis':
            seq = self.env.ref('internal_proc_order.seq_devis')
            vals['devis'] = seq.next_by_id() or '/'
            vals['name'] = '/'
        return super(PurchaseOrder, self).create(vals)

    @api.one
    def button_confirm(self):
        for order in self:
            if order.proc_order_id:
                for proc in order.proc_order_id:
                    # if proc.user_id.id != self.env.user.id:
                    # 	raise exceptions.Warning("Seulement le Responsable du dossier peut confirmer cette commande")
                    proc.make_treated()
            order.name = order.env['ir.sequence'].next_by_code('purchase.order') or '/'
            res = super(PurchaseOrder, order).button_confirm()
        return res

    proc_order_id = fields.Many2many("internal.procurement.order",
                                     string="Demande d'approvisionnement",
                                     domain=[('state', '=', 'all_done')])
    product_quality = fields.Integer(u"Qualité du produit")
    payment_mode = fields.Integer(u"Mode de paiement")
    price = fields.Integer(u"Prix")
    delivery = fields.Integer(u"Délais de livraison")
    total = fields.Float("Total", compute="_compute_total")

    devis = fields.Char("Devis N°", default="Devis")

    evaluation_line = fields.One2many("purchase.order.evaluation", "order_id", string="Evaluation")

    @api.one
    # @api.depends('product_quality','payment_mode','price','delivery')
    @api.depends('evaluation_line', 'evaluation_line.note')
    def _compute_total(self):
        self.total = sum([line.note for line in self.evaluation_line])


class PurchaseEvaluation(models.Model):
    _name = "purchase.evaluation"

    name = fields.Char(u"name", required=True)

    _sql_constraints = [
        ('name_uniq', 'unique(name)', 'name must be unique !'),
    ]


class PurchaseOrderevaluation(models.Model):
    _name = "purchase.order.evaluation"

    order_id = fields.Many2one("purchase.order", "Evaluation", required=True)
    evaluation_id = fields.Many2one("purchase.evaluation", "Evaluation", required=True)
    note = fields.Float(u"Note")
