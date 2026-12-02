# ICT 362 Lesson 13 — Learning Log

The assignment's detailed instructions use `ll_project` for the settings package,
`learning_logs` for the application, and `BenettaAwolope_ll_project` for the
outer folder and public repository. If you already created a package named
`learning_log`, keep that earlier folder as a backup and extract this project
to a separate location.

## Local setup and screenshots

Use Windows Command Prompt in the extracted folder containing `manage.py`.
This project uses Django 5.2 and requires Python 3.10 or newer.

```bat
py -m venv ll_env
ll_env\Scripts\activate.bat
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py check
dir
```

1. Capture Snip #1 now. Keep the `(ll_env)` prompt and the directory listing visible.
2. Open this folder in VS Code. Expand `ll_project` and capture Snip #2 with
   `manage.py`, `asgi.py`, `settings.py`, `urls.py`, and `wsgi.py` visible.
3. Run `python manage.py createsuperuser`, then `python manage.py runserver`.
   Open http://127.0.0.1:8000/ and capture Snip #3 with your full name and the
   address bar visible.
4. Open http://127.0.0.1:8000/admin/ and sign in. Create two topics first,
   then create your third topic and add two entries linked to it. On a fresh
   database the third topic has ID 3. Open http://127.0.0.1:8000/topics/3/
   and capture Snip #4 with the topic title and both entries visible.

Example topics are Chess, Rock Climbing, and Oracle Data Guard. Two sample
entries for Oracle Data Guard are "Redo transport sends redo from the primary
database to the standby" and "Redo Apply uses the received redo to keep the
physical standby synchronized."

## PythonAnywhere and the remote repository

In PythonAnywhere, use **Web → Add a new web app → Django** and name the
new project `ll_project` as the handout directs. In the **Code** section,
click the source directory link. Open a Bash console in that directory,
run `tree -L 2`, and capture Snip #5 with the console over the Files page.
If the console opens in your home directory, change to the source directory
shown on the Web tab before running `tree`.

The rubric also asks for a public repository. On GitHub, create an empty
public repository named `BenettaAwolope_ll_project`. From the local folder,
run these commands, replacing USERNAME with your GitHub username. Include
the repository link and a separate repository screenshot under Snip #5.

```bat
git init
git add .
git commit -m "Initialize ICT 362 Learning Log"
git branch -M main
git remote add origin https://github.com/USERNAME/BenettaAwolope_ll_project.git
git push -u origin main
```

The handout calls for a separate starter app on PythonAnywhere. If your
instructor also expects the finished Learning Log to run there, follow
PythonAnywhere's "Deploying an existing Django project" guide. That setup
points the hosted WSGI file at `ll_project.settings`, installs
`requirements.txt`, runs migrations, and sets `DJANGO_DEBUG=0`,
`DJANGO_SECRET_KEY`, and `DJANGO_ALLOWED_HOSTS` in the hosted environment.
Map `/static/` to the `staticfiles` directory after `collectstatic` if
you need the Django admin styles.

## Submit

Add the screenshots to the Word worksheet. Verify your answer to question 4
against the files shown in your PythonAnywhere console. Update the code
appendix if you edit any listed files, then export one PDF from Word.
The course handout lists `modules.py`. The Django model definitions are
in `learning_logs/models.py`, which is included in the appendix.
