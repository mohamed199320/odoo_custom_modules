# -*- coding: utf-8 -*-
from odoo import http

# class MrpTrs(http.Controller):
#     @http.route('/mrp_trs/mrp_trs/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/mrp_trs/mrp_trs/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('mrp_trs.listing', {
#             'root': '/mrp_trs/mrp_trs',
#             'objects': http.request.env['mrp_trs.mrp_trs'].search([]),
#         })

#     @http.route('/mrp_trs/mrp_trs/objects/<model("mrp_trs.mrp_trs"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('mrp_trs.object', {
#             'object': obj
#         })