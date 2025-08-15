from django import forms
from .models import Product, ProductAttachment
from django.forms import modelformset_factory, inlineformset_factory

input_css_class = 'form-control'
class ProductForm(forms.ModelForm):
    name = forms.CharField(widget=forms.TextInput(attrs={"class":
                                                         "form-control"}))
    class Meta:
        model = Product
        fields = ['name','image','handle', 'price']
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            self.fields[field].widget.attrs['class'] = input_css_class 


class ProductUpdateForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name','image','handle', 'price']
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            self.fields[field].widget.attrs['class'] = input_css_class 


class ProductAttachmentForm(forms.ModelForm):
    class Meta:
        model = ProductAttachment
        fields = ['file','name','is_free']
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            if field in ['is_free']:
                continue
            self.fields[field].widget.attrs['class'] = input_css_class 



ProductAttachmentFormSet = modelformset_factory(
    ProductAttachment,
    form = ProductAttachmentForm,
    fields = ['file','name','is_free'],
    extra = 0,
    can_delete=True
)

ProductAttachmentInlineFormSet = inlineformset_factory(
    Product,
    ProductAttachment,
    form = ProductAttachmentForm,
    formset= ProductAttachmentFormSet,
    fields = ['file','name','is_free'],
    extra = 0,
    can_delete=True
)


