from django.db import migrations

# The "View Details" popup of the Specialised Care Packages used to be hard-coded
# in the frontend. Copy that text into the CMS fields (detail / points) so it can be
# edited in the admin panel. Only fills packages whose popup fields are still empty.
DETAILS = {
    "Obesity Management": (
        "Receive personalised support for healthy weight management with our expert team. Our program includes dietary guidance, lifestyle coaching and ongoing monitoring to help you work towards your wellness goals.",
        ["Personalised Treatment Plan", "Dietary & Nutritional Guidance", "Lifestyle Modification Support",
         "Physical Activity Recommendations", "Regular Progress Monitoring", "Expert Wellness Support"],
    ),
    "Postnatal Care": (
        "A personalised postnatal care program designed to support mothers after childbirth through traditional therapies, relaxation and individualised wellness guidance.",
        ["Personalised Postnatal Care", "Traditional Relaxation Therapies", "Maternal Wellness Guidance",
         "Individual Care Plan", "Recovery Support", "Expert Wellness Support"],
    ),
    "Neck Pain Care": (
        "Individualised care for neck discomfort using traditional therapies selected following an initial assessment. Treatment approaches are tailored to individual needs.",
        ["Initial Health Assessment", "Personalised Therapy Plan", "Muscle Relaxation Support",
         "Neck Mobility Guidance", "Individual Care Plan", "Expert Wellness Support"],
    ),
    "Back Pain Care": (
        "A personalised care approach for back discomfort, with traditional therapies selected according to individual assessment and wellness requirements.",
        ["Personalised Assessment", "Traditional Therapies", "Back Relaxation Support",
         "Individual Care Plan", "Mobility Guidance", "Expert Wellness Support"],
    ),
}


def backfill(apps, schema_editor):
    Treatment = apps.get_model("clinic", "Treatment")
    for title, (detail, points) in DETAILS.items():
        Treatment.objects.filter(category="package", title=title, detail="", points="").update(
            detail=detail, points="\n".join(points)
        )


class Migration(migrations.Migration):
    dependencies = [("clinic", "0003_appointmentrequest")]
    operations = [migrations.RunPython(backfill, migrations.RunPython.noop)]
