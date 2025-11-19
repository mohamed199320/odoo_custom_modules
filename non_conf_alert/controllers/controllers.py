# -*- coding: utf-8 -*-
from odoo import http

# class NonConfAlert(http.Controller):
#     @http.route('/non_conf_alert/non_conf_alert/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/non_conf_alert/non_conf_alert/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('non_conf_alert.listing', {
#             'root': '/non_conf_alert/non_conf_alert',
#             'objects': http.request.env['non_conf_alert.non_conf_alert'].search([]),
#         })

#     @http.route('/non_conf_alert/non_conf_alert/objects/<model("non_conf_alert.non_conf_alert"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('non_conf_alert.object', {
#             'object': obj
#         })