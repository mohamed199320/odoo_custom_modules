# -*- coding: utf-8 -*-
from odoo import http

# class CancelResarvetion(http.Controller):
#     @http.route('/cancel_resarvetion/cancel_resarvetion/', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/cancel_resarvetion/cancel_resarvetion/objects/', auth='public')
#     def list(self, **kw):
#         return http.request.render('cancel_resarvetion.listing', {
#             'root': '/cancel_resarvetion/cancel_resarvetion',
#             'objects': http.request.env['cancel_resarvetion.cancel_resarvetion'].search([]),
#         })

#     @http.route('/cancel_resarvetion/cancel_resarvetion/objects/<model("cancel_resarvetion.cancel_resarvetion"):obj>/', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('cancel_resarvetion.object', {
#             'object': obj
#         })