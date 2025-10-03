from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models_petition import Petition, PetitionVote
from django import forms

class PetitionForm(forms.ModelForm):
    class Meta:
        model = Petition
        fields = ['movie_name', 'description']

@login_required
def petition_list(request):
    petitions = Petition.objects.all().order_by('-created_at')
    return render(request, 'movies/petition_list.html', {'petitions': petitions})

@login_required
def petition_create(request):
    if request.method == 'POST':
        form = PetitionForm(request.POST)
        if form.is_valid():
            petition = form.save(commit=False)
            petition.creator = request.user
            petition.save()
            messages.success(request, 'Petition created!')
            return redirect('petition_list')
    else:
        form = PetitionForm()
    return render(request, 'movies/petition_create.html', {'form': form})

@login_required
def petition_vote(request, petition_id):
    petition = get_object_or_404(Petition, id=petition_id)
    if PetitionVote.objects.filter(petition=petition, user=request.user).exists():
        messages.error(request, 'You have already voted on this petition.')
        return redirect('petition_list')
    if request.method == 'POST':
        vote = request.POST.get('vote')
        if vote == 'yes':
            petition.yes_votes += 1
            PetitionVote.objects.create(petition=petition, user=request.user, vote=True)
        elif vote == 'no':
            petition.no_votes += 1
            PetitionVote.objects.create(petition=petition, user=request.user, vote=False)
        petition.save()
        messages.success(request, 'Your vote has been recorded.')
        return redirect('petition_list')
    return render(request, 'movies/petition_vote.html', {'petition': petition})
