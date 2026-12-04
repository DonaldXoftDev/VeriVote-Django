from uuid import uuid4

from django.db import models


class CandidateOption(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid4, editable=False)
    question = models.ForeignKey(
        "verivote.BallotQuestion",
        on_delete=models.CASCADE,
        related_name="options",
    )
    label = models.CharField(max_length=150)
    description = models.TextField(null=True, blank=True)
    display_order = models.IntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "candidate_options"
        ordering = ["display_order", "created_at"]

    def __str__(self) -> str:
        return self.label
