from uuid import uuid4

from django.db import models


class VoterEligibility(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid4, editable=False)
    election = models.ForeignKey(
        "verivote.Election",
        on_delete=models.CASCADE,
        related_name="voters",
    )
    email = models.EmailField(max_length=255)
    voter_ref = models.CharField(max_length=100, null=True, blank=True)
    otp_hash = models.CharField(max_length=64, null=True, blank=True)
    otp_expires_at = models.DateTimeField(null=True, blank=True)
    otp_attempts = models.IntegerField(default=0)
    voted_at = models.DateTimeField(null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "voter_eligibility"
        constraints = [
            models.UniqueConstraint(
                fields=["election", "email"],
                name="uq_eligibility_election_email",
            )
        ]

    def __str__(self) -> str:
        return f"{self.email} ({self.election_id})"
