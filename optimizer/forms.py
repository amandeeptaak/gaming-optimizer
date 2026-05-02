from django import forms


class OptimizationForm(forms.Form):
    game_name = forms.CharField(
        label='Game Name',
        max_length=100,
        widget=forms.TextInput(attrs={'placeholder': 'Enter game name'})
    )
    gpu_model = forms.CharField(
        label='GPU Model',
        max_length=100,
        required=False,
        widget=forms.TextInput(attrs={'placeholder': 'e.g. GTX 1660, RX 6600'})
    )
    cpu_model = forms.CharField(
        label='CPU Model',
        max_length=100,
        required=False,
        widget=forms.TextInput(attrs={'placeholder': 'e.g. Intel i5-10400'})
    )
    ram_gb = forms.IntegerField(
        label='RAM (GB)',
        min_value=1,
        required=False,
        widget=forms.NumberInput(attrs={'placeholder': 'e.g. 16'})
    )
    resolution = forms.CharField(
        label='Resolution',
        max_length=50,
        required=False,
        widget=forms.TextInput(attrs={'placeholder': 'e.g. 1920x1080'})
    )
    background_apps = forms.BooleanField(
        label='Close background apps',
        required=False,
        initial=True
    )
