from django.db import models
from django.contrib.auth.models import User


class LeaveRequest(models.Model):
    LEAVE_REASONS = [
        ('VACATION', 'Vacation / Annual Leave'),
        ('FAMILY', 'Family Emergency'),
        ('PERSONAL', 'Personal Reasons'),
        ('STUDY', 'Study Leave'),
        ('MEDICAL', 'Medical Appointment'),
        ('MATERNITY', 'Maternity / Paternity Leave'),
        ('OTHER', 'Other (Type your own)'),
    ]

    employee = models.ForeignKey(User, on_delete=models.CASCADE)

    reason_choice = models.CharField(
        max_length=20,
        choices=LEAVE_REASONS,
        blank=True,
        null=True
    )

    custom_reason = models.TextField(blank=True, null=True)

    start_date = models.DateField()
    end_date = models.DateField()

    status = models.CharField(
        max_length=10,
        choices=[
            ('PENDING', 'Pending'),
            ('APPROVED', 'Approved'),
            ('REJECTED', 'Rejected'),
        ],
        default='PENDING'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.employee.username} - {self.status}"

    def get_reason(self):
        if self.reason_choice == "OTHER":
            return self.custom_reason
        return self.get_reason_choice_display()