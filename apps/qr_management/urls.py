from django.urls import path

from . import event_views, public
from .views import analytics, attendees, bulk, codes, folders

app_urlpatterns = [
    path("qr/", codes.qr_list, name="qr_list"),
    path("qr/new/", codes.qr_choose_type, name="qr_choose_type"),
    path("qr/new/<slug:type_key>/", codes.qr_create, name="qr_create"),
    path("qr/preview/", codes.qr_preview, name="qr_preview"),
    path("qr/bulk/", bulk.bulk_create, name="qr_bulk"),
    path("qr/bulk/template.csv", bulk.bulk_template, name="qr_bulk_template"),
    path("qr/actions/", codes.qr_bulk_action, name="qr_bulk_action"),
    path("qr/folders/new/", folders.folder_create, name="qr_folder_create"),
    path("qr/folders/<int:folder_id>/rename/", folders.folder_rename, name="qr_folder_rename"),
    path("qr/folders/<int:folder_id>/delete/", folders.folder_delete, name="qr_folder_delete"),
    path("qr/<int:pk>/", codes.qr_detail, name="qr_detail"),
    path("qr/<int:pk>/edit/", codes.qr_edit, name="qr_edit"),
    path("qr/<int:pk>/status/", codes.qr_set_status, name="qr_set_status"),
    path("qr/<int:pk>/delete/", codes.qr_delete, name="qr_delete"),
    path("qr/<int:pk>/download/<str:fmt>/", codes.qr_download, name="qr_download"),
    path("qr/<int:pk>/landing-preview/", public.preview_landing, name="qr_landing_preview"),
    path("qr/<int:pk>/rsvps.csv", attendees.export, name="qr_rsvps_export"),
    path("qr/<int:pk>/rsvps/<int:rsvp_id>/check-in/", attendees.toggle_check_in,
         name="qr_rsvp_check_in"),
    path("qr/<int:pk>/rsvps/<int:rsvp_id>/delete/", attendees.delete, name="qr_rsvp_delete"),
    path("qr/<int:pk>/analytics.csv", analytics.analytics_export, name="qr_analytics_export"),
    path("analytics/", analytics.analytics_overview, name="analytics_overview"),
    path("analytics/export.csv", analytics.analytics_export, name="analytics_export"),
]

public_urlpatterns = [
    path("<str:code>", public.scan, name="qr_scan"),
    path("<str:code>/contact.vcf", public.vcard_download, name="qr_vcard"),
    path("<str:code>/rsvp", event_views.rsvp_submit, name="qr_event_rsvp"),
    path("<str:code>/event.ics", event_views.ics_download, name="qr_event_ics"),
    path("<str:code>/t/<str:token>", event_views.ticket, name="qr_event_ticket"),
    path("<str:code>/t/<str:token>/check-in", event_views.check_in, name="qr_event_check_in"),
]
