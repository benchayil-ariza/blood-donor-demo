from django.db import models


class Donor(models.Model):
    BLOOD_TYPES = [
        ("A+", "A+"), ("A-", "A-"), ("B+", "B+"), ("B-", "B-"),
        ("O+", "O+"), ("O-", "O-"), ("AB+", "AB+"), ("AB-", "AB-"),
    ]
    full_name = models.CharField(max_length=150)
    blood_type = models.CharField(max_length=3, choices=BLOOD_TYPES)
    email = models.EmailField()
    barangay = models.CharField(max_length=100)
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.full_name} ({self.blood_type})"


class BloodRequest(models.Model):
    URGENCY_CHOICES = [
        ("normal", "Normal"),
        ("urgent", "Urgent"),
        ("critical", "Critical"),
    ]
    STATUS_CHOICES = [
        ("open", "Open"),
        ("fulfilled", "Fulfilled"),
        ("cancelled", "Cancelled"),
    ]
    patient_name = models.CharField(max_length=150)
    blood_type_needed = models.CharField(max_length=3, choices=Donor.BLOOD_TYPES)
    hospital = models.CharField(max_length=150)
    urgency = models.CharField(max_length=10, choices=URGENCY_CHOICES, default="normal")
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="open")
    date_posted = models.DateTimeField(auto_now_add=True)
    notified_donors = models.ManyToManyField(Donor, blank=True, related_name="alerted_requests")

    def __str__(self):
        return f"{self.blood_type_needed} needed for {self.patient_name}"

    class Meta:
        ordering = ["-date_posted"]