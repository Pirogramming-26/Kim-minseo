from django.shortcuts import render
from .models import Director, Review


def review_list(request):
    sort = request.GET.get('sort', 'title')
    genre = request.GET.get('genre', '')
    keyword = request.GET.get('keyword', '')

    reviews = Review.objects.all()

    if genre:
        reviews = reviews.filter(genre=genre)

    if keyword:
        reviews = reviews.filter(title__contains=keyword)

    if sort == 'rating':
        reviews = reviews.order_by('-rating')
    elif sort == 'running_time':
        reviews = reviews.order_by('running_time')
    else:
        reviews = reviews.order_by('title')

    context = {
        'reviews': reviews,
        'genres': Review.GENRE_CHOICES,
        'sort': sort,
        'selected_genre': genre,
        'keyword': keyword,
    }
    return render(request, 'reviews/review_list.html', context)


def review_detail(request, review_id):
    review = Review.objects.get(id=review_id)

    context = {
        'review': review,
        'hours': review.running_time // 60,
        'minutes': review.running_time % 60,
    }
    return render(request, 'reviews/review_detail.html', context)


def director_detail(request, director_id):
    director = Director.objects.get(id=director_id)

    context = {
        'director': director,
        'reviews': director.reviews.all(),
    }
    return render(request, 'reviews/director_detail.html', context)
