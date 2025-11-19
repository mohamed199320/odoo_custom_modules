# -*- coding: utf-8 -*-
from odoo import http

# class NonConfInherited(http.Controller):
#     @http.route('/non_conf_inherited/non_conf_inherited/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/non_conf_inherited/non_conf_inherited/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('non_conf_inherited.listing', {
#             'root': '/non_conf_inherited/non_conf_inherited',
#             'objects': http.request.env['non_conf_inherited.non_conf_inherited'].search([]),
#         })

#     @http.route('/non_conf_inherited/non_conf_inherited/objects/<model("non_conf_inherited.non_conf_inherited"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('non_conf_inherited.object', {
#             'object': obj
#         })