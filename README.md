# django-tutorial

# add migrations
python manage.py makemigrations
# run migrations in db
python manage.py migrate 
# create superuser for admin
python manage.py createsuperuser

# Open shell
python manage.py shell
# import models
from students.models import Student
# create object
s = Student()
# add data
s = Student(name="",email = "" , DOB = "YYYY-MM-DD")
# save to db
s.save()
# read all
Student.objects.all()
# exit
exit()

