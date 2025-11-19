# -*- coding: utf-8 -*-
from odoo import http

# class SuiviAchat(http.Controller):
#     @http.route('/suivi_achat/suivi_achat/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/suivi_achat/suivi_achat/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('suivi_achat.listing', {
#             'root': '/suivi_achat/suivi_achat',
#             'objects': http.request.env['suivi_achat.suivi_achat'].search([]),
#         })

#     @http.route('/suivi_achat/suivi_achat/objects/<model("suivi_achat.suivi_achat"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('suivi_achat.object', {
#             'object': obj
#         })