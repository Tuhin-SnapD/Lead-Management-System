# Generated manually to add missing fields.
#
# This migration originally added leads.Category.color, but 0011_add_timestamp_fields
# already adds that exact field and this migration depends on it, so every fresh
# database failed here with: column "color" of relation "leads_category" already exists.
# The operation is kept as a no-op so migration history and names stay intact.

from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('leads', '0011_add_timestamp_fields'),
    ]

    operations = []
