# -*- coding: utf-8 -*-
from odoo import http

# class ProcOrderOne(http.Controller):
#     @http.route('/proc_order_one/proc_order_one/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/proc_order_one/proc_order_one/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('proc_order_one.listing', {
#             'root': '/proc_order_one/proc_order_one',
#             'objects': http.request.env['proc_order_one.proc_order_one'].search([]),
#         })

#     @http.route('/proc_order_one/proc_order_one/objects/<model("proc_order_one.proc_order_one"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('proc_order_one.object', {
#             'object': obj
#         })