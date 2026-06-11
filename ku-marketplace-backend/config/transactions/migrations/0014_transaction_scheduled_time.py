from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('transactions', '0013_remove_notification'),
    ]

    operations = [
        migrations.AddField(
            model_name='transaction',
            name='scheduled_time',
            field=models.TimeField(blank=True, null=True),
        ),
    ]