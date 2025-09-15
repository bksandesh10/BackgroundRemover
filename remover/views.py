from django.shortcuts import render, redirect
from .forms import PhotoForm
from .models import Photo
from rembg import remove
from PIL import Image
import io
from django.core.files.base import ContentFile

def home(request):
    if request.method == "POST":
        form = PhotoForm(request.POST, request.FILES)
        if form.is_valid():
            photo = form.save()

            # Open uploaded image
            input_image = Image.open(photo.original)

            # Remove background
            output_image = remove(input_image)

            # Save output to model
            buffer = io.BytesIO()
            output_image.save(buffer, format="PNG")
            photo.output.save(f"bg_removed_{photo.id}.png", ContentFile(buffer.getvalue()))
            photo.save()

            return redirect("result", photo.id)
    else:
        form = PhotoForm()
    return render(request, "remover/home.html", {"form": form})

def result(request, pk):
    photo = Photo.objects.get(pk=pk)
    return render(request, "remover/result.html", {"photo": photo})
