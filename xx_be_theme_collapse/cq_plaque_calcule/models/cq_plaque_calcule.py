# -*- coding: utf-8 -*-

from odoo import models, fields, api
import statistics

class cq_plaque_calcule(models.Model):
    _name = 'cq_plaque_calcule.cq_plaque_calcule'

    level = fields.Selection([('Level1', 'Level"1" = 80'), ('Level2', 'Level"2" = 150'),
                              ('Level3', 'Level"3" = 350')], 'Level')
    ref = fields.Float("Référence", digits=(5, 2))

    num_1 = fields.Float('1')
    num_2 = fields.Float('2')
    num_3 = fields.Float('3')
    num_4 = fields.Float('4')
    num_5 = fields.Float('5')
    num_6 = fields.Float('6')
    num_7 = fields.Float('7')
    num_8 = fields.Float('8')
    num_9 = fields.Float('9')
    num_10 = fields.Float('10')
    num1 = fields.Float(string='AVG', compute='comput_num1', store=True)
    nbr1 = fields.Float(string='Tasted Qty', compute='comput_num1', store=True)
    @api.one
    @api.depends('num_1', 'num_2', 'num_3', 'num_4', 'num_5', 'num_6', 'num_7', 'num_8', 'num_9', 'num_10')
    def comput_num1(self):
        i = 0
        s = 0
        if self.num_1 > 0:
            i = i + 1
            s = s + self.num_1
        if self.num_2 > 0:
            i = i + 1
            s = s + self.num_2
        if self.num_3 > 0:
            i = i + 1
            s = s + self.num_3
        if self.num_4 > 0:
            i = i + 1
            s = s + self.num_4
        if self.num_5 > 0:
            i = i + 1
            s = s + self.num_5
        if self.num_6 > 0:
            i = i + 1
            s = s + self.num_6
        if self.num_7 > 0:
            i = i + 1
            s = s + self.num_7
        if self.num_8 > 0:
            i = i + 1
            s = s + self.num_8
        if self.num_9 > 0:
            i = i + 1
            s = s + self.num_9
        if self.num_10 > 0:
            i = i + 1
            s = s + self.num_10
        if i > 0:
            self.num1 = s / i
            self.nbr1=i
        else:
            self.num1 = -1
            self.nbr1=0
    failed_test1 = fields.Float(string='Abnormal Qty', compute='comput_failed_test1', store=True)
    @api.one
    @api.depends('num_1', 'num_2', 'num_3', 'num_4', 'num_5', 'num_6', 'num_7', 'num_8', 'num_9', 'num_10','level')
    def comput_failed_test1(self):
        if self.level:
            if self.level=='Level1':
                i = 0
                if self.num_1 > self.ref+15 or self.num_1 < self.ref-15 and self.num_1!=0 :
                    i = i + 1
                if self.num_2 > self.ref+15 or self.num_2 < self.ref-15 and self.num_2!=0:
                    i = i + 1
                if self.num_3 > self.ref+15 or self.num_3 < self.ref-15 and self.num_3!=0:
                    i = i + 1
                if self.num_4 > self.ref+15 or self.num_4 < self.ref-15 and self.num_4!=0:
                    i = i + 1
                if self.num_5 > self.ref+15 or self.num_5 < self.ref-15 and self.num_5!=0:
                    i = i + 1
                if self.num_6 > self.ref+15 or self.num_6 < self.ref-15 and self.num_6!=0:
                    i = i + 1
                if self.num_7 > self.ref+15 or self.num_7 < self.ref-15 and self.num_7!=0:
                    i = i + 1
                if self.num_8 > self.ref+15 or self.num_8 < self.ref-15 and self.num_8!=0:
                    i = i + 1
                if self.num_9 > self.ref+15 or self.num_9 < self.ref-15 and self.num_9!=0:
                    i = i + 1
                if self.num_10 > self.ref+15 or self.num_10 < self.ref-15 and self.num_10!=0:
                    i = i + 1
                self.failed_test1=i
            if self.level in('Level3','Level2'):
                i = 0
                if self.num_1 > self.ref*1.15 or self.num_1 < self.ref*0.85 and self.num_1!=0 :
                    i = i + 1
                if self.num_2 > self.ref*1.15 or self.num_2 < self.ref*0.85 and self.num_2!=0:
                    i = i + 1
                if self.num_3 > self.ref*1.15 or self.num_3 < self.ref*0.85 and self.num_3!=0:
                    i = i + 1
                if self.num_4 > self.ref*1.15 or self.num_4 < self.ref*0.85 and self.num_4!=0:
                    i = i + 1
                if self.num_5 > self.ref*1.15 or self.num_5 < self.ref*0.85 and self.num_5!=0:
                    i = i + 1
                if self.num_6 > self.ref*1.15 or self.num_6 < self.ref*0.85 and self.num_6!=0:
                    i = i + 1
                if self.num_7 > self.ref*1.15 or self.num_7 < self.ref*0.85 and self.num_7!=0:
                    i = i + 1
                if self.num_8 > self.ref*1.15 or self.num_8 < self.ref*0.85 and self.num_8!=0:
                    i = i + 1
                if self.num_9 > self.ref*1.15 or self.num_9 < self.ref*0.85 and self.num_9!=0:
                    i = i + 1
                if self.num_10 > self.ref*1.15 or self.num_10 < self.ref*0.85 and self.num_10!=0:
                    i = i + 1
                self.failed_test1=i

    mean_sd_1 = fields.Float(string='Mean SD(mg/dl) (1)', compute='compute_mean_sd_1', store=True)
    @api.one
    @api.depends('num1')
    def compute_mean_sd_1(self):
        if self.num1>0:
            samples=[self.num_1, self.num_2, self.num_3, self.num_4, self.num_5, self.num_6, self.num_7, self.num_8,
             self.num_9, self.num_10]
            filtered = filter(lambda sample: sample > 0, samples)
            valeur=list(filtered)
            if len(valeur)>1:
                self.mean_sd_1=statistics.stdev(valeur)
        else:
            self.mean_sd_1=-1
    mean_cv_1 = fields.Float(string='Mean CV(%) (1)', compute='compute_mean_1', store=True)
    @api.one
    @api.depends('num1')
    def compute_mean_1(self):
        if self.num1>0:
            samples=[self.num_1, self.num_2, self.num_3, self.num_4, self.num_5, self.num_6, self.num_7, self.num_8,
             self.num_9, self.num_10]
            filtered = filter(lambda sample: sample > 0, samples)
            valeur=list(filtered)
            if len(valeur)>1:
                self.mean_cv_1=(statistics.stdev(valeur)/self.num1)*100.0
        else:
            self.mean_cv_1=-1


    num_11 = fields.Float('11')
    num_12 = fields.Float('12')
    num_13 = fields.Float('13')
    num_14 = fields.Float('14')
    num_15 = fields.Float('15')
    num_16 = fields.Float('16')
    num_17 = fields.Float('17')
    num_18 = fields.Float('18')
    num_19 = fields.Float('19')
    num_20 = fields.Float('20')
    num2 = fields.Float(string='AVG', compute='comput_num2', store=True)
    nbr2 = fields.Float(string='Tasted Qty', compute='comput_num2', store=True)
    @api.one
    @api.depends('num_11', 'num_12', 'num_13', 'num_14', 'num_15', 'num_16', 'num_17', 'num_18', 'num_19', 'num_20')
    def comput_num2(self):
        i = 0
        s = 0
        if self.num_11 > 0:
            i = i + 1
            s = s + self.num_11
        if self.num_12 > 0:
            i = i + 1
            s = s + self.num_12
        if self.num_13 > 0:
            i = i + 1
            s = s + self.num_13
        if self.num_14 > 0:
            i = i + 1
            s = s + self.num_14
        if self.num_15 > 0:
            i = i + 1
            s = s + self.num_15
        if self.num_16 > 0:
            i = i + 1
            s = s + self.num_16
        if self.num_17 > 0:
            i = i + 1
            s = s + self.num_17
        if self.num_18 > 0:
            i = i + 1
            s = s + self.num_18
        if self.num_19 > 0:
            i = i + 1
            s = s + self.num_19
        if self.num_20 > 0:
            i = i + 1
            s = s + self.num_20
        if i > 0:
            self.num2 = s / i
            self.nbr2=i
        else:
            self.num2 = -1
            self.nbr2 = 0
    failed_test2 = fields.Float(string='Abnormal Qty', compute='comput_failed_test2', store=True)
    @api.one
    @api.depends('num_11', 'num_12', 'num_13', 'num_14', 'num_15', 'num_16', 'num_17', 'num_18', 'num_19', 'num_20','level')
    def comput_failed_test2(self):
        if self.level:
            if self.level=='Level1':
                i = 0
                if self.num_11 > self.ref+15 or self.num_11 < self.ref-15 and self.num_11!=0:
                    i = i + 1
                if self.num_12 > self.ref+15 or self.num_12 < self.ref-15 and self.num_12!=0:
                    i = i + 1
                if self.num_13 > self.ref+15 or self.num_13 < self.ref-15 and self.num_13!=0:
                    i = i + 1
                if self.num_14 > self.ref+15 or self.num_14 < self.ref-15 and self.num_14!=0:
                    i = i + 1
                if self.num_15 > self.ref+15 or self.num_15 < self.ref-15 and self.num_15!=0:
                    i = i + 1
                if self.num_16 > self.ref+15 or self.num_16 < self.ref-15 and self.num_16!=0:
                    i = i + 1
                if self.num_17 > self.ref+15 or self.num_17 < self.ref-15 and self.num_17!=0:
                    i = i + 1
                if self.num_18 > self.ref+15 or self.num_18 < self.ref-15 and self.num_18!=0:
                    i = i + 1
                if self.num_19 > self.ref+15 or self.num_19 < self.ref-15 and self.num_19!=0:
                    i = i + 1
                if self.num_20 > self.ref+15 or self.num_20 < self.ref-15 and self.num_20!=0:
                    i = i + 1
                self.failed_test2=i
            if self.level in('Level3','Level2'):
                i = 0
                if self.num_11 > self.ref*1.15  or self.num_11 < self.ref*0.85  and self.num_11!=0:
                    i = i + 1
                if self.num_12 > self.ref*1.15  or self.num_12 < self.ref*0.85  and self.num_12!=0:
                    i = i + 1
                if self.num_13 > self.ref*1.15  or self.num_13 < self.ref*0.85  and self.num_13!=0:
                    i = i + 1
                if self.num_14 > self.ref*1.15  or self.num_14 < self.ref*0.85  and self.num_14!=0:
                    i = i + 1
                if self.num_15 > self.ref*1.15  or self.num_15 < self.ref*0.85  and self.num_15!=0:
                    i = i + 1
                if self.num_16 > self.ref*1.15  or self.num_16 < self.ref*0.85  and self.num_16!=0:
                    i = i + 1
                if self.num_17 > self.ref*1.15  or self.num_17 < self.ref*0.85  and self.num_17!=0:
                    i = i + 1
                if self.num_18 > self.ref*1.15  or self.num_18 < self.ref*0.85  and self.num_18!=0:
                    i = i + 1
                if self.num_19 > self.ref*1.15  or self.num_19 < self.ref*0.85  and self.num_19!=0:
                    i = i + 1
                if self.num_20 > self.ref*1.15  or self.num_20 < self.ref*0.85  and self.num_20!=0:
                    i = i + 1
                self.failed_test2=i


    mean_sd_2 = fields.Float(string='Mean SD(mg/dl) (2)', compute='compute_mean_sd_2', store=True)
    @api.one
    @api.depends('num2')
    def compute_mean_sd_2(self):
        if self.num2>0:
            samples=[self.num_11, self.num_12, self.num_13, self.num_14, self.num_15, self.num_16,
             self.num_17, self.num_18, self.num_19,self.num_20]
            filtered = filter(lambda sample: sample > 0, samples)
            valeur=list(filtered)
            if len(valeur)>1:
                self.mean_sd_2=statistics.stdev(valeur)
        else:
            self.mean_sd_2=-1
    mean_cv_2 = fields.Float(string='Mean CV(%) (2)', compute='compute_mean_2', store=True)
    @api.one
    @api.depends('num2')
    def compute_mean_2(self):
        if self.num2>0:
            samples=[self.num_11, self.num_12, self.num_13, self.num_14, self.num_15, self.num_16,
             self.num_17, self.num_18, self.num_19,self.num_20]
            filtered = filter(lambda sample: sample > 0, samples)
            valeur=list(filtered)
            if len(valeur)>1:
                self.mean_cv_2=(statistics.stdev(valeur)/self.num2)*100.0
        else:
            self.mean_cv_2=-1



    num_21 = fields.Float('21')
    num_22 = fields.Float('22')
    num_23 = fields.Float('23')
    num_24 = fields.Float('24')
    num_25 = fields.Float('25')
    num_26 = fields.Float('26')
    num_27 = fields.Float('27')
    num_28 = fields.Float('28')
    num_29 = fields.Float('29')
    num_30 = fields.Float('30')
    num3 = fields.Float(string='AVG', compute='comput_num3', store=True)
    nbr3 = fields.Float(string='Tasted Qty', compute='comput_num3', store=True)
    @api.one
    @api.depends('num_21', 'num_22', 'num_23', 'num_24', 'num_25', 'num_26', 'num_27', 'num_28', 'num_29', 'num_30')
    def comput_num3(self):
        i = 0
        s = 0
        if self.num_21 > 0:
            i = i + 1
            s = s + self.num_21
        if self.num_22 > 0:
            i = i + 1
            s = s + self.num_22
        if self.num_23 > 0:
            i = i + 1
            s = s + self.num_23
        if self.num_24 > 0:
            i = i + 1
            s = s + self.num_24
        if self.num_25 > 0:
            i = i + 1
            s = s + self.num_25
        if self.num_26 > 0:
            i = i + 1
            s = s + self.num_26
        if self.num_27 > 0:
            i = i + 1
            s = s + self.num_27
        if self.num_28 > 0:
            i = i + 1
            s = s + self.num_28
        if self.num_29 > 0:
            i = i + 1
            s = s + self.num_29
        if self.num_30 > 0:
            i = i + 1
            s = s + self.num_30
        if i > 0:
            self.num3 = s / i
            self.nbr3=i
        else:
            self.num3 = -1
            self.nbr3=0
    failed_test3 = fields.Float(string='Abnormal Qty', compute='comput_failed_test3', store=True)
    @api.one
    @api.depends('num_21', 'num_22', 'num_23', 'num_24', 'num_25', 'num_26', 'num_27', 'num_28', 'num_29', 'num_30','level')
    def comput_failed_test3(self):
        if self.level:
            if self.level=='Level1':
                i = 0
                if self.num_21 > self.ref+15 or self.num_21 < self.ref-15 and self.num_21!=0:
                    i = i + 1
                if self.num_22 > self.ref+15 or self.num_22 < self.ref-15 and self.num_22!=0:
                    i = i + 1
                if self.num_23 > self.ref+15 or self.num_23 < self.ref-15 and self.num_23!=0:
                    i = i + 1
                if self.num_24 > self.ref+15 or self.num_24 < self.ref-15 and self.num_24!=0:
                    i = i + 1
                if self.num_25 > self.ref+15 or self.num_25 < self.ref-15 and self.num_25!=0:
                    i = i + 1
                if self.num_26 > self.ref+15 or self.num_26 < self.ref-15 and self.num_26!=0:
                    i = i + 1
                if self.num_27 > self.ref+15 or self.num_27 < self.ref-15 and self.num_27!=0:
                    i = i + 1
                if self.num_28 > self.ref+15 or self.num_28 < self.ref-15 and self.num_28!=0:
                    i = i + 1
                if self.num_29 > self.ref+15 or self.num_29 < self.ref-15 and self.num_29!=0:
                    i = i + 1
                if self.num_30 > self.ref+15 or self.num_30 < self.ref-15 and self.num_30!=0:
                    i = i + 1
                self.failed_test3=i
            if self.level in('Level3','Level2'):
                i = 0
                if self.num_21 > self.ref*1.15 or self.num_21 < self.ref*0.85 and self.num_21!=0:
                    i = i + 1
                if self.num_22 > self.ref*1.15 or self.num_22 < self.ref*0.85 and self.num_22!=0:
                    i = i + 1
                if self.num_23 > self.ref*1.15 or self.num_23 < self.ref*0.85 and self.num_23!=0:
                    i = i + 1
                if self.num_24 > self.ref*1.15 or self.num_24 < self.ref*0.85 and self.num_24!=0:
                    i = i + 1
                if self.num_25 > self.ref*1.15 or self.num_25 < self.ref*0.85 and self.num_25!=0:
                    i = i + 1
                if self.num_26 > self.ref*1.15 or self.num_26 < self.ref*0.85 and self.num_26!=0:
                    i = i + 1
                if self.num_27 > self.ref*1.15 or self.num_27 < self.ref*0.85 and self.num_27!=0:
                    i = i + 1
                if self.num_28 > self.ref*1.15 or self.num_28 < self.ref*0.85 and self.num_28!=0:
                    i = i + 1
                if self.num_29 > self.ref*1.15 or self.num_29 < self.ref*0.85 and self.num_29!=0:
                    i = i + 1
                if self.num_30 > self.ref*1.15 or self.num_30 < self.ref*0.85 and self.num_30!=0:
                    i = i + 1
                self.failed_test3=i


    mean_sd_3 = fields.Float(string='Mean SD(mg/dl) (3)', compute='compute_mean_sd_3', store=True)
    @api.one
    @api.depends('num3')
    def compute_mean_sd_3(self):
        if self.num3>0:
            samples=[self.num_21, self.num_22, self.num_23, self.num_24,
             self.num_25,self.num_26, self.num_27, self.num_28, self.num_29,self.num_30]
            filtered = filter(lambda sample: sample > 0, samples)
            valeur=list(filtered)
            if len(valeur)>1:
                self.mean_sd_3=statistics.stdev(valeur)
        else:
            self.mean_sd_3=-1
    mean_cv_3 = fields.Float(string='Mean CV(%) (3)', compute='compute_mean_3', store=True)
    @api.one
    @api.depends('num3')
    def compute_mean_3(self):
        if self.num3>0:
            samples=[self.num_21, self.num_22, self.num_23, self.num_24,
             self.num_25,self.num_26, self.num_27, self.num_28, self.num_29,self.num_30]
            filtered = filter(lambda sample: sample > 0, samples)
            valeur=list(filtered)
            if len(valeur)>1:
                self.mean_cv_3=(statistics.stdev(valeur)/self.num3)*100.0
        else:
            self.mean_cv_3=-1



    num_31 = fields.Float('31')
    num_32 = fields.Float('32')
    num_33 = fields.Float('33')
    num_34 = fields.Float('34')
    num_35 = fields.Float('35')
    num_36 = fields.Float('36')
    num_37 = fields.Float('37')
    num_38 = fields.Float('38')
    num_39 = fields.Float('39')
    num_40 = fields.Float('40')
    num4 = fields.Float(string='AVG', compute='comput_num4', store=True)
    nbr4 = fields.Float(string='Tasted Qty', compute='comput_num4', store=True)

    @api.one
    @api.depends('num_31', 'num_32', 'num_33', 'num_34', 'num_35', 'num_36', 'num_37', 'num_38', 'num_39', 'num_40')
    def comput_num4(self):
        i = 0
        s = 0
        if self.num_31 > 0:
            i = i + 1
            s = s + self.num_31
        if self.num_32 > 0:
            i = i + 1
            s = s + self.num_32
        if self.num_33 > 0:
            i = i + 1
            s = s + self.num_33
        if self.num_34 > 0:
            i = i + 1
            s = s + self.num_34
        if self.num_35 > 0:
            i = i + 1
            s = s + self.num_35
        if self.num_36 > 0:
            i = i + 1
            s = s + self.num_36
        if self.num_37 > 0:
            i = i + 1
            s = s + self.num_37
        if self.num_38 > 0:
            i = i + 1
            s = s + self.num_38
        if self.num_39 > 0:
            i = i + 1
            s = s + self.num_39
        if self.num_40 > 0:
            i = i + 1
            s = s + self.num_40
        if i > 0:
            self.num4 = s / i
            self.nbr4=i
        else:
            self.num4 = -1
            self.nbr4=0
    failed_test4 = fields.Float(string='Abnormal Qty', compute='comput_failed_test4', store=True)

    @api.one
    @api.depends('num_31', 'num_32', 'num_33', 'num_34', 'num_35', 'num_36', 'num_37', 'num_38', 'num_39', 'num_40','level')
    def comput_failed_test4(self):
        if self.level:
            if self.level=='Level1':
                i = 0
                if self.num_31 > self.ref+15 or self.num_31 < self.ref-15 and self.num_31!=0:
                    i = i + 1
                if self.num_32 > self.ref+15 or self.num_32 < self.ref-15 and self.num_32!=0:
                    i = i + 1
                if self.num_33 > self.ref+15 or self.num_33 < self.ref-15 and self.num_33!=0:
                    i = i + 1
                if self.num_34 > self.ref+15 or self.num_34 < self.ref-15 and self.num_34!=0:
                    i = i + 1
                if self.num_35 > self.ref+15 or self.num_35 < self.ref-15 and self.num_35!=0:
                    i = i + 1
                if self.num_36 > self.ref+15 or self.num_36 < self.ref-15 and self.num_36!=0:
                    i = i + 1
                if self.num_37 > self.ref+15 or self.num_37 < self.ref-15 and self.num_37!=0:
                    i = i + 1
                if self.num_38 > self.ref+15 or self.num_38 < self.ref-15 and self.num_38!=0:
                    i = i + 1
                if self.num_39 > self.ref+15 or self.num_39 < self.ref-15 and self.num_39!=0:
                    i = i + 1
                if self.num_40 > self.ref+15 or self.num_40 < self.ref-15 and self.num_40!=0:
                    i = i + 1
                self.failed_test4=i
            if self.level in('Level3','Level2'):
                i = 0
                if self.num_31 > self.ref*1.15 or self.num_31 < self.ref*0.85  and self.num_31!=0:
                    i = i + 1
                if self.num_32 > self.ref*1.15 or self.num_32 < self.ref*0.85  and self.num_32!=0:
                    i = i + 1
                if self.num_33 > self.ref*1.15 or self.num_33 < self.ref*0.85  and self.num_33!=0:
                    i = i + 1
                if self.num_34 > self.ref*1.15 or self.num_34 < self.ref*0.85  and self.num_34!=0:
                    i = i + 1
                if self.num_35 > self.ref*1.15 or self.num_35 < self.ref*0.85  and self.num_35!=0:
                    i = i + 1
                if self.num_36 > self.ref*1.15 or self.num_36 < self.ref*0.85  and self.num_36!=0:
                    i = i + 1
                if self.num_37 > self.ref*1.15 or self.num_37 < self.ref*0.85  and self.num_37!=0:
                    i = i + 1
                if self.num_38 > self.ref*1.15 or self.num_38 < self.ref*0.85  and self.num_38!=0:
                    i = i + 1
                if self.num_39 > self.ref*1.15 or self.num_39 < self.ref*0.85  and self.num_39!=0:
                    i = i + 1
                if self.num_40 > self.ref*1.15 or self.num_40 < self.ref*0.85  and self.num_40!=0:
                    i = i + 1
                self.failed_test4=i


    mean_sd_4 = fields.Float(string='Mean SD(mg/dl) (4)', compute='compute_mean_sd_4', store=True)
    @api.one
    @api.depends('num4')
    def compute_mean_sd_4(self):
        if self.num4>0:
            samples=[self.num_31, self.num_32, self.num_33, self.num_34,
             self.num_35,self.num_36, self.num_37, self.num_38, self.num_39,self.num_40]
            filtered = filter(lambda sample: sample > 0, samples)
            valeur=list(filtered)
            if len(valeur)>1:
                self.mean_sd_4=statistics.stdev(valeur)
        else:
            self.mean_sd_4=-1
    mean_cv_4 = fields.Float(string='Mean CV(%) (4)', compute='compute_mean_4', store=True)

    @api.one
    @api.depends('num4')
    def compute_mean_4(self):
        if self.num4>0:
            samples=[self.num_31, self.num_32, self.num_33, self.num_34,
             self.num_35,self.num_36, self.num_37, self.num_38, self.num_39,self.num_40]
            filtered = filter(lambda sample: sample > 0, samples)
            valeur=list(filtered)
            if len(valeur)>1:
                self.mean_cv_4=(statistics.stdev(valeur)/self.num4)*100.0
        else:
            self.mean_cv_4=-1





    num = fields.Float(string='AVG', compute='compute_num', store=True)
    nbr = fields.Float(string='Tasted Qty', compute='compute_nbr', store=True)
    failed_test = fields.Float(string='Abnormal Qty', compute='compute_ft', store=True)
    passed_rate = fields.Float(string='Pass Rate≥95%', compute='compute_pass', store=True)

    @api.one
    @api.depends('num1','num2','num3','num4')
    def compute_num(self):
        i = s = 0
        if self.num1>0:
            i=i+1
            s=s+self.num1
        if self.num2>0:
            i=i+1
            s=s+self.num2
        if self.num3>0:
            i=i+1
            s=s+self.num3
        if self.num4>0:
            i=i+1
            s=s+self.num4
        if i>0:
            self.num=s/i
        else:
            self.num=-1

    @api.one
    @api.depends('nbr1','nbr2','nbr3','nbr4')
    def compute_nbr(self):
        self.nbr=self.nbr1+self.nbr2+self.nbr3+self.nbr4

    @api.one
    @api.depends('failed_test1','failed_test2','failed_test3','failed_test4')
    def compute_ft(self):
        self.failed_test=self.failed_test1+self.failed_test2+self.failed_test3+self.failed_test4

    @api.one
    @api.depends('nbr','failed_test')
    def compute_pass(self):
        if self.nbr>0:
            self.passed_rate=((self.nbr-self.failed_test)/self.nbr)*100.0
        else:
            self.passed_rate=-1
    mean_sd = fields.Float(string='Mean SD(mg/dl)', compute='compute_mean_sd', store=True)

    @api.one
    @api.depends('num')
    def compute_mean_sd(self):
        if self.num>0:
            samples=[self.num_1, self.num_2, self.num_3, self.num_4, self.num_5, self.num_6, self.num_7, self.num_8,
             self.num_9, self.num_10,self.num_11, self.num_12, self.num_13, self.num_14, self.num_15, self.num_16,
             self.num_17, self.num_18, self.num_19,self.num_20,self.num_21, self.num_22, self.num_23, self.num_24,
             self.num_25,self.num_26, self.num_27, self.num_28, self.num_29,self.num_30,self.num_31, self.num_32,
             self.num_33, self.num_34, self.num_35, self.num_36, self.num_37, self.num_38, self.num_39,self.num_40]
            filtered = filter(lambda sample: sample > 0, samples)
            valeur=list(filtered)
            if len(valeur)>1:
                if self.level == 'Level1':
                    self.mean_sd=statistics.stdev(valeur)
                else:
                    self.mean_sd=0
        else:
            self.mean_sd=-1
    mean_cv = fields.Float(string='Mean CV(%)', compute='compute_mean', store=True)

    @api.one
    @api.depends('num')
    def compute_mean(self):
        if self.num>0:
            samples=[self.num_1, self.num_2, self.num_3, self.num_4, self.num_5, self.num_6, self.num_7, self.num_8,
             self.num_9, self.num_10,self.num_11, self.num_12, self.num_13, self.num_14, self.num_15, self.num_16,
             self.num_17, self.num_18, self.num_19,self.num_20,self.num_21, self.num_22, self.num_23, self.num_24,
             self.num_25,self.num_26, self.num_27, self.num_28, self.num_29,self.num_30,self.num_31, self.num_32,
             self.num_33, self.num_34, self.num_35, self.num_36, self.num_37, self.num_38, self.num_39,self.num_40]
            filtered = filter(lambda sample: sample > 0, samples)
            valeur=list(filtered)
            if len(valeur)>1:
                if self.level == 'Level1':
                    self.mean_cv=0
                else:
                    self.mean_cv=(statistics.stdev(valeur)/self.num)*100.0
        else:
            self.mean_cv=-1

    vial_bias = fields.Float(string='Vial Bias (mg/dL)', compute='compute_vial_bias', store=True)
    @api.one
    @api.depends('num')
    def compute_vial_bias(self):
        if self.level == 'Level1':
            self.vial_bias=self.num-self.ref
        else:
            self.vial_bias=0

    vial_bias_p = fields.Float(string='Vial Bias (%)', compute='compute_vial_bias_p', store=True)
    @api.one
    @api.depends('num')
    def compute_vial_bias_p(self):
        if self.ref>0:
            if self.level=='Level1':
                self.vial_bias_p=0
            else:
                self.vial_bias_p=((-self.ref+self.num)/self.ref)*100.0
        else:
            self.vial_bias_p=-1


    min = fields.Float(string='MIN', compute='compute_min_max', store=True)
    max = fields.Float(string='MAX', compute='compute_min_max', store=True)

    @api.one
    @api.depends('num')
    def compute_min_max(self):
        if self.nbr>0:
            samples=[self.num_1, self.num_2, self.num_3, self.num_4, self.num_5, self.num_6, self.num_7, self.num_8,
             self.num_9, self.num_10,self.num_11, self.num_12, self.num_13, self.num_14, self.num_15, self.num_16,
             self.num_17, self.num_18, self.num_19,self.num_20,self.num_21, self.num_22, self.num_23, self.num_24,
             self.num_25,self.num_26, self.num_27, self.num_28, self.num_29,self.num_30,self.num_31, self.num_32,
             self.num_33, self.num_34, self.num_35, self.num_36, self.num_37, self.num_38, self.num_39,self.num_40]
            filtered = filter(lambda sample: sample > 0, samples)
            valeur=list(filtered)
            self.min=min(valeur)
            self.max=max(valeur)
