
from django.conf import settings
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout,views as auth_views
from django.contrib.auth.decorators import login_required
from .forms import SignUpForm
from django.urls import reverse_lazy
from django.contrib.auth.forms import PasswordResetForm
from django.contrib.auth.models import User

def signup_view(request):
    if request.user.is_authenticated:
        return redirect('/')

    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Signup successful! You can now log in.')
            return redirect('/')  
    else:
        form = SignUpForm()

    return render(request, 'accounts/signup.html', {'form': form})
        
#--------------------------------------------------------------------
# Create your views here.
def login_view(request):
    
    if request.user.is_authenticated:
        return redirect('/')
    if request.method == 'POST':
        username_or_email = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username_or_email, password=password)
        if user is not None:
            login(request, user)
            messages.success(request, 'Login successful!')
            return redirect('/')
        else:
            messages.error(request, 'Invalid username/email or password.')
    return render(request, 'accounts/login.html')

#----------------------------------------------------------------

@login_required
def logout_view(request):
    logout(request)
    return redirect('/')
#------------------------------------------------------------

def password_reset_view(request):
    if request.method == 'POST':
        print('>>> POST to password_reset_view')
        form = PasswordResetForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email'].strip().lower()
            qs = User.objects.filter(email__iexact=email, is_active=True)
            print('>>> email:', email, 'matches:', qs.count())

            if qs.exists():
                try:
                    form.save(
                        request=request,
                        use_https=request.is_secure(),
                        email_template_name='accounts/password_reset_email.html',
                        from_email=settings.DEFAULT_FROM_EMAIL
                    )
                    messages.success(request, 'Password reset link has been sent to your email.')
                except Exception as e:
                    messages.error(request, f'Error sending email: {e}')
                return redirect('accounts:login')
            else:
                messages.error(request, 'No user with that email was found.')
        else:
            print('>>> form errors:', form.errors)
    else:
        form = PasswordResetForm()

    return render(request, 'accounts/password_reset.html', {'form': form})
#--------------------------------------------------------------------------------------------
class CustomPasswordResetConfirmView(auth_views.PasswordResetConfirmView):
    template_name = "accounts/password_reset_confirm.html"
    success_url = reverse_lazy("accounts:login")

    def form_valid(self, form):
        response = super().form_valid(form)
        messages.success(self.request, "Your password has been changed successfully. You can now log in.")
        return response

