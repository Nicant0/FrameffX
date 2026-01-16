from django.urls import reverse_lazy
from django.views.generic import (
    TemplateView,
    CreateView,
    UpdateView,
    DeleteView,
    ListView
)
from .models import Usuario


class UsuariosListView(ListView):
    model = Usuario
    template_name = "users/usuarios_list.html"
    context_object_name = "usuarios"

class UsuariosCreateView(CreateView):
    model = Usuario
    fields = ["username", "email", "activo"]
    template_name = "users/usuarios_form.html"
    success_url = reverse_lazy("usuarios_list")

    def form_valid(self, form):
        usuario = form.save(commit=False)
        usuario.set_password(self.request.POST.get("password"))
        usuario.save()
        return super().form_valid(form)

class UsuariosUpdateView(UpdateView):
    model = Usuario
    fields = ["nombre", "email", "rol"]
    template_name = "users/usuarios_form.html"
    success_url = reverse_lazy("usuarios_list")


class UsuariosDeleteView(DeleteView):
    model = Usuario
    template_name = "users/usuarios_confirm_delete.html"
    success_url = reverse_lazy("usuarios_list")


class HomeView(TemplateView):
    template_name = "portfolio/home.html"

class LoginView(TemplateView):
    template_name = "portfolio/login.html"

