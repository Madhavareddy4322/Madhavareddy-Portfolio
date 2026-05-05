import os
import sys

# Add the backend directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
import django
django.setup()

from api.models import Project, DashboardStat

# Clear existing data
Project.objects.all().delete()
DashboardStat.objects.all().delete()

# Add projects
projects_data = [
    {
        'title': 'Bone Tumor Detection',
        'category': 'Deep Learning',
        'description': 'Detect tumors from X-ray images using deep learning model trained on 2000+ images.',
        'github_url': 'https://github.com/Madhavareddy4322/Bone-Tumor-Detection-Using-Deep-Learning-and-X-ray-Images',
        'tech_stack': 'Python, TensorFlow, Keras, OpenCV',
        'icon_name': 'bone',
        'is_featured': True,
    },
    {
        'title': 'AI Resume Screening',
        'category': 'Machine Learning',
        'description': 'ML-based automation for resume filtering to speed up hiring process.',
        'github_url': 'https://github.com/Madhavareddy4322/AI-Resume-Screening-System',
        'tech_stack': 'Python, Scikit-learn, NLTK, Pandas',
        'icon_name': 'file-text',
        'is_featured': True,
    },
    {
        'title': 'Network Anomaly Detection',
        'category': 'Machine Learning',
        'description': 'ML classification model to detect unusual network activity and improve threat detection.',
        'github_url': 'https://github.com/Madhavareddy4322/Network-Anomaly-Detection-Using-Machine-Learning',
        'tech_stack': 'Python, Scikit-learn, Pandas, NumPy',
        'icon_name': 'shield',
        'is_featured': True,
    },
    {
        'title': 'Phishing Detection',
        'category': 'Machine Learning',
        'description': 'Feature-based ML model to identify fake websites and increase security accuracy.',
        'github_url': 'https://github.com/Madhavareddy4322/Phishing-Website-Detection-Using-Machine-Learning-Feature-Based-Analysis-',
        'tech_stack': 'Python, Scikit-learn, BeautifulSoup, Selenium',
        'icon_name': 'alert-triangle',
        'is_featured': True,
    },
    {
        'title': 'E-Commerce Platform',
        'category': 'Web Development',
        'description': 'Full-stack e-commerce website with payment integration for seamless online shopping.',
        'github_url': 'https://github.com/Madhavareddy4322/E-Commerce-Platform',
        'tech_stack': 'Django, React, PostgreSQL, Stripe',
        'icon_name': 'shopping-cart',
        'is_featured': True,
    },
    {
        'title': 'Academic Projects',
        'category': 'Various',
        'description': 'Collection of projects from academic coursework showcasing diverse skills.',
        'github_url': 'https://github.com/Logicwhile/Academic-Projects',
        'tech_stack': 'Python, Java, C++, Various',
        'icon_name': 'book-open',
        'is_featured': False,
    },
    {
        'title': 'Running Tracks App',
        'category': 'Mobile Development',
        'description': 'Mobile app for tracking running routes and performance analytics.',
        'github_url': 'https://github.com/Madhavareddy4322/Running-Tracks-app',
        'tech_stack': 'React Native, Node.js, MongoDB',
        'icon_name': 'activity',
        'is_featured': False,
    },
    {
        'title': 'Student Result Management',
        'category': 'Web Development',
        'description': 'System for managing student results with analytics and visualization.',
        'github_url': 'https://github.com/Madhavareddy4322/Student-Result-Management-with-Analytics',
        'tech_stack': 'Django, Chart.js, PostgreSQL',
        'icon_name': 'bar-chart',
        'is_featured': False,
    },
    {
        'title': 'Pneumonia Detection',
        'category': 'Deep Learning',
        'description': 'AI model for detecting pneumonia from medical images.',
        'github_url': 'https://github.com/Madhavareddy4322/pneumonia-detection',
        'tech_stack': 'Python, TensorFlow, Keras, OpenCV',
        'icon_name': 'stethoscope',
        'is_featured': False,
    },
    {
        'title': 'Churn Dashboard',
        'category': 'Data Science',
        'description': 'Analytics dashboard for visualizing customer churn metrics.',
        'github_url': 'https://github.com/Madhavareddy4322/churn_dashboard',
        'tech_stack': 'Python, Dash, Plotly, Pandas',
        'icon_name': 'pie-chart',
        'is_featured': False,
    },
    {
        'title': 'Role-Based User Management',
        'category': 'Web Development',
        'description': 'System for managing users with role-based access control.',
        'github_url': 'https://github.com/Madhavareddy4322/Role-Based-User-Management-System',
        'tech_stack': 'Django, PostgreSQL, JWT',
        'icon_name': 'users',
        'is_featured': False,
    },
    {
        'title': 'Medicare Fraud Detection',
        'category': 'Machine Learning',
        'description': 'ML model for detecting fraud in medicare claims.',
        'github_url': 'https://github.com/Madhavareddy4322/Medicare-Fraud-Detections',
        'tech_stack': 'Python, Scikit-learn, Pandas, XGBoost',
        'icon_name': 'dollar-sign',
        'is_featured': False,
    },
]

for proj in projects_data:
    Project.objects.create(**proj)

# Add stats
stats_data = [
    {'label': 'Projects Completed', 'value': '12+', 'icon': 'code'},
    {'label': 'Years Experience', 'value': '2+', 'icon': 'briefcase'},
    {'label': 'Technologies', 'value': '15+', 'icon': 'cpu'},
    {'label': 'GitHub Stars', 'value': '50+', 'icon': 'star'},
]

for stat in stats_data:
    DashboardStat.objects.create(**stat)

print("Data populated successfully!")