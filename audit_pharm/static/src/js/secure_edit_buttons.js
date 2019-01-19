odoo.define('audit_pharm.secure_edit_buttons', function (require) {
"use strict";
    var self = this;
    var FormController = require('web.FormController');
    var core = require('web.core');
    var session = require('web.session');
    var _t = core._t;

    FormController.include({
            open_edit_form: function () {
                var self = this;
                var i = (''+document.URL).search(/id=/i);
                var j = (''+document.URL).search(/&/i);
                var current_id = parseInt((''+document.URL).substring(i+3,j), 10);
                var context = {}
                switch(this.modelName)
                {
                    case 'res.partner': context = {'default_customer_id': current_id};break;
                    case 'product.product': context = {'default_product_id': current_id};break;
                    case 'product.template': context = {'default_product_tmpl_id': current_id};break;
                    case 'stock.production.lot': context = {'default_production_lot_id': current_id};break;
                }
                this._rpc({
                        model: this.modelName,
                        method: 'get_form_data',
                        args:  [current_id],
                    }).done(function(result) {
                        if (result != false)
                        {
                            var res = {
                                'name': result.name,
                                'type': 'ir.actions.act_window',
                                'res_model': result.res_model,
                                'views': [[result.view_id, 'form']],
                                'view_id': result.view_id,
                                'target': 'new'
                            };
                            if (result.res_model == 'res.partner')
                            {
                                res.res_id = current_id;
                            }
                            else
                            {
                                self.do_notify(
                                    _t('Security Check'),
                                    _t('You should pass by the security check to edit this record'),
                                    false
                                );
                                res.context = context
                            }
                            return self.do_action(res);
                        }
                    });
            },
            renderButtons: function ($node) {
                try {
                    this._super.apply(this, arguments);
                    var secure_edit_button = this.$buttons.find('.partner_secure_edit_button');
                    var group = secure_edit_button.attr('groups');
                    if(group)
                    {
                        this._rpc({
                            model: 'res.users',
                            method: 'has_group',
                            args:  [group],
                        }).done(function(result) {
                            if (result == false)
                            {
                                 secure_edit_button.hide();
                            }
                        });
                    }
                    this.$buttons.on('click', '.partner_secure_edit_button', this.open_edit_form.bind(this));
                }
                catch(err) {
                    return
                }
            },
    });
});