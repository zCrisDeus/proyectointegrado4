from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import Group, User
from .models import (
    SolicitudOIRS, EncuestaSatisfaccion, Establecimiento, Perfil,
)


class SolicitudOIRSForm(forms.ModelForm):
    class Meta:
        model = SolicitudOIRS
        fields = [
            'tipo', 'nombre_solicitante', 'rut_solicitante',
            'email_solicitante', 'telefono_solicitante',
            'establecimiento', 'asunto', 'descripcion',
        ]
        widgets = {
            'tipo': forms.Select(attrs={'class': 'form-select'}),
            'nombre_solicitante': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'Nombre completo',
                'data-i18n-placeholder': 'ph-nombre'
            }),
            'rut_solicitante': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'Ej: 12.345.678-9',
                'data-i18n-placeholder': 'ph-rut'
            }),
            'email_solicitante': forms.EmailInput(attrs={
                'class': 'form-control', 'placeholder': 'correo@ejemplo.cl',
                'data-i18n-placeholder': 'ph-email'
            }),
            'telefono_solicitante': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': '+56 9 1234 5678',
                'data-i18n-placeholder': 'ph-telefono'
            }),
            'establecimiento': forms.Select(attrs={'class': 'form-select'}),
            'asunto': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'Asunto de su solicitud',
                'data-i18n-placeholder': 'ph-asunto'
            }),
            'descripcion': forms.Textarea(attrs={
                'class': 'form-control', 'rows': 5,
                'placeholder': 'Describa su solicitud con el mayor detalle posible...',
                'data-i18n-placeholder': 'ph-descripcion'
            }),
        }
        labels = {
            'tipo': 'Tipo de solicitud',
            'nombre_solicitante': 'Nombre completo',
            'rut_solicitante': 'RUT (opcional)',
            'email_solicitante': 'Correo electrónico',
            'telefono_solicitante': 'Teléfono de contacto',
            'establecimiento': 'Establecimiento relacionado',
            'asunto': 'Asunto',
            'descripcion': 'Descripción detallada',
        }


class EncuestaSatisfaccionForm(forms.ModelForm):
    class Meta:
        model = EncuestaSatisfaccion
        fields = [
            'establecimiento', 'trato_personal', 'tiempo_espera',
            'informacion_recibida', 'infraestructura', 'satisfaccion_general',
            'rango_edad', 'genero', 'pueblo_originario', 'comentario',
        ]
        widgets = {
            'establecimiento': forms.Select(attrs={'class': 'form-select'}),
            'trato_personal': forms.RadioSelect(attrs={'class': 'star-rating'}),
            'tiempo_espera': forms.RadioSelect(attrs={'class': 'star-rating'}),
            'informacion_recibida': forms.RadioSelect(attrs={'class': 'star-rating'}),
            'infraestructura': forms.RadioSelect(attrs={'class': 'star-rating'}),
            'satisfaccion_general': forms.RadioSelect(attrs={'class': 'star-rating'}),
            'rango_edad': forms.Select(attrs={'class': 'form-select'}),
            'genero': forms.Select(attrs={'class': 'form-select'}),
            'pueblo_originario': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'comentario': forms.Textarea(attrs={
                'class': 'form-control', 'rows': 3,
                'placeholder': 'Su opinión es importante para mejorar nuestros servicios...',
                'data-i18n-placeholder': 'ph-comentario'
            }),
        }
        labels = {
            'trato_personal': 'Trato del personal',
            'tiempo_espera': 'Tiempo de espera',
            'informacion_recibida': 'Información recibida',
            'infraestructura': 'Infraestructura',
            'satisfaccion_general': 'Satisfacción general',
            'rango_edad': 'Rango de edad',
            'genero': 'Género',
            'pueblo_originario': '¿Pertenece a pueblo originario?',
            'comentario': 'Comentario adicional (opcional)',
        }


class ConsultaFolioForm(forms.Form):
    folio = forms.CharField(
        max_length=20,
        widget=forms.TextInput(attrs={
            'class': 'form-control form-control-lg',
            'placeholder': 'Ej: OIRS-202611-A1B2C3',
            'data-i18n-placeholder': 'ph-folio',
        }),
        label='Número de folio',
    )


class UsuarioCreacionForm(UserCreationForm):
    """Crea un usuario y su perfil funcional (CESFAM o DSM)."""

    first_name = forms.CharField(
        label='Nombre', max_length=150, required=True,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre'}),
    )
    last_name = forms.CharField(
        label='Apellidos', max_length=150, required=True,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Apellidos'}),
    )
    email = forms.EmailField(
        label='Correo electrónico', required=False,
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'correo@dsmplc.cl'}),
    )
    rol = forms.ChoiceField(
        label='Rol', choices=Perfil.ROLES,
        widget=forms.Select(attrs={'class': 'form-select'}),
    )
    establecimiento = forms.ModelChoiceField(
        label='Establecimiento', queryset=Establecimiento.objects.filter(activo=True),
        required=False, empty_label='— Seleccione un establecimiento —',
        widget=forms.Select(attrs={'class': 'form-select'}),
    )
    telefono = forms.CharField(
        label='Teléfono', max_length=20, required=False,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': '45 2 590 000'}),
    )

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'first_name', 'last_name', 'email')
        labels = {
            'username': 'Nombre de usuario',
            'first_name': 'Nombre',
            'last_name': 'Apellidos',
            'email': 'Correo electrónico',
        }
        widgets = {
            'username': forms.TextInput(attrs={
                'class': 'form-control', 'placeholder': 'Ej: cesfam.nuevo',
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password1'].widget.attrs.update({'class': 'form-control'})
        self.fields['password2'].widget.attrs.update({'class': 'form-control'})
        self.fields['password1'].help_text = 'Mínimo 8 caracteres. No puede ser completamente numérica.'
        self.fields['password2'].help_text = 'Repita la contraseña para confirmarla.'

    def clean(self):
        cleaned = super().clean()
        if cleaned.get('rol') == 'CESFAM' and not cleaned.get('establecimiento'):
            self.add_error(
                'establecimiento',
                'Seleccione el CESFAM al que pertenece el funcionario.',
            )
        return cleaned

    def save(self, commit=True):
        user = super().save(commit=False)
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        user.email = self.cleaned_data['email']
        # Todo funcionario creado desde el portal debe poder entrar al panel interno.
        user.is_staff = True
        if commit:
            user.save()
            self._guardar_perfil(user)
        return user

    def _guardar_perfil(self, user):
        Perfil.objects.update_or_create(
            usuario=user,
            defaults={
                'rol': self.cleaned_data['rol'],
                'establecimiento': self.cleaned_data['establecimiento'],
                'telefono': self.cleaned_data['telefono'],
            },
        )
        grupo, _ = Group.objects.get_or_create(name=self.cleaned_data['rol'])
        user.groups.set([grupo])


class UsuarioEdicionForm(forms.ModelForm):
    """Edita los datos del usuario y su perfil funcional."""

    rol = forms.ChoiceField(
        label='Rol', choices=Perfil.ROLES,
        widget=forms.Select(attrs={'class': 'form-select'}),
    )
    establecimiento = forms.ModelChoiceField(
        label='Establecimiento', queryset=Establecimiento.objects.filter(activo=True),
        required=False, empty_label='— Seleccione un establecimiento —',
        widget=forms.Select(attrs={'class': 'form-select'}),
    )
    telefono = forms.CharField(
        label='Teléfono', max_length=20, required=False,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': '45 2 590 000'}),
    )

    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'email', 'is_active')
        labels = {
            'username': 'Nombre de usuario',
            'first_name': 'Nombre',
            'last_name': 'Apellidos',
            'email': 'Correo electrónico',
            'is_active': 'Usuario activo',
        }
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        perfil = getattr(self.instance, 'perfil', None)
        if perfil:
            self.fields['rol'].initial = perfil.rol
            self.fields['establecimiento'].initial = perfil.establecimiento_id
            self.fields['telefono'].initial = perfil.telefono

    def clean(self):
        cleaned = super().clean()
        if cleaned.get('rol') == 'CESFAM' and not cleaned.get('establecimiento'):
            self.add_error(
                'establecimiento',
                'Seleccione el CESFAM al que pertenece el funcionario.',
            )
        return cleaned

    def save(self, commit=True):
        user = super().save(commit=commit)
        if commit:
            # Mantiene el acceso al panel interno para los funcionarios.
            if not user.is_staff:
                user.is_staff = True
                user.save(update_fields=['is_staff'])
            perfil, _ = Perfil.objects.get_or_create(
                usuario=user, defaults={'rol': self.cleaned_data['rol']},
            )
            perfil.rol = self.cleaned_data['rol']
            perfil.establecimiento = self.cleaned_data['establecimiento']
            perfil.telefono = self.cleaned_data['telefono']
            perfil.save()
            grupo, _ = Group.objects.get_or_create(name=self.cleaned_data['rol'])
            user.groups.set([grupo])
        return user


class RespuestaOIRSForm(forms.ModelForm):
    """Permite al funcionario actualizar el estado y responder una solicitud."""

    class Meta:
        model = SolicitudOIRS
        fields = ('estado', 'respuesta', 'respondido_por')
        widgets = {
            'estado': forms.Select(attrs={'class': 'form-select'}),
            'respuesta': forms.Textarea(attrs={
                'class': 'form-control', 'rows': 5,
                'placeholder': 'Escriba la respuesta oficial que se entregará al solicitante...',
            }),
            'respondido_por': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nombre y cargo del funcionario responsable',
            }),
        }
        labels = {
            'estado': 'Estado de la solicitud',
            'respuesta': 'Respuesta oficial',
            'respondido_por': 'Respondido por',
        }

    def clean(self):
        cleaned = super().clean()
        estado = cleaned.get('estado')
        respuesta = (cleaned.get('respuesta') or '').strip()
        if estado in ('RESUELTA', 'CERRADA') and not respuesta:
            self.add_error(
                'respuesta',
                'Para marcar la solicitud como resuelta o cerrada debe registrar una respuesta.',
            )
        return cleaned

