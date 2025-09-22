from django.shortcuts import render, redirect
from .forms import PhotoForm
from .models import Photo
from rembg import remove
from PIL import Image
import io
from django.core.files.base import ContentFile
from rest_framework.views import APIView
from .serializer import MemberSerializer
from rest_framework.response import Response
from rest_framework import status
from .models import Photo 
from rembg import remove
from PIL import Image
import io
from django.core.files.base import ContentFile
from django.core.files.uploadedfile import InMemoryUploadedFile
from django.http import HttpResponse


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




class PhotoApi(APIView):
    def post(self, request):
        # Get the uploaded file
        uploaded_file = request.FILES.get('original')
        if not uploaded_file:
            return Response({
                "message": "No image uploaded."
            }, status=status.HTTP_400_BAD_REQUEST)

        # Open uploaded image
        input_image = Image.open(uploaded_file)

        # Remove background
        output_image = remove(input_image)

        # Save the output image to in-memory buffer
        buffer = io.BytesIO()
        output_image.save(buffer, format='PNG')
        buffer.seek(0)

        # Save to model
        photo = Photo()
        photo.original = uploaded_file
        photo.output.save(f"bg_removed_{uploaded_file.name}", ContentFile(buffer.getvalue()))
        photo.save()

        # Serialize response
        serializer = MemberSerializer(photo, context={'request': request})

        response = HttpResponse(buffer, content_type='image/png')
        response['Content-Disposition'] = f'attachment; filename=bg_removed_{uploaded_file.name}'
        

        return Response({
            "message": "Background removed successfully.",
            "data": serializer.data
        }, status=status.HTTP_201_CREATED)
