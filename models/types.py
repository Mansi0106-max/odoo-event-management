from odoo import models,fields
 

class types(models.Model):
    _name = 'event.types'
    _description='types'         
    name = fields.Char(string="Event name",required=True)
    event_code = fields.Char(string="Event code")
    description=fields.Text(string="Description")
    event_charge=fields.Float(string="Event charge")
    duration=fields.Float(string="Duration (hours)")
    active=fields.Boolean(string="Active")
    registration_ids=fields.One2many("event.registration",'event_type',string="Registration")