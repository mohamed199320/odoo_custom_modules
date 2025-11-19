# -*- coding: utf-8 -*-
from odoo import http

# class NonConfLatyout(http.Controller):
#     @http.route('/non_conf_latyout/non_conf_latyout/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/non_conf_latyout/non_conf_latyout/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('non_conf_latyout.listing', {
#             'root': '/non_conf_latyout/non_conf_latyout',
#             'objects': http.request.env['non_conf_latyout.non_conf_latyout'].search([]),
#         })

#     @http.route('/non_conf_latyout/non_conf_latyout/objects/<model("non_conf_latyout.non_conf_latyout"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('non_conf_latyout.object', {
#             'object': obj
#         })