from django.shortcuts import render
from django.http import JsonResponse
from .forms import CaseSearchForm
from .scraper import scrape_court_data
from .models import CourtQueryLog, Case

def dashboard_view(request):
    data = None
    error = None

    if request.method == "POST":
        form = CaseSearchForm(request.POST)
        if form.is_valid():
            try:
                case_type = form.cleaned_data['case_type']
                case_number = form.cleaned_data['case_number']
                court_name = form.cleaned_data['court_name']
                year = form.cleaned_data['year']

                result = scrape_court_data(case_type, case_number, court_name, year)
                
                # Save to DB
                CourtQueryLog.objects.create(
                    case_type=case_type,
                    case_number=case_number,
                    court_name=court_name,
                    year=year,
                    raw_response=result["raw"]
                )

                data = result
            except Exception as e:
                error = f"Something went wrong. Please try again. Error: {str(e)}"
    else:
        form = CaseSearchForm()

    return render(request, 'dashboard.html', {'form': form, 'data': data, 'error': error})

def cases_view(request):
    """View to display all cases from the database"""
    cases = Case.objects.all().order_by('-timestamp')
    
    case_data = []
    for case in cases:
        case_data.append({
            'case_number': case.case_number,
            'case_title': case.case_type,  # Using case_type as title since case_title field doesn't exist
            'hearing_date': 'N/A',  # Placeholder since hearing_date field doesn't exist in model
            'court_name': case.court_name,
            'case_type': case.case_type,
            'year': case.year,
            'timestamp': case.timestamp
        })
    
    return render(request, "cases.html", {"cases": case_data})


def search_suggestions(request):
    """API endpoint for auto-complete suggestions"""
    query = request.GET.get('q', '')
    field = request.GET.get('field', '')
    
    suggestions = []
    
    if query and field:
        if field == 'case_number':
            cases = CourtQueryLog.objects.filter(
                case_number__icontains=query
            ).values_list('case_number', flat=True).distinct()[:5]
            suggestions = list(cases)
        
        elif field == 'court_name':
            courts = CourtQueryLog.objects.filter(
                court_name__icontains=query
            ).values_list('court_name', flat=True).distinct()[:5]
            suggestions = list(courts)
    
    return JsonResponse({'suggestions': suggestions})

def filter_cases(request):
    """API endpoint for filtering cases based on input"""
    case_number = request.GET.get('case_number', '')
    court_name = request.GET.get('court_name', '')
    year = request.GET.get('year', '')
    
    cases = CourtQueryLog.objects.all()
    
    if case_number:
        cases = cases.filter(case_number__icontains=case_number)
    
    if court_name:
        cases = cases.filter(court_name__icontains=court_name)
    
    if year:
        cases = cases.filter(year=year)
    
    # Remove duplicates by using Django ORM with distinct
    cases = CourtQueryLog.objects.all()
    
    if case_number:
        cases = cases.filter(case_number__icontains=case_number)
    
    if court_name:
        cases = cases.filter(court_name__icontains=court_name)
    
    if year:
        cases = cases.filter(year=year)
    
    # Get unique cases based on case_number, court_name, and year
    # Use subquery to get latest record for each unique case combination
    from django.db.models import Subquery, OuterRef
    
    # Create subquery to get latest id for each unique case
    unique_cases = CourtQueryLog.objects.filter(
        case_number=OuterRef('case_number'),
        court_name=OuterRef('court_name'),
        year=OuterRef('year')
    ).order_by('-timestamp').values('id')[:1]
    
    # Filter to get only latest records for each unique case
    cases = CourtQueryLog.objects.filter(
        id__in=Subquery(
            CourtQueryLog.objects.filter(
                case_number=OuterRef('case_number'),
                court_name=OuterRef('court_name'),
                year=OuterRef('year')
            ).order_by('-timestamp').values('id')[:1]
        )
    )
    
    # Apply filters to the subquery
    if case_number:
        cases = cases.filter(case_number__icontains=case_number)
    
    if court_name:
        cases = cases.filter(court_name__icontains=court_name)
    
    if year:
        cases = cases.filter(year=year)
    
    cases = cases.order_by('-timestamp')[:10]
    
    case_list = []
    for case in cases:
        case_list.append({
            'case_type': case.case_type,
            'case_number': case.case_number,
            'court_name': case.court_name,
            'year': case.year,
            'timestamp': case.timestamp.strftime('%Y-%m-%d %H:%M'),
            'raw_response': case.raw_response
        })
    
    return JsonResponse({'cases': case_list})


