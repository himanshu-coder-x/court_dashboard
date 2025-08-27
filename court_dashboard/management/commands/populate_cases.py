from django.core.management.base import BaseCommand
from court_dashboard.models import Case
from court_dashboard.scraper import fetch_sample_court_cases

class Command(BaseCommand):
    help = 'Populate Case model with sample data for testing'

    def handle(self, *args, **options):
        sample_cases = fetch_sample_court_cases()
        
        for case_data in sample_cases:
            Case.objects.create(
                case_type=case_data['case_type'],
                case_number=case_data['case_number'],
                court_name=case_data['court_name'],
                year=case_data['year'],
                raw_response=case_data['raw_response']
            )
        
        self.stdout.write(
            self.style.SUCCESS(f'Successfully populated {len(sample_cases)} sample cases')
        )
