# -*- coding:utf-8 -*-

from datetime import datetime

from odoo import models, fields, api, exceptions


class InternalProcurementOrder(models.Model):
    _name = "internal.procurement.order"
    _inherit = ['mail.thread', 'mail.activity.mixin', 'portal.mixin']
    _description = "Demande d'approvisionnement interne"
    _order = 'name desc'

    @api.model
    def _get_default_date(self):
        return datetime.now().date()

    @api.model
    def _get_default_user(self):
        return self.env.user

    @api.model
    def _get_default_name(self):
        name = self.env['ir.sequence'].next_by_code('internal.procurement.order')
        return name

    @api.model
    def create(self, values):
        res = super(InternalProcurementOrder, self).create(values)
        activity_env = self.env['mail.activity']
        activity_type = self.env.ref("internal_proc_order.proc_activity_type")
        model = self.env['ir.model'].search([('model', "=", self._name)], limit=1)
        data = {
            'res_id': res.id,
            'res_model_id': model.id,
            'activity_type_id': activity_type.id,
            'summary': u"Demande d'approvisionnement Créée",
            'note': "Demande d'approvisionnement en attente",
            'date_deadline': datetime.now().date(),
            'user_id': res.user_id.id,
        }
        activity_env.create(data)
        return res

    name = fields.Char(u'Référence', size=64, required=True, readonly=True, default=_get_default_name, copy=False)
    date = fields.Date('Date', required=True, readonly=True, states={'draft': [('readonly', False)]},
                       default=_get_default_date)
    user_demandeur_id = fields.Many2one('res.users', 'Demandeur', required=True,
                                        readonly=True, states={'draft': [('readonly', False)]},
                                        default=_get_default_user)
    user_id = fields.Many2one("res.users", "Approbateur")
    order_line = fields.One2many("internal.procurement.order.line", "order_id", "Lines")
    section = fields.Many2one("hr.department", "Section", required=True)
    state = fields.Selection(
        [('open', 'Ouverte'), ('confirmed', 'Confirmée'), ('done', 'Approuvée'),
         ('all_done', 'Approuvée'), ('treated', u'Traitées')], string='Etat', default="open",
        required=True, readonly=True, index=True, track_visibility='onchange', copy=False)
    note = fields.Text('Notes')
    utilisation = fields.Text("Utilisation")
    current_user_can_approve = fields.Boolean("Can approve", compute="_get_current_user_bol")
    is_dg = fields.Boolean("Is DG", compute="_get_current_user_bol")
    type_id = fields.Selection([('mg', 'MG'), ('mp', 'MP'), ('pr', 'PR')], string='Type', default="",
        required=True, index=True, copy=False)

    _sql_constraints = [
        ('name_uniq', 'unique(name)', 'La référence doit être unique !'),
    ]

    @api.depends('user_id')
    def _get_current_user_bol(self):
        for proc in self:
            proc.current_user_can_approve = proc.user_id == self.env.user
            proc.is_dg = self.env.user == self.env.user.company_id.user_dg_id

    @api.multi
    def make_confirm(self):
        if self.env.user != self.user_demandeur_id:
            raise exceptions.Warning("Seul le demandeur peut valider la demande")
        self.state = "confirmed"
        return True

    @api.multi
    def make_treated(self):
        self.state = "treated"
        return True

    @api.multi
    def make_done(self):
        if not self.env.user.company_id.procurment_order_max_value \
                or self.calculate_total_price() <= self.env.user.company_id.procurment_order_max_value:
            return self.make_all_done()
        self.state = "done"
        return True

    @api.multi
    def make_all_done(self):
        self.state = "all_done"
        return True

    @api.multi
    def calculate_total_price(self):
        s = 0
        for line in self.order_line:
            s += line.qty_uom * line.initial_price
        return s


class MailActivty(models.Model):
    _inherit = "mail.activity"
    name = fields.Char("")


class InternalProcurementOrderLine(models.Model):
    _name = "internal.procurement.order.line"

    product_id = fields.Many2one('product.product', 'Article', required=True)
    description = fields.Text('Description', required=True)
    qty_uom = fields.Float('Quantité', required=True)
    uom_id = fields.Many2one('product.uom', 'Unité de mesure')
    note = fields.Text('Observations')
    date_dispo = fields.Datetime('Date de besoin', required=True)
    order_id = fields.Many2one('internal.procurement.order', 'Commande', required=True, ondelete='cascade')
    initial_price = fields.Float('Prix Initial')
    attachement = fields.Binary("Pièce Jointe")

    @api.onchange('product_id')
    def change_product_id(self):
        if self.product_id:
            self.uom_id = self.product_id.uom_id.id
            self.description = self.product_id.name


class HrSection(models.Model):
    _name = "hr.section"
    name = fields.Char("Nom", required=True)
    code = fields.Char("Code", required=True)
    ref = fields.Char(u"Référence", required=True)

