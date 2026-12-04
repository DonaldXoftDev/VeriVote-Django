from uuid import uuid4

from django.db import models
from django.db.models import F, Q

from .enums import BallotRuleType


class BallotQuestion(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid4, editable=False)
    election = models.ForeignKey(
        "verivote.Election",
        on_delete=models.CASCADE,
        related_name="questions",
    )
    prompt = models.TextField()
    rule_type = models.CharField(max_length=20, choices=BallotRuleType)
    is_required = models.BooleanField(default=False)
    min_select = models.IntegerField(default=1)
    max_select = models.IntegerField(default=1)
    display_order = models.IntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "ballot_questions"
        ordering = ["display_order", "created_at"]
        constraints = [
            models.CheckConstraint(
                condition=Q(min_select__gte=1),
                name="ck_questions_min_select",
            ),
            models.CheckConstraint(
                condition=Q(max_select__gte=F("min_select")),
                name="ck_questions_max_select",
            ),
        ]

    def __str__(self) -> str:
        return self.prompt[:50]
