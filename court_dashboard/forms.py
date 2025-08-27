from django import forms

class CaseSearchForm(forms.Form):
    case_type = forms.CharField(label='Case Type', max_length=100)
    case_number = forms.CharField(label='Case Number', max_length=100)
    court_name = forms.CharField(label='Court Name', max_length=200)
    year = forms.IntegerField(label='Year', min_value=1900, max_value=2030)
