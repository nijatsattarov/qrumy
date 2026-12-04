from django import forms
from django.utils.translation import gettext_lazy as _

from apps.core.images import check_image

from .models import Organization
from .roles import ROLE_DESCRIPTIONS, assignable_roles


def validate_logo(file) -> None:
    """Any size is accepted; big logos are resized on save (``apps.core.images``)."""
    check_image(file)


class OrganizationCreateForm(forms.ModelForm):
    class Meta:
        model = Organization
        fields = ["name", "industry", "country", "timezone"]


class OrganizationSettingsForm(forms.ModelForm):
    website = forms.URLField(label=_("website"), required=False, assume_scheme="https")

    class Meta:
        model = Organization
        fields = ["name", "logo", "website", "industry", "country", "timezone", "language",
                  "contact_email", "contact_phone"]
        widgets = {"logo": forms.ClearableFileInput(
            attrs={"accept": "image/png,image/jpeg,image/webp"})}

    def clean_logo(self):
        logo = self.cleaned_data.get("logo")
        if logo and hasattr(logo, "content_type"):  # newly uploaded
            validate_logo(logo)
        return logo


class InviteForm(forms.Form):
    email = forms.EmailField(label=_("Email"))
    role = forms.ChoiceField(label=_("Role"))

    def __init__(self, *args, actor_role: str, **kwargs):
        super().__init__(*args, **kwargs)
        roles = assignable_roles(actor_role)
        self.fields["role"].choices = [(r.value, r.label) for r in roles]
        self.fields["role"].initial = "member"
        self.role_help = {r.value: ROLE_DESCRIPTIONS[r] for r in roles}


class RoleForm(forms.Form):
    role = forms.ChoiceField(label=_("Role"))

    def __init__(self, *args, actor_role: str, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["role"].choices = [(r.value, r.label) for r in assignable_roles(actor_role)]
