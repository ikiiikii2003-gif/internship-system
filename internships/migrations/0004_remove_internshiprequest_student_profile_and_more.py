import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('internships', '0003_internshiprequest_student_profile'),
    ]

    operations = [
        migrations.RemoveField(
            model_name='internshiprequest',
            name='student',
        ),
        migrations.RenameField(
            model_name='internshiprequest',
            old_name='student_profile',
            new_name='student',
        ),
        migrations.AlterField(
            model_name='internshiprequest',
            name='student',
            field=models.ForeignKey(
                to='internships.studentprofile',
                on_delete=django.db.models.deletion.CASCADE,
                related_name='internships',
            ),
        ),
    ]