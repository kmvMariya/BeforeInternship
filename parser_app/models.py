"""
Django models for Agent and AgentProfile.
Agent stores general agent information.
AgentProfile contains additional details and statistics.
"""

from django.db import models
from django.contrib.postgres.fields import ArrayField


class Agent(models.Model):
    STATUS_CHOICES = [
        ("New", "New"),
        ("Done", "Done"),
    ]

    unique_id = models.CharField(max_length=200, unique=True)
    agent_id = models.CharField(max_length=25, null=True, blank=True)

    name = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    country = models.CharField(max_length=50)
    city = models.CharField(max_length=50)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="New")
    agent_is_active = models.BooleanField(default=False)

    agent_specialties = ArrayField(
        models.CharField(max_length=100), null=True, blank=True
    )
    agent_languages = ArrayField(
        models.CharField(max_length=100), null=True, blank=True
    )

    def __str__(self):
        return f"{self.name} ({self.email})"

    class Meta:
        verbose_name = "Agent"
        verbose_name_plural = "Agents"
        db_table = "agent"


class AgentProfile(models.Model):
    agent = models.ForeignKey(Agent, on_delete=models.CASCADE, related_name="profile")

    sale_count_all_time = models.IntegerField(null=True, blank=True)
    sale_count_last_year = models.IntegerField(null=True, blank=True)
    sale_price_range_three_year_min = models.IntegerField(null=True, blank=True)
    sale_price_range_three_year_max = models.IntegerField(null=True, blank=True)
    json_full = models.JSONField(null=True, blank=True)

    def __str__(self):
        return f"Profile of {self.agent.name}"

    class Meta:
        verbose_name = "Agent Profile"
        verbose_name_plural = "Agent Profiles"
        db_table = "agent_profile"
