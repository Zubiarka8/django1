from django.db import models

# Create your models here.

class Peliculas(models.Model):
    """
    Modelo para representar las películas del cine
    """
    titulo = models.CharField(max_length=200, verbose_name="Título")
    director = models.CharField(max_length=100, verbose_name="Director")
    duracion_minutos = models.PositiveIntegerField(verbose_name="Duración (minutos)")
    genero = models.CharField(max_length=50, verbose_name="Género")
    año_lanzamiento = models.PositiveIntegerField(verbose_name="Año de lanzamiento")
    fecha_creacion = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de creación")
    fecha_actualizacion = models.DateTimeField(auto_now=True, verbose_name="Fecha de actualización")
    
    class Meta:
        verbose_name = "Película"
        verbose_name_plural = "Películas"
        ordering = ['titulo']
    
    def __str__(self):
        return f"{self.titulo} ({self.año_lanzamiento})"

class ProgramacionSala(models.Model):
    """
    Modelo para representar la programación de películas en las salas
    """
    pelicula = models.ForeignKey(Peliculas, on_delete=models.CASCADE, verbose_name="Película")
    numero_sala = models.PositiveIntegerField(verbose_name="Número de sala")
    fecha_funcion = models.DateField(verbose_name="Fecha de función")
    hora_funcion = models.TimeField(verbose_name="Hora de función")
    precio_entrada = models.DecimalField(max_digits=8, decimal_places=2, verbose_name="Precio de entrada")
    asientos_disponibles = models.PositiveIntegerField(verbose_name="Asientos disponibles")
    fecha_creacion = models.DateTimeField(auto_now_add=True, verbose_name="Fecha de creación")
    
    class Meta:
        verbose_name = "Programación de Sala"
        verbose_name_plural = "Programaciones de Salas"
        ordering = ['fecha_funcion', 'hora_funcion']
        unique_together = ['numero_sala', 'fecha_funcion', 'hora_funcion']
    
    def __str__(self):
        return f"Sala {self.numero_sala} - {self.pelicula.titulo} - {self.fecha_funcion} {self.hora_funcion}"