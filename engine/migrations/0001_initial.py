import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Page",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("url", models.URLField(max_length=500, unique=True)),
                ("title", models.CharField(max_length=300)),
                ("content", models.TextField()),
                ("pagerank", models.FloatField(db_index=True, default=0.0)),
                ("crawled_at", models.DateTimeField(auto_now=True)),
            ],
            options={"ordering": ["-pagerank", "title"]},
        ),
        migrations.CreateModel(
            name="Term",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("word", models.CharField(max_length=100, unique=True)),
                ("idf_score", models.FloatField(default=0.0)),
            ],
            options={"ordering": ["word"]},
        ),
        migrations.CreateModel(
            name="Link",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("target_url", models.URLField(max_length=500)),
                ("source", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="outgoing_links", to="engine.page")),
            ],
        ),
        migrations.CreateModel(
            name="Posting",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("tf_score", models.FloatField()),
                ("page", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="postings", to="engine.page")),
                ("term", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="postings", to="engine.term")),
            ],
        ),
        migrations.AddConstraint(
            model_name="link",
            constraint=models.UniqueConstraint(fields=("source", "target_url"), name="unique_page_link"),
        ),
        migrations.AddIndex(
            model_name="link",
            index=models.Index(fields=["target_url"], name="engine_link_target__5aec78_idx"),
        ),
        migrations.AddConstraint(
            model_name="posting",
            constraint=models.UniqueConstraint(fields=("term", "page"), name="unique_term_page"),
        ),
        migrations.AddIndex(
            model_name="posting",
            index=models.Index(fields=["term", "page"], name="engine_post_term_id_6031a3_idx"),
        ),
        migrations.AddIndex(
            model_name="posting",
            index=models.Index(fields=["page", "term"], name="engine_post_page_id_8d3847_idx"),
        ),
    ]
