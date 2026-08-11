from django.shortcuts import render, redirect, get_object_or_404
from django.core.mail import send_mail
from django.contrib import messages
from .models import Donor, BloodRequest
from .forms import DonorForm, BloodRequestForm


def dashboard(request):
    context = {
        "total_donors": Donor.objects.count(),
        "open_requests": BloodRequest.objects.filter(status="open").count(),
        "requests": BloodRequest.objects.all()[:10],
    }
    return render(request, "core/dashboard.html", context)


def donor_list(request):
    donors = Donor.objects.all()
    return render(request, "core/donor_list.html", {"donors": donors})


def donor_add(request):
    if request.method == "POST":
        form = DonorForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Donor registered.")
            return redirect("donor_list")
    else:
        form = DonorForm()
    return render(request, "core/donor_form.html", {"form": form})


def request_list(request):
    requests_qs = BloodRequest.objects.all()
    return render(request, "core/request_list.html", {"requests": requests_qs})


def request_add(request):
    if request.method == "POST":
        form = BloodRequestForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Blood request posted.")
            return redirect("request_list")
    else:
        form = BloodRequestForm()
    return render(request, "core/request_form.html", {"form": form})


def notify_matching_donors(request, request_id):
    """
    THE INTEGRATION STEP:
    This is where the system talks to an outside service (here: email,
    later in your real project: an SMS gateway API like Semaphore).
    The pattern is identical -- find matches, then call the external
    service once per match.
    """
    blood_request = get_object_or_404(BloodRequest, pk=request_id)
    matching_donors = Donor.objects.filter(
        blood_type=blood_request.blood_type_needed,
        is_available=True,
    )

    notified_count = 0
    for donor in matching_donors:
        send_mail(
            subject=f"Urgent: {blood_request.blood_type_needed} blood needed at {blood_request.hospital}",
            message=(
                f"Hi {donor.full_name},\n\n"
                f"A patient ({blood_request.patient_name}) at {blood_request.hospital} "
                f"needs {blood_request.blood_type_needed} blood.\n"
                f"Urgency: {blood_request.get_urgency_display()}\n\n"
                f"If you're available to donate, please contact the hospital directly."
            ),
            from_email="alerts@blooddonor-demo.local",
            recipient_list=[donor.email],
            fail_silently=False,
        )
        blood_request.notified_donors.add(donor)
        notified_count += 1

    messages.success(request, f"Notified {notified_count} matching donor(s). Check your terminal to see the 'emails'.")
    return redirect("request_list")