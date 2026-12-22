from django.db import migrations

def seed(apps, e):
    S = apps.get_model("services", "Service")
    for slug, name, mins, summary, more in [
     ("general","General Health Consultation",30,"General health concerns and appropriate guidance.","Discuss your concern, daily habits and history. You will be told when to see a registered doctor."),
     ("wellness","Wellness Consultation",30,"Lifestyle and wellness guidance.","Talk about sleep, activity, food habits and stress, and set small realistic goals."),
     ("ayurvedic","Ayurvedic Consultation",45,"Ayurveda-related guidance within her qualifications and scope.","Educational discussion of daily and seasonal routines. No prescriptions. Do not stop prescribed medicines."),
     ("followup","Follow-up Consultation",20,"Follow-up appointments for existing patients.","Review progress since your last visit. Bring your notes and reports."),
     ("guidance","Health Guidance",30,"General health education and preventive care.","Learn about hygiene, screening, vaccination and healthy routines.")]:
        o, new = S.objects.get_or_create(name=name, defaults=dict(slug=slug, summary=summary, description=more, duration_minutes=mins))
        o.slug = slug; o.save()

class Migration(migrations.Migration):
    dependencies=[("services","0001_initial")]
    operations=[migrations.RunPython(seed, migrations.RunPython.noop)]
