from django.shortcuts import render,redirect
from templates import *
from django.http import HttpResponse
from django.contrib import messages
from .models import Note

def LPU(req):
    return render(req,'index.html')

def aboutLPU(req):
    return render(req,'about.html')

def saveDetail(req):
    print(req.POST)
    title = req.POST.get("title", "")
    description = req.POST.get("description", "")

    if not title or not description:
            messages.error(req, "Fill all details")
            return redirect("/")
    note = Note(title=title, description=description)
    note.save()
    messages.success(req,"Details Saved")
    return redirect("/")

def indexView(req):
    notes = Note.objects.all()
    return render(req, "index.html", context={'notes':notes})

def deleteView(req,id):
    note=Note.objects.get(id=id)
    note.delete()
    messages.success(req,"Note Deleted")
    return redirect("/")

def editView(req,id):
    note=Note.objects.get(id=id)
    if req.method=="POST":
        title = req.POST.get("title", "")
        description = req.POST.get("description", "")
        note.title=title
        note.description=description
        note.save()
        messages.success(req,"Note Updated")
        return redirect("/")
    return render(req,"edit.html",context={"note":note})


