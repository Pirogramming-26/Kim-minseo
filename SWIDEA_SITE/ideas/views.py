from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.http import JsonResponse
from django.shortcuts import render, get_object_or_404, redirect
from .forms import IdeaForm
from .models import Idea, IdeaStar


def idea_list(request):
    ideas = Idea.objects.annotate(star_count=Count('ideastar'))

    sort = request.GET.get('sort', 'latest')
    if sort == 'star':
        ideas = ideas.order_by('-star_count', '-created_at')
    elif sort == 'name':
        ideas = ideas.order_by('title')
    elif sort == 'oldest':
        ideas = ideas.order_by('created_at')
    elif sort == 'interest':
        ideas = ideas.order_by('-interest', '-created_at')
    else:
        sort = 'latest'
        ideas = ideas.order_by('-created_at')

    starred_ids = []
    if request.user.is_authenticated:
        for star in IdeaStar.objects.filter(user=request.user):
            starred_ids.append(star.idea_id)

    context = {'ideas': ideas, 'sort': sort, 'starred_ids': starred_ids}
    return render(request, 'ideas/idea_list.html', context)


def idea_detail(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    is_starred = False
    if request.user.is_authenticated:
        is_starred = IdeaStar.objects.filter(user=request.user, idea=idea).exists()
    star_count = IdeaStar.objects.filter(idea=idea).count()

    context = {'idea': idea, 'is_starred': is_starred, 'star_count': star_count}
    return render(request, 'ideas/idea_detail.html', context)


@login_required
def idea_create(request):
    if request.method == 'POST':
        form = IdeaForm(request.POST, request.FILES)
        if form.is_valid():
            idea = form.save()
            return redirect('idea-detail', pk=idea.pk)
    else:
        form = IdeaForm()
    return render(request, 'ideas/idea_form.html', {'form': form})


@login_required
def idea_update(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    if request.method == 'POST':
        form = IdeaForm(request.POST, request.FILES, instance=idea)
        if form.is_valid():
            form.save()
            return redirect('idea-detail', pk=pk)
    else:
        form = IdeaForm(instance=idea)
    return render(request, 'ideas/idea_form.html', {'form': form, 'idea': idea})


@login_required
def idea_delete(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    if request.method == 'POST':
        idea.delete()
        return redirect('idea-list')
    return redirect('idea-detail', pk=pk)


@login_required
def idea_star(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    if request.method == 'POST':
        star = IdeaStar.objects.filter(user=request.user, idea=idea)
        if star.exists():
            star.delete()
            is_starred = False
        else:
            IdeaStar.objects.create(user=request.user, idea=idea)
            is_starred = True
        star_count = IdeaStar.objects.filter(idea=idea).count()
        return JsonResponse({'is_starred': is_starred, 'star_count': star_count})
    return redirect('idea-detail', pk=pk)


@login_required
def idea_interest(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'plus':
            idea.interest += 1
        elif action == 'minus' and idea.interest > 0:
            idea.interest -= 1
        idea.save()
        return JsonResponse({'interest': idea.interest})
    return redirect('idea-detail', pk=pk)
