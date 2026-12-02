from django.forms import (
    Form, EmailField, CharField, Textarea, TextInput, ModelForm, EmailInput,
)
from .models import Comment


class PostEmailForm(Form):
    name = CharField(
        label='',
        max_length=50,
        widget=TextInput(
            attrs={'class': 'form-control', 'placeholder': 'Имя'},
        ),
    )
    email = EmailField(
        label='',
        widget=TextInput(
            attrs={'class': 'form-control', 'placeholder': 'Мыло кто отправляет'},
        ),
    )
    email_to = EmailField(
        label='',
        widget=TextInput(
            attrs={'class': 'form-control', 'placeholder': 'Мыло кто получает'},
        ),
    )
    text = CharField(
        widget=Textarea(
            attrs={'class': 'form-control', 'rows': 5, 'cols': 50, 'placeholder': 'Сообщение'}),
        required=False,
        label='',
    )


class CommentForm(ModelForm):
    name = CharField(required=True,
                           widget=TextInput(attrs={"class": "form-control", 'placeholder': 'Name'}))
    email = EmailField(required=True,
                             widget=EmailInput(attrs={"class": "form-control", 'placeholder': 'Email'}))
    body = CharField(required=True, widget=Textarea(attrs={"class": "form-control", 'placeholder': 'Text'}))

    class Meta:
        model = Comment
        fields = ['name', 'email', 'body']

class SearchForm(Form):
    query = CharField(
        widget=TextInput(attrs={"class": "form-control mb-1", 'placeholder': 'Enter search term...'}))
