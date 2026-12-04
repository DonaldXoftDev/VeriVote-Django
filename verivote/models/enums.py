from django.db import models


class UserRole(models.TextChoices):
    SUPER_ADMIN = "SUPER_ADMIN", "Super Admin"
    ORGANIZER = "ORGANIZER", "Organizer"


class ElectionState(models.TextChoices):
    DRAFT = "DRAFT", "Draft"
    UPCOMING = "UPCOMING", "Upcoming"
    ACTIVE = "ACTIVE", "Active"
    CLOSED = "CLOSED", "Closed"
    CANCELLED = "CANCELLED", "Cancelled"


class BallotRuleType(models.TextChoices):
    SINGLE = "SINGLE", "Single Choice"
    MULTI = "MULTI", "Multiple Choice"
    RANKED = "RANKED", "Ranked Choice"
