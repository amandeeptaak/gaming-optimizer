from django.db import models


class OptimizationRequest(models.Model):
    game_name = models.CharField(max_length=100)
    gpu_model = models.CharField(max_length=100, blank=True)
    cpu_model = models.CharField(max_length=100, blank=True)
    ram_gb = models.PositiveIntegerField(null=True, blank=True)
    resolution = models.CharField(max_length=50, blank=True)
    background_apps = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.game_name} optimization request"
