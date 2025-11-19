# -*- coding: utf-8 -*-

# -*- coding: utf-8 -*-

from odoo import models, fields, api
import pdb
from odoo.exceptions import  ValidationError
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
import warnings


class non_conf_inherited(models.Model):
     _inherit = 'mgmtsystem.nonconformity'
     check_email = fields.Boolean('Envoyer des mails automatique',default=True)


     @api.multi
     def write(self, values):
         campus_write = super(non_conf_inherited, self).write(values)
         self._sendEmail2()
         #pdb.set_trace()
         return campus_write


     def _sendEmail2(self):
         if self.check_email:
                     try:
                         fromaddr = "odoo.10.labosalem@gmail.com"
                         maint_user_ids = self.env['res.users'].search([]).filtered(
                             lambda u: u.has_group('mgmtsystem.group_mgmtsystem_manager'))
                         maint_user_ids = ", ".join(maint_user_ids.mapped("login"))
                         emails= [user.login for user in self.responsible_secondaire_ids]
                         emails=','.join(emails)
                         emails =emails+','+str(self.responsible_user_id.login) + ','+str(self.manager_user_id.login) + ','+ str(self.user_id.login)
                         emails=emails+','+maint_user_ids
                         toaddr = emails.split(',')
                         msg = MIMEMultipart()
                         msg['From'] = fromaddr
                         msg['To'] = emails
                         #", ".join(toaddr)
                         msg['Subject'] = 'Non-conformité N°: '+str(self.ref)
                         body = 'Merci de consulter la Non-conformité N°: '+str(self.ref) +' \n Description: ' +str(self.description)
                         msg.attach(MIMEText(body, 'plain'))
                         server = smtplib.SMTP('smtp.gmail.com', 587)
                         server.starttls()
                         server.login(fromaddr, "kzddzurdrjbjcijv")
                         text = msg.as_string()
                         server.sendmail(fromaddr, toaddr, text)
                         server.quit()
                     except:
                        print()

     def _sendEmail(self):
            pdb.set_trace()

            mail_pool = self.env['mail.mail']
            values = {}
            values.update({'subject': 'Non-confermité N: '+str(self.ref)})
            msg='a.chalal@labosalem.com,m.belgacem@labosalem.com,m.bessou@labosalem.com,'+str(self.responsible_user_id.login)+','
            +str(self.manager_user_id.login)+','+str(self.user_id.login)
            values.update({'email_to': 'a.chalal@labosalem.com,m.belgacem@labosalem.com,m.bessou@labosalem.com,'
                                       +str(self.responsible_user_id.login)})
            values.update({'email_cc': ''+str(self.manager_user_id.login)+','+str(self.user_id.login)})
            values.update({'body_html': 'Il ya eu des changements sur la Non-confermité N: '+str(self.ref) +'. Merci de les verifier.'})
            values.update({'body': 'Non-Conformité'})
            msg_id = mail_pool.create(values)
            #_logger.error(str(msg_id))
            if msg_id:
                result = msg_id.send([msg_id])
