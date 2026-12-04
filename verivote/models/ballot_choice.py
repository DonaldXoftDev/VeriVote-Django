from uuid import uuid4

from django.db import models
from django.db.models import Q


class BallotChoice(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid4, editable=False)
    ballot = models.ForeignKey(
        "verivote.AnonymousBallot",
        on_delete=models.CASCADE,
        related_name="choices",
    )
    question = models.ForeignKey(
        "verivote.BallotQuestion",
        on_delete=models.PROTECT,
        related_name="ballot_choices",
    )
    option = models.ForeignKey(
        "verivote.CandidateOption",
        on_delete=models.PROTECT,
        related_name="ballot_choices",
    )
    rank_position = models.IntegerField(null=True, blank=True)

    class Meta:
        db_table = "ballot_choices"
        constraints = [
            models.CheckConstraint(
                condition=Q(rank_position__isnull=True) | Q(rank_position__gte=1),
                name="ck_choices_rank",
            ),
            models.UniqueConstraint(
                fields=["ballot", "question", "option"],
                name="uq_choices_ballot_option",
            ),
            models.UniqueConstraint(
                fields=["ballot", "question", "rank_position"],
                name="uq_choices_ballot_rank",
            ),
        ]

    def __str__(self) -> str:
        return f"{self.ballot_id} -> {self.option_id}"
