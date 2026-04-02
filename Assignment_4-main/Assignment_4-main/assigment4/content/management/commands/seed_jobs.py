from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from content.models import JobPosting, UserProfile

class Command(BaseCommand):
    help = 'Seeds the database with sample job postings and test users'

    def handle(self, *args, **kwargs):
        # Create test users if they don't exist
        basic_user_data = {
            'username': 'basic_user',
            'email': 'basic@example.com',
            'password': 'testpass123'
        }
        premium_user_data = {
            'username': 'premium_user',
            'email': 'premium@example.com',
            'password': 'testpass123'
        }

        # Create basic user
        basic_user, created = User.objects.get_or_create(username='basic_user')
        if created:
            basic_user.set_password('testpass123')
            basic_user.email = 'basic@example.com'
            basic_user.save()
        
        # Create UserProfile for basic user if it doesn't exist
        basic_profile, _ = UserProfile.objects.get_or_create(user=basic_user)
        basic_profile.membership_tier = 'basic'
        basic_profile.has_active_subscription = False
        basic_profile.save()

        # Create premium user
        premium_user, created = User.objects.get_or_create(username='premium_user')
        if created:
            premium_user.set_password('testpass123')
            premium_user.email = 'premium@example.com'
            premium_user.save()
        
        # Create UserProfile for premium user if it doesn't exist
        premium_profile, _ = UserProfile.objects.get_or_create(user=premium_user)
        premium_profile.membership_tier = 'premium'
        premium_profile.has_active_subscription = True
        premium_profile.save()

        # Create sample job postings
        jobs = [
            {
                "title": "Senior Python Developer",
                "description": "We are looking for an experienced Python developer with 5+ years of experience in Django and DRF.",
                "location": "San Francisco, CA",
                "company_name": "TechCorp Inc.",
                "salary_range": "$150,000 - $200,000",
                "application_link": "https://techcorp.com/careers/python-dev"
            },
            {
                "title": "Full Stack JavaScript Engineer",
                "description": "Join our team to build scalable web applications using React and Node.js.",
                "location": "New York, NY",
                "company_name": "WebSolutions Ltd.",
                "salary_range": "$120,000 - $180,000",
                "application_link": "https://websolutions.com/apply/fullstack-js"
            },
            {
                "title": "DevOps Engineer",
                "description": "Manage AWS infrastructure, CI/CD pipelines, and containerization with Docker and Kubernetes.",
                "location": "Austin, TX",
                "company_name": "CloudTech Systems",
                "salary_range": "$140,000 - $190,000",
                "application_link": "https://cloudtech.com/jobs/devops"
            },
            {
                "title": "Machine Learning Engineer",
                "description": "Build and optimize ML models using Python, TensorFlow, and PyTorch.",
                "location": "Seattle, WA",
                "company_name": "AI Innovations Inc.",
                "salary_range": "$160,000 - $220,000",
                "application_link": "https://aiinnovations.com/careers/ml-engineer"
            },
            {
                "title": "Data Scientist",
                "description": "Analyze large datasets and create data-driven solutions using Python and SQL.",
                "location": "Boston, MA",
                "company_name": "DataCore Analytics",
                "salary_range": "$130,000 - $180,000",
                "application_link": "https://datacore.com/jobs/data-scientist"
            },
            {
                "title": "Frontend Developer (React)",
                "description": "Create beautiful and responsive user interfaces with React and modern CSS.",
                "location": "San Francisco, CA",
                "company_name": "DesignStudio Pro",
                "salary_range": "$110,000 - $160,000",
                "application_link": "https://designstudio.com/careers/react-dev"
            },
            {
                "title": "Backend Engineer (Java)",
                "description": "Build robust backend services using Spring Boot and microservices architecture.",
                "location": "Chicago, IL",
                "company_name": "EnterpriseSoft Corp",
                "salary_range": "$130,000 - $180,000",
                "application_link": "https://enterprisesoft.com/apply/backend"
            },
            {
                "title": "QA Automation Engineer",
                "description": "Develop and maintain automated test suites using Selenium and Python.",
                "location": "Denver, CO",
                "company_name": "QualityFirst Testing",
                "salary_range": "$100,000 - $140,000",
                "application_link": "https://qualityfirst.com/jobs/qa-auto"
            }
        ]

        for job_data in jobs:
            JobPosting.objects.get_or_create(**job_data)

        self.stdout.write(self.style.SUCCESS('Successfully seeded database with test users and jobs.'))
        self.stdout.write(self.style.WARNING('\nTest Users Created:'))
        self.stdout.write(f'  Basic User: username=basic_user, password=testpass123')
        self.stdout.write(f'  Premium User: username=premium_user, password=testpass123')
        self.stdout.write(self.style.WARNING('\nAPI Endpoints:'))
        self.stdout.write('  List Jobs: GET /api/jobs/')
        self.stdout.write('  Job Detail: GET /api/jobs/<id>/')
        self.stdout.write('  Get Token: POST /api/token/')
        self.stdout.write('  Refresh Token: POST /api/token/refresh/')
