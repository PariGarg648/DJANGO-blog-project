#migrations helps us to make changes to our databaseseven after it is created 
from django.db import models
from django.utils import timezone    #takes timezone settings into consideration
from django.contrib.auth.models import User
from django.urls import reverse

# Create your models here.
class Post(models.Model):
    title = models.CharField(max_length=100)
    content = models.TextField()
    date_posted = models.DateTimeField(default=timezone.now)
    # auto_now_add :the date posted to the current date time only when the object is created... Sets value only once (when created) Does NOT change when you update the object later whereas default changes 
    author = models.ForeignKey(User, on_delete=models.CASCADE)  
    #one user can have multiple posts and one post can have one user therefore foreign key is used 
    #when a user is deleted thr=en we want to delete their posts as well then cascade is used
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse('post_detail', kwargs={'pk':self.pk})
   