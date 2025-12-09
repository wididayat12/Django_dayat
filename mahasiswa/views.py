from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .forms import MahasiswaForm
from .models import Mahasiswa


@login_required(login_url="/admin/login/")
def input_mahasiswa(request):
    """Tampilkan form input dan daftar mahasiswa.

    Menangani POST untuk menyimpan data mahasiswa baru. Menggunakan
    PRG (redirect setelah POST) dan `messages` untuk menampilkan
    notifikasi sukses.
    """
    if request.method == "POST":
        form = MahasiswaForm(request.POST)
        if form.is_valid():
            Mahasiswa.objects.create(
                nama=form.cleaned_data["nama"],
                npm=form.cleaned_data["npm"],
                email=form.cleaned_data["email"],
                nohp=form.cleaned_data.get("nohp", ""),
                alamat=form.cleaned_data.get("alamat", ""),
                jurusan=form.cleaned_data.get("jurusan", ""),
            )
            messages.success(request, "Data berhasil tersimpan")
            return redirect("input_mahasiswa")
    else:
        form = MahasiswaForm()

    semua_mahasiswa = Mahasiswa.objects.all()
    context = {
        "form": form,
        "semua_mahasiswa": semua_mahasiswa,
    }

    return render(request, "mahasiswa/input.html", context)


@login_required(login_url="/admin/login/")
def edit_mahasiswa(request, pk):
    """Edit data mahasiswa yang ada (nama, npm, email)."""
    mhs = get_object_or_404(Mahasiswa, pk=pk)

    if request.method == "POST":
        form = MahasiswaForm(request.POST)
        if form.is_valid():
            mhs.nama = form.cleaned_data["nama"]
            mhs.npm = form.cleaned_data["npm"]
            mhs.email = form.cleaned_data["email"]
            mhs.nohp = form.cleaned_data.get("nohp", "")
            mhs.alamat = form.cleaned_data.get("alamat", "")
            mhs.jurusan = form.cleaned_data.get("jurusan", "")
            mhs.save()
            messages.success(request, "Data berhasil diperbarui")
            return redirect("input_mahasiswa")
    else:
        form = MahasiswaForm(
            initial={
                "nama": mhs.nama,
                "npm": mhs.npm,
                "email": mhs.email,
                "nohp": mhs.nohp,
                "alamat": mhs.alamat,
                "jurusan": mhs.jurusan,
            }
        )

    return render(request, "mahasiswa/edit.html", {"form": form, "mahasiswa": mhs})


@login_required(login_url="/admin/login/")
def delete_mahasiswa(request, pk):
    """Hapus mahasiswa lalu redirect ke halaman input."""
    mhs = get_object_or_404(Mahasiswa, pk=pk)
    mhs.delete()
    messages.success(request, "Data berhasil dihapus")
    return redirect("input_mahasiswa")
