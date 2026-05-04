from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from django.http import HttpResponseRedirect
from django.urls import reverse

def home(request):
    """Home page view"""
    return render(request, 'portfolio/home.html')

def about(request):
    """About page view"""
    return render(request, 'portfolio/about.html')

def contact(request):
    """Contact page with form handling"""
    context = {
        'success_message': None,
        'submitted_data': None,
        'form_data': {}
    }
    
    if request.method == 'POST':
        # Get form data
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        subject = request.POST.get('subject', '')
        message = request.POST.get('message', '').strip()
        
        # Store form data for repopulation
        context['form_data'] = {
            'name': name,
            'email': email,
            'subject': subject,
            'message': message,
        }
        
        # Validate
        errors = []
        if not name:
            errors.append("Name is required")
        if not email:
            errors.append("Email is required")
        if not '@' in email or not '.' in email:
            errors.append("Please enter a valid email address")
        if not message:
            errors.append("Message is required")
        
        if errors:
            context['success_message'] = f"❌ Please fix: {', '.join(errors)}"
        else:
            # Process the data (in real app: send email, save to database)
            print(f"New contact from {name} ({email}): {message[:50]}...")
            
            context['success_message'] = f"✅ Thank you {name}! I'll get back to you within 24 hours."
            context['submitted_data'] = {
                'name': name,
                'email': email,
                'subject': dict(SUBJECT_CHOICES).get(subject, subject),
                'message': message,
            }
            # Clear form after successful submission
            context['form_data'] = {}
    
    return render(request, 'portfolio/contact.html', context)

# Subject choices mapping
SUBJECT_CHOICES = [
    ('general', 'General Inquiry'),
    ('project', 'Project Collaboration'),
    ('job', 'Job Opportunity'),
    ('feedback', 'Feedback'),
]