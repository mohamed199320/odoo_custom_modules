# -*- coding: utf-8 -*-
# from odoo import http


# class LotAlertAction(http.Controller):
#     @http.route('/lot_alert_action/lot_alert_action', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/lot_alert_action/lot_alert_action/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('lot_alert_action.listing', {
#             'root': '/lot_alert_action/lot_alert_action',
#             'objects': http.request.env['lot_alert_action.lot_alert_action'].search([]),
#         })

#     @http.route('/lot_alert_action/lot_alert_action/objects/<model("lot_alert_action.lot_alert_action"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('lot_alert_action.object', {
#             'object': obj
#         })
