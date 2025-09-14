from django.db import models

class Character(models.Model):
    name = models.CharField(max_length=100)  # Nama karakter
    bio = models.TextField(blank=True, null=True)  # Biografi
    faction = models.CharField(max_length=50, choices=[
        ('hero', 'Hero'),
        ('villain', 'Villain'),
        ('neutral', 'Neutral'),
    ])
    spesies = models.CharField(max_length=50, choices=[
        ('human', 'Human'),
        ('alien', 'Alien'),
        ('creature', 'Creature'),
        ('mutant', 'Mutant'),
        ('inhuman', 'Inhuman'),
        ('lainnya', 'Lainnya'),
    ])
    instinct = models.CharField(max_length=50, choices=[
        ('justice', 'Justice'),
        ('cruelty', 'Cruelty'),
        ('order', 'Order'),
        ('destruction', 'Destruction'),
    ])

    def __str__(self):
        return self.name


class Uniform(models.Model):
    character = models.ForeignKey(Character, on_delete=models.CASCADE, related_name="uniforms")
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to="uniforms/")  # file akan disimpan di /media/uniforms/

    def __str__(self):
        return f"{self.character.name} - {self.name}"
