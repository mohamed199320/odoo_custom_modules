# -*- coding: utf-8 -*-
# from odoo import http


# class LotLink(http.Controller):
#     @http.route('/lot_link/lot_link', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/lot_link/lot_link/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('lot_link.listing', {
#             'root': '/lot_link/lot_link',
#             'objects': http.request.env['lot_link.lot_link'].search([]),
#         })

#     @http.route('/lot_link/lot_link/objects/<model("lot_link.lot_link"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('lot_link.object', {
#             'object': obj
#         })
