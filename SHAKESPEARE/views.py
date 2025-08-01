from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.forms import AuthenticationForm


def login_view(request):
    # The login_view will be called when the user navigates to the login page.
    # This part of the code handles the user submitting the login form.
    if request.method == 'POST':
        # Create a form instance from the submitted data
        form = AuthenticationForm(request, data=request.POST)

        # Check if the form is valid
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')

            # Authenticate the user against the database
            user = authenticate(username=username, password=password)

            if user is not None:
                # Log the user in
                login(request, user)
                # Redirect to a success page after login (e.g., the home page)
                return redirect('home')  # You need to define a URL pattern named 'home'
            else:
                # If authentication failed, add a message to the form
                form.add_error(None, "Invalid username or password.")
    else:
        # This part of the code handles displaying the empty login form
        form = AuthenticationForm()

    # Render the login template with the form
    return render(request, 'login.html', {'form': form})

def home_view(request):
    # A simple placeholder view that renders a template
    return render(request, 'home.html')