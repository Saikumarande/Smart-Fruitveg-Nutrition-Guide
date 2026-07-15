# 🥗 Smart Fruit & Vegetable Nutrition Guide

A responsive, intelligent web application designed to educate users about the nutritional benefits, health advantages, and seasonal availability of fruits and vegetables. Built with Python, Flask, HTML5, and CSS3, this application provides comprehensive nutritional data and wellness insights in an intuitive, user-friendly interface.

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Technology Stack](#technology-stack)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Running the Application](#running-the-application)
- [Project Structure](#project-structure)
- [Usage Guide](#usage-guide)
- [Testing](#testing)
- [Deployment](#deployment)
- [Contributing](#contributing)
- [License](#license)
- [Support](#support)

---

## 🎯 Overview

The **Smart Fruit & Vegetable Nutrition Guide** is a web-based educational platform that promotes healthy eating habits by providing detailed nutritional information about various fruits and vegetables. The application serves as a comprehensive reference guide for individuals seeking to make informed dietary decisions.

### Key Objectives

- Educate users about nutritional content in common fruits and vegetables
- Highlight health benefits associated with regular consumption
- Explain potential health risks from insufficient intake
- Provide seasonal availability information for optimal purchasing
- Deliver an accessible, mobile-friendly learning experience

---

## ✨ Features

### Core Functionality

- **Comprehensive Nutritional Database**
  - Detailed nutrient information (fiber, vitamins, minerals)
  - Daily value percentages based on USDA guidelines
  - Specific health-related details for each nutrient

- **Health Benefits & Risk Information**
  - Curated list of health benefits for each fruit/vegetable
  - Information about potential deficiencies from insufficient intake
  - Evidence-based recommendations aligned with WHO and NIH guidance

- **Seasonal Guidance**
  - Optimal seasons for consumption
  - Best use cases and dietary applications
  - Accessibility throughout the year

- **Responsive Design**
  - Fully optimized for mobile devices (smartphones, tablets)
  - Desktop and laptop compatibility
  - Touch-friendly interface
  - Progressive Web App (PWA) ready for future deployment

- **Visual Enhancement**
  - Emoji icons for quick visual identification
  - SVG graphics for better performance
  - Clean, intuitive layout

### Categories

- **Fruits**: Apple, Banana, Mango, and more
- **Vegetables**: Complete nutritional profiles for common vegetables

---

## 🛠️ Technology Stack

| Layer | Technology | Purpose |
|-------|-----------|---------|
| **Backend** | Python 3.x | Server-side logic |
| **Framework** | Flask 3.0+ | Web application framework |
| **Server** | Gunicorn 22.0+ | Production WSGI server |
| **Frontend** | HTML5 | Markup structure |
| **Styling** | CSS3 | Visual presentation |
| **Client-Side** | JavaScript (Vanilla) | Interactive features |
| **Testing** | Pytest 8.0+ | Unit and integration tests |
| **Deployment** | Azure App Service | Cloud hosting |
| **CI/CD** | Azure Pipelines | Automated deployment |

---

## 📋 Prerequisites

Before you begin, ensure you have the following installed:

- **Python 3.8** or higher
  - Verify: `python3 --version`
- **pip** (Python package manager)
  - Verify: `pip --version`
- **Git** (for version control)
  - Verify: `git --version`
- **Virtual Environment Support**
  - Built-in with Python 3.3+

### Optional

- **Docker** (for containerized deployment)
- **Azure CLI** (for Azure deployment)
- **Visual Studio Code** (recommended IDE)

---

## 📦 Installation

Follow these steps to set up the project on your local machine.

### Step 1: Clone the Repository

```bash
git clone https://github.com/Saikumarande/Smart-Fruitveg-Nutrition-Guide.git
cd Smart-Fruitveg-Nutrition-Guide
```

### Step 2: Create a Virtual Environment

```bash
# Create virtual environment
python3 -m venv .venv

# Activate virtual environment
# On Linux/macOS:
source .venv/bin/activate

# On Windows:
.venv\Scripts\activate
```

### Step 3: Install Dependencies

```bash
# Upgrade pip to latest version
pip install --upgrade pip

# Install required packages
pip install -r requirements.txt
```

### Step 4: Verify Installation

```bash
# Check Flask installation
python3 -c "import flask; print(f'Flask {flask.__version__} installed successfully')"
```

---

## 🚀 Running the Application

### Local Development

```bash
# Ensure virtual environment is activated
source .venv/bin/activate  # Linux/macOS or .venv\Scripts\activate on Windows

# Start the Flask development server
python app.py
```

### Access the Application

- **URL**: [http://127.0.0.1:8000](http://127.0.0.1:8000)
- **Alternative**: [http://localhost:8000](http://localhost:8000)

### Expected Output

```
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:8000
```

### Production Server (Gunicorn)

```bash
# Run with Gunicorn (4 worker processes)
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

---

## 📁 Project Structure

```
Smart-Fruitveg-Nutrition-Guide/
│
├── app.py                      # Main Flask application entry point
├── test_app.py                 # Unit and integration tests
├── requirements.txt            # Python dependencies
├── Procfile                    # Heroku deployment configuration
├── azure-pipelines.yml         # Azure DevOps CI/CD pipeline
├── README.md                   # Project documentation (this file)
│
├── static/                     # Static files (client-side resources)
│   ├── app.js                  # Client-side JavaScript logic
│   ├── styles.css              # Application styling
│   ├── images/                 # Product icons and illustrations
│   │   ├── apple.svg
│   │   ├── banana.svg
│   │   ├── mango.svg
│   │   └── ...
│   └── pdf-images/             # PDF and image assets
│
└── templates/                  # HTML templates
    └── index.html              # Main application page

```

### File Descriptions

| File/Folder | Description |
|-------------|-------------|
| `app.py` | Flask application with routes and data definitions |
| `test_app.py` | Pytest test suite for application validation |
| `requirements.txt` | Python package dependencies and versions |
| `static/app.js` | Frontend interactivity and DOM manipulation |
| `static/styles.css` | CSS styling for responsive UI |
| `templates/index.html` | Main HTML template rendering fruit/vegetable data |

---

## 💡 Usage Guide

### Viewing Nutritional Information

1. **Navigate to Home Page**
   - Open [http://127.0.0.1:8000](http://127.0.0.1:8000) in your browser

2. **Browse Fruits & Vegetables**
   - Scroll through available categories
   - Click on any fruit/vegetable card

3. **View Detailed Information**
   - Nutrients: Quantity, daily value percentage, and specific benefits
   - Health Benefits: Reasons to include in your diet
   - Health Risks: Potential consequences of insufficient intake
   - Seasonality: Best times to purchase and consume

### Data Format

Each fruit/vegetable entry contains:

```python
{
    "name": "Apple",                    # Display name
    "emoji": "🍎",                      # Visual identifier
    "category": "Fruit",                # Classification
    "icon": "/static/images/apple.svg", # Icon path
    "description": "...",               # Detailed description
    "serving": "Per 100 g edible portion",
    "reference": "USDA FoodData Central...",
    "nutrients": [                      # Array of nutrient objects
        {
            "name": "Fiber",
            "amount": "2.4 g",
            "daily_value": "10%",
            "detail": "Supports digestive regularity."
        },
        ...
    ],
    "benefits": ["Benefit 1", "Benefit 2", ...],
    "risks": ["Risk 1", "Risk 2", ...],
    "season": "Year-round",
    "best_for": "Daily wellness and snacking"
}
```

---

## ✅ Testing

### Run Test Suite

```bash
# Activate virtual environment
source .venv/bin/activate  # Linux/macOS

# Run all tests
pytest test_app.py -v

# Run specific test
pytest test_app.py::test_home_page -v

# Generate coverage report
pytest test_app.py --cov=. --cov-report=html
```

### Testing Best Practices

- Tests are located in `test_app.py`
- Use descriptive test names
- Mock external dependencies
- Maintain >80% code coverage for critical paths

---

## 🌐 Deployment

### Local Testing

```bash
# Create production-like environment
python -m gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

### Azure App Service Deployment

#### Prerequisites

- Azure subscription
- Azure CLI installed and configured
- Azure DevOps project created

#### Configuration Steps

1. **Set Pipeline Variables in Azure DevOps**

   Navigate to **Pipelines** → **Library** → **Pipeline Variables**

   ```
   azureServiceConnection = <Your Azure Service Connection Name>
   azureWebAppName = <Your Azure Web App Name>
   ```

2. **Deployment Configuration**

   The pipeline uses `azure-pipelines.yml`:

   ```yaml
   # Automated build and deployment
   # Runs on commits to main branch
   ```

3. **Deploy**

   ```bash
   # Push to main branch to trigger pipeline
   git push origin main
   ```

4. **Access Deployed Application**

   ```
   https://<azureWebAppName>.azurewebsites.net/
   ```

### Environment Variables

Create a `.env` file for local development (not for production):

```env
FLASK_ENV=development
FLASK_DEBUG=True
```

### Procfile Configuration

The included `Procfile` specifies the command for web dyno startup:

```
web: gunicorn app:app
```

---

## 🔐 Best Practices & Security

- **Never commit `.env` files** with sensitive data
- **Use environment variables** for configuration
- **Validate all user inputs** (implemented in app.py)
- **Keep dependencies updated**: `pip install --upgrade -r requirements.txt`
- **Use HTTPS** in production
- **Set secure headers** in production environment
- **Regular security audits** of dependencies

---

## 📝 Adding New Fruits/Vegetables

To add new items to the database:

1. **Edit `app.py`**
2. **Add new dictionary to `FRUITS` or create `VEGETABLES` list**
3. **Follow the existing data structure**
4. **Include high-quality SVG icons** in `static/images/`
5. **Test thoroughly** with `pytest`
6. **Commit and push** changes

### Example Addition

```python
{
    "name": "Orange",
    "emoji": "🍊",
    "category": "Fruit",
    "icon": "/static/images/orange.svg",
    "description": "A citrus fruit rich in vitamin C...",
    # ... complete with nutrients, benefits, risks, season
}
```

---

## 🤝 Contributing

Contributions are welcome! Follow these guidelines:

1. **Fork the repository**
2. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. **Make changes and test thoroughly**
   ```bash
   pytest test_app.py -v
   ```
4. **Commit with clear messages**
   ```bash
   git commit -m "Add: New feature description"
   ```
5. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```
6. **Create a Pull Request** with detailed description

### Code Style Guidelines

- Follow PEP 8 for Python code
- Use meaningful variable names
- Add comments for complex logic
- Maintain consistent indentation (4 spaces)
- Keep functions focused and modular

---

## 📄 License

This project is licensed under the **MIT License**. See LICENSE file for details.

---

## 💬 Support & Contact

### Getting Help

- **Documentation**: See this README and inline code comments
- **Issue Tracking**: GitHub Issues for bugs and feature requests
- **Email**: Contact repository owner for inquiries

### Reporting Issues

When reporting issues, include:
- Detailed description of the problem
- Steps to reproduce
- Expected vs. actual behavior
- Environment details (OS, Python version, browser)
- Screenshots or error messages

### Feedback

Suggestions for improvements are always appreciated! Please open an issue with the label "enhancement".

---

## 🚀 Future Enhancements

- [ ] Mobile app wrapper (PWA/React Native)
- [ ] User accounts and personalized nutrition plans
- [ ] Nutrition calculator based on dietary goals
- [ ] Seasonal produce recommendations
- [ ] Integration with meal planning services
- [ ] Multi-language support
- [ ] Advanced search and filtering
- [ ] Nutritional comparison tools

---

## 📊 Version History

| Version | Date | Changes |
|---------|------|---------|
| 1.0.0 | 2024 | Initial release with core fruits database |

---

## ✅ Checklist for Deployment

- [ ] All tests pass: `pytest test_app.py`
- [ ] Code follows style guidelines
- [ ] Dependencies updated
- [ ] Environment variables configured
- [ ] Azure resources created and configured
- [ ] Pipeline variables set in Azure DevOps
- [ ] SSL certificate configured for HTTPS
- [ ] Database backups in place (if applicable)
- [ ] Monitoring and logging configured

---

## 📚 Additional Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [Pytest Documentation](https://docs.pytest.org/)
- [USDA FoodData Central](https://fdc.nal.usda.gov/)
- [WHO Nutrition Guidelines](https://www.who.int/nutrition)
- [Azure App Service Docs](https://docs.microsoft.com/azure/app-service/)

---

**Last Updated**: July 2024  
**Repository**: [https://github.com/Saikumarande/Smart-Fruitveg-Nutrition-Guide](https://github.com/Saikumarande/Smart-Fruitveg-Nutrition-Guide)  
**Status**: Active Development ✅
