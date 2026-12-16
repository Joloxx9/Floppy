# Merges the fork's Audiobookshelf list source with upstream's Letterboxd
# source (0020_alter_customlist_source). Both alter CustomList.source choices,
# so the merged field carries both values.

from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("lists", "0020_alter_customlist_source"),
        ("lists", "0020_merge_audiobookshelf_source_customlistperson"),
    ]

    operations = [
        migrations.AlterField(
            model_name="customlist",
            name="source",
            field=models.CharField(
                choices=[
                    ("local", "Local"),
                    ("trakt", "Trakt"),
                    ("mdblist", "MDBList"),
                    ("wetrakr", "WeTrakr"),
                    ("letterboxd", "Letterboxd"),
                    ("audiobookshelf", "Audiobookshelf"),
                ],
                default="local",
                max_length=20,
            ),
        ),
    ]
