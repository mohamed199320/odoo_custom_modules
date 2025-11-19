# -*- coding: utf-8 -*-
from odoo import http

# class NonConfInherit(http.Controller):
#     @http.route('/non_conf_inherit/non_conf_inherit/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/non_conf_inherit/non_conf_inherit/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('non_conf_inherit.listing', {
#             'root': '/non_conf_inherit/non_conf_inherit',
#             'objects': http.request.env['non_conf_inherit.non_conf_inherit'].search([]),
#         })

#     @http.route('/non_conf_inherit/non_conf_inherit/objects/<model("non_conf_inherit.non_conf_inherit"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('non_conf_inherit.object', {
#             'object': obj
#         })