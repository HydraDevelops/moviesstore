from django.test import TestCase, Client
from django.contrib.auth.models import User
from .models_petition import Petition, PetitionVote
from django.urls import reverse

class PetitionTests(TestCase):
    def setUp(self):
        self.user1 = User.objects.create_user(username='user1', password='pass')
        self.user2 = User.objects.create_user(username='user2', password='pass')
        self.user3 = User.objects.create_user(username='user3', password='pass')
        self.client = Client()

    def test_petition_creation_and_voting(self):
        # User1 logs in and creates a petition
        self.client.login(username='user1', password='pass')
        response = self.client.post(reverse('petition_create'), {
            'movie_name': 'Interstellar',
            'description': 'Add Interstellar to the catalog.'
        })
        self.assertEqual(response.status_code, 302)
        petition = Petition.objects.get(movie_name='Interstellar')
        self.assertEqual(petition.creator, self.user1)
        self.client.logout()

        # User2 logs in and votes yes
        self.client.login(username='user2', password='pass')
        response = self.client.post(reverse('petition_vote', args=[petition.id]), {'vote': 'yes'})
        self.assertEqual(response.status_code, 302)
        petition.refresh_from_db()
        self.assertEqual(petition.yes_votes, 1)
        self.client.logout()

        # User3 logs in and votes yes
        self.client.login(username='user3', password='pass')
        response = self.client.post(reverse('petition_vote', args=[petition.id]), {'vote': 'yes'})
        self.assertEqual(response.status_code, 302)
        petition.refresh_from_db()
        self.assertEqual(petition.yes_votes, 2)
        self.client.logout()

        # User3 tries to vote again
        self.client.login(username='user3', password='pass')
        response = self.client.post(reverse('petition_vote', args=[petition.id]), {'vote': 'yes'})
        petition.refresh_from_db()
        self.assertEqual(petition.yes_votes, 2)  # Should not increase
        self.client.logout()
