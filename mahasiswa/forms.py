from django import forms


class MahasiswaForm(forms.Form):
    nama = forms.CharField(label="Nama", max_length=100)
    npm = forms.CharField(label="NPM", max_length=20)
    email = forms.EmailField(label="Email")
    nohp = forms.CharField(label="No. HP", max_length=20, required=False)
    alamat = forms.CharField(
        label="Alamat", widget=forms.Textarea(attrs={"rows": 3}), required=False
    )
    JURUSAN_CHOICES = [
        ("", "Pilih Jurusan"),
        ("Teknik Informatika", "Teknik Informatika"),
        ("Sistem Informasi", "Sistem Informasi"),
        ("Teknik Komputer", "Teknik Komputer"),
        ("Manajemen Informatika", "Manajemen Informatika"),
    ]
    jurusan = forms.ChoiceField(
        label="Jurusan", choices=JURUSAN_CHOICES, required=False
    )
