from django.contrib.auth import views as a
from django.urls import path, reverse_lazy
from . import views
def p(view, title, button, **kw):
    return view.as_view(template_name='form.html', extra_context={'title': title, 'button': button}, **kw)
urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('profile/', views.profile, name='profile'),
    path('cancel-appointment/<int:appointment_id>/', views.cancel_appointment, name='cancel_appointment'),
    path('forgot/', p(a.PasswordResetView, 'Forgot password', 'Send reset link'), name='password_reset'),
    path('forgot/sent/', p(a.PasswordResetDoneView, 'Check your email for the reset link', ''), name='password_reset_done'),
    path('reset/<uidb64>/<token>/', p(a.PasswordResetConfirmView, 'Set a new password', 'Save password', success_url=reverse_lazy('login')), name='password_reset_confirm'),
]
