from django.db import models


class Editorial(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    pais = models.CharField(max_length=50, blank=True)

    class Meta:
        verbose_name = 'editorial'
        verbose_name_plural = 'editoriales'
        ordering = ['nombre']

    def __str__(self):
        return self.nombre


class Comic(models.Model):
    # Si se borra la editorial, se borran sus cómics (CASCADE)
    editorial = models.ForeignKey(Editorial, on_delete=models.CASCADE, related_name='comics')
    titulo = models.CharField(max_length=150)
    autor = models.CharField(max_length=100)
    descripcion = models.TextField()
    portada = models.ImageField(upload_to='portadas/')
    precio = models.PositiveIntegerField(help_text='Precio en pesos chilenos')
    numero_tomo = models.PositiveIntegerField(default=1)
    tapa_dura = models.BooleanField(default=False)
    stock = models.PositiveIntegerField(default=0)
    disponible = models.BooleanField(default=True)
    fecha_publicacion = models.DateField()

    class Meta:
        verbose_name = 'cómic'
        verbose_name_plural = 'cómics'
        ordering = ['titulo']

    def __str__(self):
        return f'{self.titulo} (tomo {self.numero_tomo})'
