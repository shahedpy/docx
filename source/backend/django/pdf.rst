PDF Generation in Django using WeasyPrint
=========================================

.. figure:: assets/pdf-generation-in-django-using-weasyprint-topic-map.svg
   :alt: An authenticated Django GET combines template and context into an HTML string. WeasyPrint
         renders it using an appropriate base URL for assets. HttpResponse returns PDF bytes with
         application/pdf and an attachment Content-Disposition header.
   :align: center
   :width: 100%
   :class: topic-infographic

   Render trusted HTML, convert it to PDF bytes, then send the attachment.

Render trusted templates and enforce access to the requested document. Install
WeasyPrint and its platform dependencies in the application environment. Use a
base URL so relative stylesheet and image URLs can resolve; verify those URLs
are accessible to the renderer. Do not render arbitrary untrusted HTML or URLs.

.. code-block:: python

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

           html_string = render_to_string(template_name, context, request=request)
           html = HTML(string=html_string, base_url=request.build_absolute_uri("/"))

           pdf = html.write_pdf()

           response = HttpResponse(pdf, content_type='application/pdf')

           # download directly without showing in browser
           response['Content-Disposition'] = 'attachment; filename="enlistment_certificate.pdf"'
           return response
