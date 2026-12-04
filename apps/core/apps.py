from django.apps import AppConfig
from django.utils.translation import gettext_lazy as _


class CoreConfig(AppConfig):
    name = "apps.core"
    label = "core"
    verbose_name = _("Core")

    def ready(self):
        from django.db.models.signals import pre_save

        from . import admin_labels, images

        admin_labels.apply()
        # Big photos are resized instead of rejected, for every ImageField (admin included).
        pre_save.connect(images.shrink_uploaded_images, dispatch_uid="qrumy_shrink_images")
