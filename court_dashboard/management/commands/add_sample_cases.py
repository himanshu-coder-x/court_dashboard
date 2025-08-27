from django.core.management.base import BaseCommand
from court_dashboard.models import CourtQueryLog

class Command(BaseCommand):
    help = 'Add sample court cases for demonstration purposes'

    def handle(self, *args, **options):
        sample_cases = [
            {
                'case_type': 'Civil',
                'case_number': 'CV-2024-001',
                'court_name': 'Supreme_Court',
                'year': 2024,
                'raw_response': '{"parties": "ABC Corp vs XYZ Ltd", "hearing_date": "2024-12-15", "status": "Pending"}'
            },
            {
                'case_type': 'Criminal',
                'case_number': 'CR-2024-045',
                'court_name': 'Delhi High Court',
                'year': 2024,
                'raw_response': '{"parties": "State vs John Doe", "hearing_date": "2024-11-20", "status": "Under Trial"}'
            },
            {
                'case_type': 'Family',
                'case_number': 'FAM-2024-023',
                'court_name': 'Mumbai Family Court',
                'year': 2024,
                'raw_response': '{"parties": "Smith vs Smith", "hearing_date": "2024-10-30", "status": "Mediation"}'
            },
            {
                'case_type': 'Commercial',
                'case_number': 'COM-2023-789',
                'court_name': 'Karnataka High Court',
                'year': 2023,
                'raw_response': '{"parties": "Tech Solutions vs Global Corp", "hearing_date": "2023-08-25", "status": "Judgment Reserved"}'
            },
            {
                'case_type': 'Property',
                'case_number': 'PROP-2024-156',
                'court_name': 'Bombay High Court',
                'year': 2024,
                'raw_response': '{"parties": "Real Estate Ltd vs Land Owner", "hearing_date": "2024-09-10", "status": "Arguments"}'
            }
        ]

        for case_data in sample_cases:
            CourtQueryLog.objects.create(**case_data)
            self.stdout.write(
                self.style.SUCCESS(
                    f"Added case: {case_data['case_number']} - {case_data['court_name']}"
                )
            )

        self.stdout.write(
            self.style.SUCCESS(
                f"\nSuccessfully added {len(sample_cases)} sample cases to the database!"
            )
        )
