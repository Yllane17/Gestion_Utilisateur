from django.test import TestCase
from django.urls import reverse
from .models import Utilisateur
from .forms import UtilisateurForm

class CRUDTest(TestCase):
    def setUp(self):
        self.u = Utilisateur.objects.create(
        nom="Alice", email="alice@example.com")

    def test_liste(self):
        r = self.client.get(reverse("accueil"))
        self.assertContains(r, "Alice")

    def test_detail(self):
        r = self.client.get(reverse("detail", args=[self.u.pk]))
        self.assertContains(r, "alice@example.com")

    def test_ajout(self):
        r = self.client.post(reverse("ajouter"),
        {"nom": "Bruno", "email": "bruno@example.com"})
        self.assertRedirects(r, reverse("accueil"))
        self.assertEqual(Utilisateur.objects.count(), 2)

    def test_modification(self):
        self.client.post(reverse("modifier", args=[self.u.pk]),
        {"nom": "Alice N.", "email": self.u.email})
        self.u.refresh_from_db()
        self.assertEqual(self.u.nom, "Alice N.")

    def test_suppression(self):
        url = reverse("supprimer", args=[self.u.pk])
        self.client.get(url)
        self.assertTrue(Utilisateur.objects.filter(pk=self.u.pk).exists())
        self.client.post(url)
        self.assertFalse(Utilisateur.objects.filter(pk=self.u.pk).exists())

    def test_email_unique(self):
        form = UtilisateurForm(data={"nom": "Autre",
        "email": self.u.email})
        self.assertFalse(form.is_valid())