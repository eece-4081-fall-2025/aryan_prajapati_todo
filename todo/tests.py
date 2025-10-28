from django.test import TestCase
from django.contrib.auth.models import User

class AccountTests(TestCase):

    # Test Cycle 1: User registration
    def test_user_registration(self):
        user = User.objects.create_user(username='aryan', password='test123')
        self.assertEqual(User.objects.count(), 1)
        self.assertEqual(user.username, 'aryan')

    # Test Cycle 1: Login
    def test_login_user(self):
        user = User.objects.create_user(username='testuser', password='pass123')
        login = self.client.login(username='testuser', password='pass123')
        self.assertTrue(login)

    # Test Cycle 2: Profile update
    def test_profile_update(self):
        user = User.objects.create_user(username='oldname', password='pass123')
        self.client.login(username='oldname', password='pass123')
        user.username = 'newname'
        user.save()
        self.assertEqual(User.objects.get(id=user.id).username, 'newname')
