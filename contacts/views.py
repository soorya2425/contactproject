from django.shortcuts import render
from .forms import ContactForm

def contact_form(request):
    message = ""

    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            contact = form.save()
            message = f"Thank you {contact.full_name} for submitting your details!"
    else:
        form = ContactForm()

    return render(request, 'contact_form.html', {'form': form, 'message': message})