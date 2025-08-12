Django DRF Authentication & Permissions Example
===============================================

What you'll find:
- Django project `authproj`
- App `blog` with models: Post, Comment, Category, Profile
- DRF serializers, viewsets, and custom permissions for editor/moderator
- Token authentication setup

Quick setup (local):
1. Create virtualenv and activate it.
   python -m venv venv
   source venv/bin/activate   # linux/mac
   venv\Scripts\activate    # windows

2. Install requirements:
   pip install -r requirements.txt

3. Run migrations:
   python manage.py migrate

4. Create users (examples):
   python manage.py shell
   from django.contrib.auth.models import User
   User.objects.create_user('alice','', 'alice123')
   User.objects.create_user('editor','', 'editor123')
   User.objects.create_user('moderator','', 'moderator123')

5. Create tokens:
   from rest_framework.authtoken.models import Token
   from django.contrib.auth.models import User
   for u in User.objects.all(): Token.objects.get_or_create(user=u)

6. Run server:
   python manage.py runserver

Endpoints:
- /api/posts/
- /api/comments/
- /api/categories/
- /api/profiles/
- /api/auth-token/   (token obtain)
