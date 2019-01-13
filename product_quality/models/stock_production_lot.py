# -*- coding: utf-8 -*-

from odoo import models, fields, api, _


class StockProductionLot(models.Model):
    _inherit = 'stock.production.lot'
    expiry_state = fields.Selection(compute="_get_product_state",
                                    selection=[('expired', 'Expired'),
                                               ('alert', 'In alert'),
                                               ('normal', 'Normal'),
                                               ('to_remove', 'To remove'),
                                               ('best_before', 'After the best before')],
                                    string='Expiry state')

    @api.multi
    def _get_product_state(self):
        now = fields.Datetime.now()
        for lot in self:
            lot.expiry_state = 'normal'
            if lot.alert_date and lot.life_date < now:
                lot.expiry_state = 'expired'
            elif (lot.alert_date and lot.removal_date and
                              lot.removal_date >= now > lot.alert_date):
                lot.expiry_state = 'alert'
            elif (lot.removal_date and lot.use_date and
                              lot.use_date >= now > lot.removal_date):
                lot.expiry_state = 'to_remove'
            elif (lot.use_date and lot.life_date and
                              lot.life_date >= now > lot.use_date):
                lot.expiry_state = 'best_before'

    @api.model
    def _get_status(self, lot):
        now = fields.date.today()
        if str(lot.alert_date) and str(lot.life_date) < str(now):
            return 'expired'
        elif (str(lot.alert_date) and str(lot.removal_date) and
                          str(lot.removal_date) >= str(now) > str(lot.alert_date)):
            return 'alert'
        elif (str(lot.removal_date) and str(lot.use_date) and
                          str(lot.use_date) >= str(now) > str(lot.removal_date)):
            return 'to_remove'
        elif (str(lot.use_date) and str(lot.life_date) and
                          str(lot.life_date) >= str(now) > str(lot.use_date)):
            return 'best_before'
        return 'normal'

    def _alert_stock_mail(self):
        lots = self.env['stock.production.lot'].search([('life_date', '<=', str(fields.date.today()))])
        if len(lots) >= 1:
            current_date = fields.date.today()
            recipients = self.env['alerted.user'].search([])
            admin = self.env['res.users'].browse(2)
            if recipients:
                template_data = {
                    'subject': 'Stock alert : ' + str(current_date),
                    'body_html': self._body_mail_template(),
                    'email_from': admin.email,
                    'email_to': ", ".join(recipients.mapped("email")),
                }
                template_id = self.env['mail.mail'].create(template_data)
                template_id.send(template_data)

    def _body_mail_template(self):
        now = fields.Datetime.now()
        expired_lots = self.env['stock.production.lot'].search([('life_date', '<', now)])
        alert_expiry_lots = self.env['stock.production.lot'].search([('alert_date', '<=', now)])
        if expired_lots:
            template_body = "{0}<br>" \
                            "{1} <br>" \
                            "<b>Lots : {2} , {3} : {4} <br>" \
                            "</b> {5}<br> " \
                            "<b><i>{6}</i></b>".format(_('Dear user,'),
                                                       _('We would like to inform you that the'
                                                         ' following lots have expired'),
                                                       ', '.join(expired_lots.mapped("name")),
                                                       _("Product"),
                                                       ', '.join(expired_lots.mapped("product_id.name")),

                                                       _('Cordially.'),
                                                       _('Osis Team')
                                                       )
            return template_body

        elif alert_expiry_lots and expired_lots:
            template_body2 = "{0}<br>" \
                             "{1} <br>" \
                             "<b>Lots : {2} , {3} : {4} <br>" \
                             "{5}" \
                             "Lots: {6} Products: {7}" \
                             "</b>{8}<br> " \
                             "<b><i>{9}</i></b>".format(_('Dear user,'),
                                                        _('We would like to inform you that: <br/>'
                                                          '-the following lots have expired'),
                                                        ', '.join(expired_lots.mapped("name")),
                                                        _("Product"),
                                                        ', '.join(expired_lots.mapped("product_id.name")),
                                                        _("And that the following lots will expire soon:"),
                                                        ', '.join(alert_expiry_lots.mapped("name")),
                                                        ', '.join(alert_expiry_lots.mapped("product_id.name")),
                                                        _('Cordially.'),
                                                        _('Osis Team')
                                                        )
            return template_body2
