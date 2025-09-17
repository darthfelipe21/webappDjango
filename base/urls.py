from django.urls import path
from .views import ListaPendientes, DetalleTarea, CrearTarea, EditarTarea, EliminarTarea, Logueo, PaginaRegistro
from django.contrib.auth.views import LogoutView

urlpatterns = [
    path('', ListaPendientes.as_view(), name="home"),
    path('login/', Logueo.as_view(), name="login"),
    path('register/', PaginaRegistro.as_view(), name="register"),
    path('logout/', LogoutView.as_view(next_page='login'), name="logout"),
    path('tarea/<int:pk>', DetalleTarea.as_view(), name="tarea"),
    path('createtask/', CrearTarea.as_view(), name="createtask"),
    path('editartarea/<int:pk>', EditarTarea.as_view(), name="editartarea"),
    path('eliminar/<int:pk>', EliminarTarea.as_view(), name="eliminar")]