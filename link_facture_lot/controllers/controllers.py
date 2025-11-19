# -*- coding: utf-8 -*-
# from odoo import http


# class LinkFactureLot(http.Controller):
#     @http.route('/link_facture_lot/link_facture_lot', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/link_facture_lot/link_facture_lot/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('link_facture_lot.listing', {
#             'root': '/link_facture_lot/link_facture_lot',
#             'objects': http.request.env['link_facture_lot.link_facture_lot'].search([]),
#         })

#     @http.route('/link_facture_lot/link_facture_lot/objects/<model("link_facture_lot.link_facture_lot"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('link_facture_lot.object', {
#             'object': obj
#         })
