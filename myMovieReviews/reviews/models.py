from django.db import models


class Director(models.Model):
    name = models.CharField('이름', max_length=50)

    class Meta:
        verbose_name = '감독'
        verbose_name_plural = '감독'

    def __str__(self):
        return self.name


class Review(models.Model):
    GENRE_CHOICES = [
        ('Action', 'Action'),
        ('Comedy', 'Comedy'),
        ('Drama', 'Drama'),
        ('Romance', 'Romance'),
        ('SF', 'SF'),
        ('Thriller', 'Thriller'),
        ('Animation', 'Animation'),
    ]

    title = models.CharField('제목', max_length=100)
    release_year = models.PositiveIntegerField('개봉년도')
    director = models.ForeignKey(
        Director,
        on_delete=models.CASCADE,
        related_name='reviews',
        verbose_name='감독',
    )
    actors = models.CharField('주연', max_length=200)
    genre = models.CharField('장르', max_length=20, choices=GENRE_CHOICES)
    rating = models.DecimalField('별점', max_digits=2, decimal_places=1, help_text='0.0 ~ 5.0')
    running_time = models.PositiveIntegerField('러닝타임(분)')
    content = models.TextField('리뷰')

    class Meta:
        verbose_name = '리뷰'
        verbose_name_plural = '리뷰'

    def __str__(self):
        return self.title
