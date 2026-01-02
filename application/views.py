from django.shortcuts import render, redirect
from .models import Note

def note_list(request):
    notes = Note.objects.all()
    return render(request, 'application/notes.html', {'notes': notes})


def add_note(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')

        if title and content:
            Note.objects.create(title=title, content=content)

        return redirect('notes:note_list')

    return render(request, 'application/add_note.html')


def edit_note(request, note_id):
    note = Note.objects.get(id=note_id)

    if request.method == 'POST':
        note.title = request.POST.get('title')
        note.content = request.POST.get('content')
        note.save()

        return redirect('notes:note_list')

    return render(request, 'application/edit_note.html', {'note': note})


def delete_note(request, note_id):
    note = Note.objects.get(id=note_id)
    note.delete()
    return redirect('notes:note_list')
