PDF Generation in Django using WeasyPrint
=========================================

Visual Summary
--------------

.. figure:: assets/pdf-generation-in-django-using-weasyprint-topic-map.svg
   :alt: Generate a PDF from a Django View showing Authenticated GET, Template context, HTML string, WeasyPrint, HttpResponse
   :align: center
   :width: 100%
   :class: topic-infographic

   The Content-Disposition header controls whether the browser downloads the generated PDF.

.. code:: python

   # DJANGO IMPORTS
   from django.contrib.auth.mixins import LoginRequiredMixin
   from django.views.generic import View
   from django.http import HttpResponse
   from django.template.loader import render_to_string

   # THIRD PARTY IMPORTS
   from weasyprint import HTML


   class CertificateDownloadView(LoginRequiredMixin, View):
       def get(self, request, *args, **kwargs):
           template_name = 'enlistments/certificate/certificate_download.html'
           context = {
               'user': request.user,
           }

           html_string = render_to_string(template_name, context)
           html = HTML(string=html_string)

           pdf = html.write_pdf()

           response = HttpResponse(pdf, content_type='application/pdf')

           # download directly without showing in browser
           response['Content-Disposition'] = 'attachment; filename="enlistment_certificate.pdf"'
           return response
