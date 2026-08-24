import uuid
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='StudentOnboarding',
            fields=[
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('external_reference', models.CharField(max_length=36, unique=True)),
                ('first_name', models.CharField(max_length=50)),
                ('last_name', models.CharField(max_length=50)),
                ('date_of_birth', models.DateField()),
                ('parent_or_guardian_name', models.CharField(max_length=100)),
                ('parent_or_guardian_email', models.EmailField(max_length=254)),
                ('parent_or_guardian_phone', models.CharField(max_length=16)),
                ('learning_support_required', models.BooleanField()),
                ('diagnosed_learning_difficulty', models.BooleanField()),
                ('diagnosis_details', models.CharField(blank=True, max_length=500)),
                ('consent_to_data_processing', models.BooleanField()),
                ('consent_to_contact', models.BooleanField()),
                ('emergency_contact_available', models.BooleanField()),
                ('created_at', models.DateTimeField(auto_now_add=True)),
            ],
            options={
                'constraints': [models.CheckConstraint(condition=models.Q(('consent_to_data_processing', True)), name='onboarding_requires_data_consent'), models.CheckConstraint(condition=models.Q(models.Q(('diagnosed_learning_difficulty', False), ('diagnosis_details', '')), models.Q(('diagnosed_learning_difficulty', True), models.Q(('diagnosis_details', ''), _negated=True)), _connector='OR'), name='diagnosis_details_match_diagnosis_flag')],
            },
        ),
    ]
