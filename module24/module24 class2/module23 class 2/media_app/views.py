from django.shortcuts import render, HttpResponse, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import MediaFile
from .forms import MediaFileForm
from django.http import HttpResponseForbidden
import os

# Create your views here.
def index(request):
    return HttpResponse("hello i am index11111")

@login_required
def media_list(request):
    media_files = MediaFile.objects.filter(user=request.user).order_by('-created_at')
    context = {'media_files':media_files}
    return render(request, 'media/media_list.html', context)

@login_required
def media_upload(request):
    if request.method =="POST":
        form = MediaFileForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.user = request.user
            post.save()
            return redirect('media:media_list')
    else:
        form = MediaFileForm()
    context = {"form":form}
    return render(request, 'media/media_form.html', context)

@login_required
def media_edit(request, id):
    media_file = get_object_or_404(MediaFile, user=request.user, id=id)
    if request.method == "POST":
        form = MediaFileForm(request.POST, request.FILES, instance=media_file)
        if form.is_valid():
            form.save()
            return redirect('media:media_list')
    else:
        form = MediaFileForm(instance=media_file)
    return render(request, 'media/media_form.html', {"form": form })

@login_required
def media_delete(request, id):
    media_file = get_object_or_404(MediaFile, id=id, user=request.user)

    if media_file.user != request.user:
        return HttpResponseForbidden("You don't have permission to delete this file")

    if media_file.file:
        if os.path.isfile(media_file.file.path):
            os.remove(media_file.file.path)
    
    if media_file.thumbnail:
        if os.path.isfile(media_file.thumbnail.path):
            os.remove(media_file.thumbnail.path)

    media_file.delete()

    return redirect('media:media_list')

