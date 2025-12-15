from odoo import fields, models

class HrEmployee(models.Model):
    _inherit = 'hr.employee'

    x_personal_mobile = fields.Char(string='Personal Mobile')
    x_skype           = fields.Char(string='Skype')
    x_telegram        = fields.Char(string='Telegram')
    x_zalo            = fields.Char(string='Zalo')
    x_facebook        = fields.Char(string='Facebook')
    x_linkedin        = fields.Char(string='LinkedIn')
    x_github          = fields.Char(string='GitHub')
    x_nickname        = fields.Char(string='Nickname')
    x_hobbies         = fields.Text(string='Hobbies')