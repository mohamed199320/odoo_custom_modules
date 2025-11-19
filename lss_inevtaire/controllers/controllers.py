# -*- coding: utf-8 -*-
from odoo import http

# class LssInevtaire(http.Controller):
#     @http.route('/lss_inevtaire/lss_inevtaire/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/lss_inevtaire/lss_inevtaire/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('lss_inevtaire.listing', {
#             'root': '/lss_inevtaire/lss_inevtaire',
#             'objects': http.request.env['lss_inevtaire.lss_inevtaire'].search([]),
#         })

#     @http.route('/lss_inevtaire/lss_inevtaire/objects/<model("lss_inevtaire.lss_inevtaire"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('lss_inevtaire.object', {
#             'object': obj
#         })