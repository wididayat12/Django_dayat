from django.db import models

# Create your models here.
from django.shortcuts import render
from django.shortcuts import redirect
from django.contrib.auth import logout
from django.http import HttpResponse


# Create your views here.
def index(request):
    return HttpResponse(
        "<h1>Selamat Datang di Aplikasi Mahasiswa</h1><p>Silakan akses <a href='/mahasiswa/input/'>halaman input mahasiswa</a></p>"
    )


def logout_view(request):
    """Log out the current user and redirect to index."""
    logout(request)
    return redirect("index")
