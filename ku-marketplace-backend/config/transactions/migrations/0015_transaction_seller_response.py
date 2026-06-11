from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('transactions', '0014_transaction_scheduled_time'),
    ]

    operations = [
        migrations.AddField(
            model_name='transaction',
            name='seller_response',
            field=models.TextField(blank=True),
        ),
    ]
