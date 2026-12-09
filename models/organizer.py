from odoo import models,fields
class organizer(models.Model):
    _name = 'event.organizer'
    _description='organizer'      
    name = fields.Char(string="organizer name",required=True)
    phone = fields.Char(string="Phone")
    email=fields.Char(string="Email")
    experience=fields.Integer(string="Experience")
    specialization=fields.Many2many("event.types",string="Specialization") 
    active=fields.Boolean(string="Active")
