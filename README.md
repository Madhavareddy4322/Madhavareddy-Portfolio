# Madhavareddy Portfolio

A beautiful, fully functional portfolio website showcasing 12+ projects in Python, Django, AI/ML, and web development with a modern UI, dark/light theme toggle, and dynamic content management.

## ✨ Features

- **Dynamic Content**: Projects and stats loaded from Django REST API
- **Beautiful Modern Design**: 
  - Gradient backgrounds (Purple to Pink theme)
  - Glassmorphism effects
  - Smooth animations and transitions
  - Responsive grid layouts
- **Dark/Light Theme Toggle**: Switch between light and dark modes
- **Skills Section**: Interactive skill tags with hover effects
- **Projects Gallery**: 12+ projects with icons, categories, descriptions, and GitHub links
- **Dashboard Stats**: Dynamic statistics (Projects, Experience, Technologies, GitHub Stars)
- **Contact Form**: Interactive contact form with validation
- **Fully Responsive**: Works perfectly on all devices (mobile, tablet, desktop)
- **Admin Panel**: Django admin for managing projects and stats

## 🛠 Tech Stack

### Backend
- **Framework**: Django 5.0.4
- **API**: Django REST Framework 3.15.1
- **Server**: Gunicorn
- **Database**: SQLite (development), PostgreSQL (production)
- **Middleware**: CORS Headers, WhiteNoise
- **Python Version**: 3.13+

### Frontend
- **HTML5** with semantic markup
- **CSS3** with CSS variables and Grid/Flexbox
- **JavaScript** (Vanilla, no frameworks)
- **Icons**: Lucide Icons
- **Responsive Design**: Mobile-first approach

## 📦 Installation & Setup

### Prerequisites
- Python 3.13+
- pip (Python package manager)

### Step 1: Clone & Navigate
```bash
cd madhavareddy-portfolio
```

### Step 2: Install Backend Dependencies
```bash
cd backend
pip install -r requirements.txt
```

### Step 3: Setup Database
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 4: Populate Data (Optional)
```bash
cd ..
python populate_data.py
```

### Step 5: Create Admin User (Optional)
```bash
cd backend
python manage.py createsuperuser
# Follow the prompts to create an admin account
```

### Step 6: Run Backend Server
```bash
python manage.py runserver 8000
# Backend API runs at http://127.0.0.1:8000/
```

### Step 7: Run Frontend Server (New Terminal)
```bash
cd frontend
python -m http.server 3000
# Frontend runs at http://localhost:3000/
```

## 🌐 Access the Application

- **Frontend Website**: http://localhost:3000
- **Backend API**: http://127.0.0.1:8000/api/
  - Projects: http://127.0.0.1:8000/api/projects/
  - Statistics: http://127.0.0.1:8000/api/stats/
- **Admin Dashboard**: http://127.0.0.1:8000/admin/
  - Default credentials: (created via `createsuperuser`)

## 📋 API Endpoints

### Projects
- `GET /api/projects/` - List all projects
- `POST /api/projects/` - Create new project (admin only)
- `GET /api/projects/{id}/` - Get project details
- `PUT /api/projects/{id}/` - Update project (admin only)
- `DELETE /api/projects/{id}/` - Delete project (admin only)

### Statistics
- `GET /api/stats/` - List all statistics
- `POST /api/stats/` - Create new stat (admin only)
- `GET /api/stats/{id}/` - Get stat details
- `PUT /api/stats/{id}/` - Update stat (admin only)
- `DELETE /api/stats/{id}/` - Delete stat (admin only)

## 📂 Project Structure

```
madhavareddy-portfolio/
├── backend/
│   ├── core/                 # Django settings & config
│   │   ├── settings.py       # Django configuration
│   │   ├── urls.py          # Root URL router
│   │   ├── wsgi.py          # WSGI application
│   │   └── __init__.py
│   ├── api/                  # Main API app
│   │   ├── models.py        # Project & DashboardStat models
│   │   ├── views.py         # API ViewSets
│   │   ├── serializers.py   # DRF Serializers
│   │   ├── urls.py          # API routes
│   │   ├── admin.py         # Admin configuration
│   │   ├── apps.py          # App config
│   │   ├── migrations/      # Database migrations
│   │   └── __init__.py
│   ├── manage.py            # Django CLI
│   ├── requirements.txt     # Python dependencies
│   └── db.sqlite3          # Development database
├── frontend/
│   ├── index.html          # Main portfolio page
│   ├── css/               # Stylesheets (if separated)
│   ├── js/                # JavaScript files (if separated)
│   └── assets/            # Images, fonts, etc.
├── populate_data.py        # Script to populate sample data
├── Procfile               # Heroku deployment config
└── README.md             # This file
```

## 📊 Projects Included

1. **Bone Tumor Detection** - Deep Learning (TensorFlow, Keras)
2. **AI Resume Screening** - Machine Learning (Scikit-learn)
3. **Network Anomaly Detection** - ML Classification (ML)
4. **Phishing Detection** - Feature-based ML Model
5. **E-Commerce Platform** - Full Stack (Django, React)
6. **Academic Projects** - Various (Python, Java, C++)
7. **Running Tracks App** - Mobile App (React Native)
8. **Student Result Management** - Web Development
9. **Pneumonia Detection** - Deep Learning (AI)
10. **Churn Dashboard** - Data Science (Analytics)
11. **Role-Based User Management** - Web Development (Auth)
12. **Medicare Fraud Detection** - ML Model (XGBoost)

## 🎨 Customization

### Update Projects
1. Go to http://127.0.0.1:8000/admin/
2. Login with your admin credentials
3. Click "Projects" to add/edit/delete projects
4. Changes reflect immediately on the frontend

### Update Statistics
1. Go to http://127.0.0.1:8000/admin/
2. Click "Dashboard Stats" to manage statistics
3. Statistics update in real-time on the dashboard

### Modify Styling
1. Edit `frontend/index.html` - CSS is in the `<style>` tag
2. Change colors in the `:root` CSS variables
3. Refresh the browser to see changes

### Update Hero Section
1. Edit `frontend/index.html`
2. Find the `.hero` section
3. Update name, subtitle, and resume URL

## 🚀 Deployment

### Heroku Deployment

```bash
# Create Heroku app
heroku create your-app-name

# Set environment variables
heroku config:set SECRET_KEY="your-secret-key"
heroku config:set DEBUG=False
heroku config:set ALLOWED_HOSTS="your-app-name.herokuapp.com"

# Deploy
git push heroku main
```

### Production Settings
Update [backend/core/settings.py](backend/core/settings.py):
- Set `DEBUG = False`
- Update `SECRET_KEY` to a secure value
- Configure `ALLOWED_HOSTS`
- Use PostgreSQL database
- Setup static files with WhiteNoise

## 🔧 Troubleshooting

### Port Already in Use
```bash
# Find process using port 8000
lsof -i :8000

# Kill the process
kill -9 <PID>
```

### Database Issues
```bash
# Reset database
rm db.sqlite3
python manage.py migrate
python populate_data.py
```

### Missing Dependencies
```bash
# Reinstall requirements
pip install --upgrade -r requirements.txt
```

### CORS Issues
- CORS is enabled for all origins in development
- Update `CORS_ALLOW_ALL_ORIGINS = False` for production
- Add specific domains to `CORS_ALLOWED_ORIGINS`

## 📝 Database Models

### Project Model
```python
- title (CharField)
- category (CharField)
- description (TextField)
- github_url (URLField)
- tech_stack (CharField)
- icon_name (CharField) # Lucide icon name
- is_featured (BooleanField)
- created_at (DateTimeField)
```

### DashboardStat Model
```python
- label (CharField)
- value (CharField)
- icon (CharField) # Icon name
```

## 🔐 Security

- ✅ CSRF protection enabled
- ✅ XFrame options configured
- ✅ Session security middleware
- ✅ Admin authentication required for data modification
- ⚠️ Change `SECRET_KEY` before production
- ⚠️ Use environment variables for sensitive data

## 📄 License

MIT License - Feel free to use this project as a template for your portfolio!

## 💡 Tips

- **Hot Reload**: Django dev server auto-reloads on file changes
- **Admin Panel**: Manage all content via Django admin interface
- **Mobile Friendly**: Test on mobile using DevTools
- **Dark Mode**: Click the moon 🌙 icon to toggle themes
- **Animations**: Scroll to see fade-in animations
- **Icons**: Use any Lucide icon name in project icon_name field

## 👤 Author

**Madhavareddy Koppula**
- GitHub: https://github.com/Madhavareddy4322
- LinkedIn: https://www.linkedin.com/in/koppula-m-479639208/
- Email: madhavaysr43@gmail.com

## 🙏 Credits

- Django & Django REST Framework
- Lucide Icons
- Bootstrap concepts
- Modern CSS techniques

---

**Last Updated**: April 27, 2026
**Version**: 1.0.0
**Status**: ✅ Production Ready


✅ Added Extra Features
Dynamic Content: Projects and stats loaded from Django REST API

Skills Section: Showcases your technical expertise with interactive tags

Contact Form: Interactive form with validation 

About Section: Enhanced with more detailed description'

Contact Form: Interactive form with validation (placeholder submission)

Dashboard Stats: Dynamic stats display (Projects, Experience, Technologies, etc.)

Theme Toggle: Smooth dark/light mode switching
Improved Navigation: Added links to all sections

✅ All Projects Added
I've included all 12 projects from your list:

Bone Tumor Detection
AI Resume Screening
Network Anomaly Detection
Phishing Detection
E-Commerce Platform
Academic Projects
Running Tracks App
Student Result Management
Pneumonia Detection
Churn Dashboard
Role-Based User Management
Medicare Fraud Detection

✅ Dynamic Backend Integration
Django REST API: Projects and stats load dynamically from the database
Admin Panel: Access at /admin/ to manage content (optional login feature)
Database: Populated with all your projects and stats
CORS Enabled: Frontend can communicate with backend


🚀 How to Run

Backend: cd backend && python manage.py runserver (runs on port 8000)
Frontend: cd frontend && python -m http.server 3000 (runs on port 3000)
Access: Open http://localhost:3000 in your browser
The portfolio now looks professional and modern, with smooth animations, beautiful colors, and all your projects showcased dynamically. The design is fully responsive and includes both light and dark themes. For the optional admin panel, you can access Django's built-in admin interface to manage projects and stats.

python -m http.server 3000 --bind 127.0.0.1