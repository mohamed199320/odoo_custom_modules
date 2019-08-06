# -*- coding: utf-8 -*-

from odoo import models, fields, api, _
from odoo.tools.float_utils import float_round


class StockProductionLot(models.Model):
    _inherit = 'stock.production.lot'
    expiry_state = fields.Selection(compute="_get_product_state",
                                    selection=[('expired', 'Expired'),
                                               ('alert', 'In alert'),
                                               ('normal', 'Normal')],
                                    string='Expiry state')

    @api.multi
    def _get_product_state(self):
        for lot in self:
            lot.expiry_state = self._get_status(lot)

    @api.model
    def _get_status(self, lot):
        now = fields.datetime.today()
        if str(lot.life_date) <= str(now):
            return 'expired'
        elif str(lot.alert_date) <= str(now):
            return 'alert'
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

    # @api.model
    # def _transfer_expired_lot(self):
    #     location_src_id = self.env['stock.location'].search([('name', '=', 'EE')])
    #     mgmp_src_id = self.env['stock.location'].search([('name', '=', 'MGMP'), ('location_id', '=', location_src_id.id)])
    #     pf_src_id = self.env['stock.location'].search([('name', '=', 'MGEXP'), ('location_id', '=', location_src_id.id)])
    #     location_dest_id = self.env.ref('product_quality.expired_location')
    #     location_mp_id = self.env.ref('product_quality.expired_mp_location')
    #     location_pf_id = self.env.ref('product_quality.expired_pf_location')
    #     mp_categ = self.env.ref('product_pharm.product_category_type_mp')
    #     pf_categ = self.env.ref('product_pharm.product_category_type_pf')
    #     quant_object = self.env['stock.quant']
    #
    #     lot_ids = self.env['stock.production.lot'].search([
    #         ('life_date', '<=', str(fields.date.today())),
    #     ])
    #     mp_lot_ids = lot_ids.filtered(
    #         lambda lot: lot.product_id.categ_id.type_id == mp_categ and quant_object._get_available_quantity(
    #             product_id=lot.product_id,
    #             lot_id=lot,
    #             location_id=mgmp_src_id,
    #             strict=True,
    #             allow_negative=True) > 0)
    #     pf_lot_ids = lot_ids.filtered(
    #         lambda lot: lot.product_id.categ_id.type_id == pf_categ and quant_object._get_available_quantity(
    #             product_id=lot.product_id,
    #             lot_id=lot,
    #             location_id=pf_src_id,
    #             strict=True,
    #             allow_negative=True) > 0)
    #     lot_ids = mp_lot_ids + pf_lot_ids
    #     if lot_ids:
    #         picking_id = self.env['stock.picking'].create({
    #             'picking_type_id': self.env.ref('product_quality.expired_stock_transfer_picking_type').id,
    #             'company_id': self.env.user.company_id.id,
    #             'location_dest_id': location_dest_id.id,
    #             'location_id': location_src_id.id,
    #             'origin': _('EXPIRED'),
    #         })
    #         product_ids = lot_ids.mapped('product_id')
    #         for product in product_ids:
    #             lots = lot_ids.filtered(lambda lot: lot.product_id == product)
    #             try:
    #                 quantity = sum([
    #                         float_round(
    #                             quant_object._get_available_quantity(
    #                                 product_id=lot.product_id,
    #                                 lot_id=lot,
    #                                 location_id=location_mp_id,
    #                                 strict=True,
    #                                 allow_negative=True
    #                             ),
    #                             precision_rounding=product.uom_id.rounding,
    #                             rounding_method='HALF-UP'
    #                         )
    #                         +
    #                         float_round(
    #                             quant_object._get_available_quantity(
    #                                 product_id=lot.product_id,
    #                                 lot_id=lot,
    #                                 location_id=location_pf_id,
    #                                 strict=True,
    #                                 allow_negative=True
    #                             ),
    #                             precision_rounding=product.uom_id.rounding,
    #                             rounding_method='HALF-UP'
    #                         )
    #                         for lot in lots
    #                     ])
    #                 move_id = self.env['stock.move'].create({
    #                     'name': '/',
    #                     'state': 'waiting',
    #                     'company_id': self.env.user.company_id.id,
    #                     'product_id': product.id,
    #                     'product_uom_qty': quantity,
    #                     'product_uom': product.uom_id.id,
    #                     'date': fields.datetime.now(),
    #                     'date_expected': fields.datetime.now(),
    #                     'location_dest_id': location_dest_id.id,
    #                     'location_id': location_src_id.id,
    #                     'picking_id': picking_id.id,
    #                 })
    #                 for lot in lots:
    #                     quants = quant_object._gather(
    #                         product_id=lot.product_id,
    #                         location_id=location_src_id,
    #                         lot_id=lot,
    #                     ).filtered(lambda quant: quant.quantity > 0)
    #                     for quant in quants:
    #                         uom_qty = float_round(
    #                             quant.quantity-quant.reserved_quantity,
    #                             precision_rounding=product.uom_id.rounding,
    #                             rounding_method='HALF-UP'
    #                         ) if product.uom_id.rounding == 1 else (quant.quantity-quant.reserved_quantity)
    #                         self.env['stock.move.line'].create({
    #                             'location_dest_id': location_mp_id.id if lot.product_id.categ_id.type_id == mp_categ else location_pf_id.id,
    #                             'location_id': quant.location_id.id,
    #                             'lot_id': lot.id,
    #                             'move_id': move_id.id,
    #                             'product_id': product.id,
    #                             'product_uom_id': product.uom_id.id,
    #                             'product_uom_qty': uom_qty,
    #                             'qty_done': uom_qty,
    #                             'picking_id': picking_id.id,
    #                         })
    #                         quant_object._update_reserved_quantity(
    #                             product,
    #                             quant.location_id,
    #                             uom_qty,
    #                             lot
    #                         )
    #             except:
    #                 pass
    #         picking_id.action_confirm()
    #         picking_id.action_assign()
    #     self._notify_users(picking_id, lot_ids)

    @api.model
    def _notify_users(self, picking_id, lot_ids):
        activity_env = self.env['mail.activity']
        activity_type = self.env.ref("product_quality.improper_stock_activity_type")
        model = self.env['ir.model'].search([('model', "=", "stock.picking")], limit=1)
        for user in self.env['res.users'].search([]).filtered(
                lambda u: u.has_group('stock.group_stock_manager')):
            data = {
                'res_id': picking_id.id,
                'res_model_id': model.id,
                'activity_type_id': activity_type.id,
                'note': _('odoo has prepared a transfer of expired lots, noted below, '
                          'to improper stock please check the transfer then validate it.'
                          '\n Expired lots: %s') % ' ,'.join(lot_ids.mapped('name')),
                'summary': _('Expired lots transfer'),
                'user_id': user.id,
                'date_deadline': fields.datetime.today()
            }
            activity_env.sudo().create(data)

    @api.model
    def _transfer_expired_lot(self):
        location_src_id = self.env['stock.location'].search([('name', '=', 'EE')])
        location_dest_id = self.env.ref('product_quality.expired_location')
        location_mp_id = self.env.ref('product_quality.expired_mp_location')
        location_pf_id = self.env.ref('product_quality.expired_pf_location')
        mp_categ = self.env.ref('product_pharm.product_category_type_mp')
        quant_object = self.env['stock.quant']
        now = fields.datetime.now()
        lot_ids = self.env['stock.production.lot'].search([
            # ('life_date', '<=', str(fields.date.today())),
            ('id', '=', 80299)
        ])
        quants = lot_ids.mapped('quant_ids').filtered(
            lambda quant: quant.location_id.usage == 'internal' and quant.location_id not in (
                location_dest_id,
                location_mp_id,
                location_pf_id
            )
        )
        moves = []
        for product in quants.mapped('product_id'):
            move_lines = []
            product_quants = quants.filtered(lambda quant: quant.product_id == product)
            total_qty = 0
            move_values = {
                'name': '/',
                'state': 'waiting',
                'company_id': self.env.user.company_id.id,
                'product_id': product.id,
                'product_uom': product.uom_id.id,
                'date': now,
                'date_expected': now,
                'location_dest_id': location_dest_id.id,
                'location_id': location_src_id.id,
            }
            for quant in product_quants:
                quantity = float_round(
                    quant.quantity,
                    precision_digits=4
                ) - float_round(
                    quant.reserved_quantity,
                    precision_digits=4
                )
                import pdb
                pdb.set_trace()
                if quantity > 0:
                    try:
                        quant_object._update_reserved_quantity(
                            product,
                            quant.location_id,
                            quantity,
                            quant.lot_id
                        )
                        total_qty += quantity
                        move_line_values = {
                            'location_dest_id': location_mp_id.id
                            if quant.lot_id.product_id.categ_id.type_id == mp_categ
                            else location_pf_id.id,
                            'location_id': quant.location_id.id,
                            'lot_id': quant.lot_id.id,
                            'product_id': product.id,
                            'product_uom_id': product.uom_id.id,
                            'product_uom_qty': quantity,
                            'qty_done': quantity,
                        }
                        move_lines.append((0, 0, move_line_values))
                    except:
                        pass
            if move_lines:
                move_values['product_uom_qty'] = total_qty
                move_values['move_line_ids'] = move_lines
                moves.append((0, 0, move_values))
        # picking_id = self.env['stock.picking'].create({
        #     'picking_type_id': self.env.ref('product_quality.expired_stock_transfer_picking_type').id,
        #     'company_id': self.env.user.company_id.id,
        #     'location_dest_id': location_dest_id.id,
        #     'location_id': location_src_id.id,
        #     'origin': _('EXPIRED'),
        #     'move_ids_without_package': moves
        # })
        # picking_id.action_confirm()
        # picking_id.action_assign()
