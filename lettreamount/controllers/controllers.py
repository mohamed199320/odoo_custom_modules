# -*- coding: utf-8 -*-
from odoo import http

# class Lettreamount(http.Controller):
#     @http.route('/lettreamount/lettreamount/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/lettreamount/lettreamount/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('lettreamount.listing', {
#             'root': '/lettreamount/lettreamount',
#             'objects': http.request.env['lettreamount.lettreamount'].search([]),
#         })

#     @http.route('/lettreamount/lettreamount/objects/<model("lettreamount.lettreamount"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('lettreamount.object', {
#             'object': obj
#         })