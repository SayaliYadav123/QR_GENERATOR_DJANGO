from django.shortcuts import render
from django.conf import settings
from .forms import QRCodeForm
import qrcode
import os

def generate_qr_code(request):
    if request.method == 'POST':
        form = QRCodeForm(request.POST)
        if form.is_valid():
            res_name = form.cleaned_data['restaurant_name']
            url = form.cleaned_data['url']

            # 1) create qr image
            qr = qrcode.make(url)

            # 2) filename
            file_name = res_name.replace(" ", "_").lower() + '_menu.png'

            # 3) full path: media/filename.png
            file_path = os.path.join(settings.MEDIA_ROOT, file_name)

            # 4) make sure media folder exists
            os.makedirs(settings.MEDIA_ROOT, exist_ok=True)

            # 5) save to media folder
            qr.save(file_path)

            # 6) URL to show in template
            qr_url = settings.MEDIA_URL + file_name   # don't use os.path.join for URLs

            context = {
                'res_name': res_name,
                'qr_url': qr_url,
                'file_name': file_name,
            }
            return render(request, 'qr_result.html', context)
    else:
        form = QRCodeForm()

    return render(request, 'generate_qr_code.html', {'form': form})
