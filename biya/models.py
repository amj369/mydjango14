from django.db import models
class Art(models.Model):
    title = models.CharField(max_length=40)
    slug = models.SlugField()
    body = models.TextField()
    date = models.DateTimeField(auto_now_add= True)
    def __str__(self):
        return self.title
    def Sniped(self):
        return self.body[0:30] + '....'