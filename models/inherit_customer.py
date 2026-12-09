from odoo import models,fields
class inherit_customer(models.Model):
    _inherit='res.partner'
    is_event_customer=fields.Boolean(string="Is event customer")
    customer_code=fields.Char(string="Customer code")