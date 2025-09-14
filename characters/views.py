from django.shortcuts import render #menampilkan template (HTML) sambil mengirim data (context)
from .models import Character, Uniform
from django.db.models import Q

def dashboard(request):
    characters = Character.objects.all().order_by('name')

    # Ambil filter dari query string
    uniform_filter = request.GET.get('uniform')

    # Filter uniform
    if uniform_filter:
        characters = characters.filter(uniforms__name=uniform_filter)

    # Ambil uniform unik (distinct by name)
    all_uniforms = Uniform.objects.values_list('name', flat=True).distinct()

    return render(request, 'characters/dashboard.html', {
        'characters': characters,
        'all_uniforms': all_uniforms,
        'selected_uniform': uniform_filter,
    })

def uniform_list(request):
    # Ambil uniform, urut abjad, tapi group by name (biar tidak duplikat)
    uniforms = Uniform.objects.all().order_by("name")

    # Buat dictionary: {uniform_name: [list uniform object]}
    uniform_groups = {}
    for uniform in uniforms:
        if uniform.name not in uniform_groups:
            uniform_groups[uniform.name] = []
        uniform_groups[uniform.name].append(uniform)

    return render(request, "characters/uniform_list.html", {"uniform_groups": uniform_groups})