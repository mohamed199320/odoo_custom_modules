# -*- coding: utf-8 -*-
# from odoo import http


# class CategEquipInht(http.Controller):
#     @http.route('/categ_equip_inht/categ_equip_inht', auth='public')
#     def index(self, **kw):
#         return "Hello, world"

#     @http.route('/categ_equip_inht/categ_equip_inht/objects', auth='public')
#     def list(self, **kw):
#         return http.request.render('categ_equip_inht.listing', {
#             'root': '/categ_equip_inht/categ_equip_inht',
#             'objects': http.request.env['categ_equip_inht.categ_equip_inht'].search([]),
#         })

#     @http.route('/categ_equip_inht/categ_equip_inht/objects/<model("categ_equip_inht.categ_equip_inht"):obj>', auth='public')
#     def object(self, obj, **kw):
#         return http.request.render('categ_equip_inht.object', {
#             'object': obj
#         })

