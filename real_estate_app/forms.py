from django.contrib.admin.utils import help_text_for_field
from django import forms

from .models import Property, Characteristic


class PropertyForm(forms.ModelForm):
    characteristics_text = forms.CharField(required = False, help_text = "comma separated characteristics", label = "characteristics")

    class Meta:
        model = Property
        exclude = ['agents', 'characteristics']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.pk:
            self.fields['characteristics_text'].initial = ", ".join(ch.name for ch in self.instance.characteristics.all())


    def save(self, commit = True):
        instance = super().save(commit = False)
        if commit:
            instance.save()
            ch_text = self.cleaned_data['characteristics_text']
            ch_names = [name.strip() for name in ch_text.split(",")]
            characteristics = [Characteristic.objects.get_or_create(name = name)[0] for name in ch_names]
            instance.characteristics.set(characteristics)
        return instance