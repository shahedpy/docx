PDF Generation in Django using WeasyPrint
=========================================

Visual Summary
--------------

.. figure:: assets/pdf-generation-in-django-using-weasyprint-topic-map.svg
   :alt: Topic map of the key areas covered by PDF Generation in Django using WeasyPrint
   :align: center
   :width: 100%

   Key concepts and workflows covered in PDF Generation in Django using WeasyPrint.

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
