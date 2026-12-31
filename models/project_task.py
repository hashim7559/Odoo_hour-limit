# -*- coding: utf-8 -*-
from odoo import fields, models, api
from odoo.exceptions import UserError
class ProjectTask(models.Model):
    '''
    this class used to inherit the project task model to add hours per day limit
    and add check constraints if its excluded raise a UserError.
    '''
    _inherit = 'project.task'

    hours_per_day=fields.Integer('Hours per day')

    @api.constrains('hours_per_day','timesheet_ids')
    def _check_hours_per_day(self):
        for record in self:
            timesheets=record.timesheet_ids
            employees = timesheets.mapped('employee_id')

            for employee in employees:
                result = timesheets.filtered(lambda t: t.employee_id == employee)
                grouped_result = result.grouped('date')
                for line in grouped_result:
                    out= sum(grouped_result[line].mapped('unit_amount'))
                    if out > record.hours_per_day:
                        raise UserError(f'The hours per day will reached! '
                                        f'hour limit is {record.hours_per_day} hours')
