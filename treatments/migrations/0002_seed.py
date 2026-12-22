from django.db import migrations

def seed(apps, e):
    T = apps.get_model("treatments", "Treatment")
    for slug, title, cat, text in [
     ("sleep","Importance of sleep","Lifestyle and wellness","Most adults need at least 7 hours. Keep regular sleep and wake times and limit screens before bed."),
     ("routine","Healthy daily routines","Lifestyle and wellness","Eat regular balanced meals, drink enough water and stay active most days."),
     ("stress","Stress management","General health","Breathing exercises, walking and talking to someone can help. Seek professional help if stress persists."),
     ("prevention","Preventive healthcare","Preventive education","Regular check-ups, vaccinations and blood pressure and sugar screening help find problems early."),
     ("ayurveda","Ayurveda and daily living","Ayurveda and traditional wellness","Ayurveda emphasises daily and seasonal routines. Tell your doctor about any herbal product you use."),
     ("faq","When should I see a doctor?","Frequently asked questions","See a doctor for symptoms that are severe, new or lasting. Call 112 for chest pain or breathing difficulty.")]:
        T.objects.get_or_create(title=title, defaults=dict(slug=slug, category=cat, overview=text))

class Migration(migrations.Migration):
    dependencies=[("treatments","0001_initial")]
    operations=[migrations.RunPython(seed, migrations.RunPython.noop)]
