# JobPulse — פרויקט תיק עבודות חדש
שירות קיצור קישורים עם אנליטיקת קליקים, שנבנה כדי לתרגל Backend + Data + DevOps מקצה לקצה.

## הרצה מקומית
```bash
pip install -r requirements-dev.txt
pytest -q
uvicorn app.main:app --reload
# או:
docker compose up --build
```

## מפת דרכים (4 שבועות)
- שבוע 1: CI עם GitHub Actions (מוכן) + פריסה לענן (AWS EC2/Lambda) + PostgreSQL אמיתי במקום dict בזיכרון
- שבוע 2: manifests של Kubernetes בתיקיית k8s/ (Deployment, Service, Ingress, probes, HPA) על minikube
- שבוע 3: pipeline בתיקיית pipeline/ — איסוף אירועי קליקים, PySpark/dbt, תזמון Airflow
- שבוע 4: README סופי עם דיאגרמת ארכיטקטורה, עדכון קו"ח, הכנה לראיונות

## מה זה מוכיח בראיון
FastAPI + PostgreSQL, טסטים, Docker, CI/CD, ענן, Kubernetes בסיסי, וצינור נתונים — בפרויקט אחד שאתה יכול להסביר כל שורה בו.
