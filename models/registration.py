from odoo import models,fields,api
from odoo.exceptions import UserError
class registration(models.Model):
    _name = 'event.registration'
    _description='registration' 
    _rec_name = 'number'
    number = fields.Char(string="Registration Number")     
    customer_name = fields.Many2one('res.partner',string="Name",required=True,store=True)   
    event_type=fields.Many2one("event.types",string="Event Type")
    event_date = fields.Date(string="Event date")
    phone=fields.Char(string="phone")
    email=fields.Char(string="email")               
    total_amount=fields.Float(string="Total amount",compute="compute_total",store=True)
    duration=fields.Float(related="event_type.duration",string="Duration")    
    organizer=fields.Many2many("event.organizer",string="organizer")
    confirmation_notes=fields.Text(string="Confirmation Notes")
    completion_notes=fields.Text(string="Completion Notes")
    notes=fields.Text(string="Notes")
    status=fields.Selection([('draft','Draft'),('confirmed','Confirmed'),('In Progress','In Progress'),('done','Done'),('cancelled','Cancelled')],default="draft",string="Status")
    event_line_ids=fields.One2many("event.registration_line",'registration_id',string="Event line")

# --------------onchange------------------------------------------
    @api.onchange('customer_name')
    def onchange_customer(self):
        self.phone=self.customer_name.phone
        self.email=self.customer_name.email

# --------------compute total----------------

    @api.depends('event_line_ids')
    def compute_total(self):
        for rec in self:
            total=0
            for line in rec.event_line_ids:
                total+=line.subtotal
            rec.total_amount=total
            # total=sum(rec.event_line_ids.mapped('subtotal'))

    #----- buttons methods--------------------

    def action_confirm(self):
        self.status='confirmed'
        # for rec in self:
        #     if rec.status=='confirmed':
        #         rec.write({'confirmation_notes':'confirm registration'})

    def action_inprogress(self):
        self.status='In Progress'

    def action_complete(self):
        self.status='done'

    def action_cancel(self):
        self.status='cancelled'

    def action_draft(self):
        self.status='draft'   
    

    # ---------override unlink()----------------

    def unlink(self):
        for rec in self:
            if rec.status=='confirmed':
                raise UserError("you can not delete confirmed registration")
        res=super(registration,self).unlink()

    def unlink(self):
        for rec in self:
            if rec.status=='In Progress':
                raise UserError("you can not delete In Progress registration")
        res=super(registration,self).unlink()

    def unlink(self):
        for rec in self:
            if rec.status=='done':
                raise UserError("you can not delete complete registration")
        res=super(registration,self).unlink()
            

    # ----------override write()----------

    def write(self,vals):  
        if vals.get('status')=='confirmed':
            vals['confirmation_notes']='confirm registration'
        if vals.get('status')=='done':
            vals['completion_notes']='complete registration'
        res=super(registration,self).write(vals)   
        return res
    

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if not vals.get('number'):
                vals['number'] = self.env['ir.sequence'].next_by_code('event.registration')
        return super().create(vals_list)
# -----------registration line model-----------------------------------

class registration_line(models.Model):
    _name = 'event.registration_line'
    _description='registration line'   
    registration_id = fields.Many2one("event.registration",string="Registration")  
    event_item=fields.Many2one("event.types",string="Event Item")
    description=fields.Char(string="Description")
    quantity=fields.Integer(string="Quantity") 
    duration=fields.Float(related="event_item.duration",string="Duration")
    unit_price=fields.Float(related='event_item.event_charge',string="Unit price",store=True)       
    subtotal=fields.Float(string="Sub Total",compute='compute_subtotal',store=True)
    @api.depends('quantity','unit_price')
    def compute_subtotal(self):
        for rec in self:
            rec.subtotal=rec.quantity*rec.unit_price
















