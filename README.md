# Smart Fruit and Vegetable Nutrition Guide

This project is a responsive web app built with Python, Flask, HTML, and CSS.
It presents fruits and vegetables in separate sections and shows:
- important nutrients and minerals
- health benefits of eating them
- possible effects of not eating them enough
- the best seasons to eat them

## Run locally

1. Create a virtual environment
   - python3 -m venv .venv
   - source .venv/bin/activate
2. Install dependencies
   - pip install -r requirements.txt
3. Start the app
   - python app.py
4. Open http://127.0.0.1:8000

## Azure deployment

- Use the included Azure Pipelines configuration in azure-pipelines.yml
- Set these pipeline variables in Azure DevOps:
  - azureServiceConnection
  - azureWebAppName

## Notes

The app is designed to be mobile friendly and laptop friendly, and it is suitable for future publication as a mobile app through a PWA or app wrapper.
