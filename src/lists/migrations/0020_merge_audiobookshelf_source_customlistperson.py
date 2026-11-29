# Merges the fork's Audiobookshelf list source migration with upstream's
# 0019_customlistperson. Both depend on 0018 and touch different fields.

from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ("lists", "0019_customlist_source_audiobookshelf"),
        ("lists", "0019_customlistperson"),
    ]

    operations = []
