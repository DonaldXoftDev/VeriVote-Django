from uuid import uuid4

from django.db import models


class AnonymousBallot(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid4, editable=False)
    election = models.ForeignKey(
        "verivote.Election",
        on_delete=models.PROTECT,
        related_name="anonymous_ballots",
    )
    receipt_hash = models.CharField(max_length=64, unique=True, db_index=True)

    class Meta:
        db_table = "anonymous_ballots"

    def __str__(self) -> str:
        return f"Ballot {self.receipt_hash[:8]}..."
