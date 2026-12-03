
files = [
    'manage.py',
    'stayfinder_project/settings.py',
    'stayfinder_project/urls.py',
    'stayfinder_project/wsgi.py',
    'stayfinder_project/asgi.py',
    'stayfinder_project/models.py'
]

for filename in files:
    try:
        with open(filename, 'r') as file:
            lines = file.readlines()
            print(f"{filename}: {len(lines)} lines")

    except FileNotFoundError:
        print(f"{filename}: MISSING")
