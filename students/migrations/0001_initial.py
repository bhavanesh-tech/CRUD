from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="Student",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("register_number", models.CharField(max_length=20, unique=True)),
                ("full_name", models.CharField(max_length=100)),
                ("email", models.EmailField(max_length=254)),
                ("department", models.CharField(max_length=100)),
                ("year", models.CharField(choices=[("I Year", "I Year"), ("II Year", "II Year"), ("III Year", "III Year"), ("IV Year", "IV Year")], max_length=10)),
                ("phone", models.CharField(max_length=15)),
            ],
            options={"ordering": ["register_number"]},
        ),
    ]
