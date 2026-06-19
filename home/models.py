from django.db import models


class Profile(models.Model):
    name = models.CharField(max_length=5, null=True, blank=True, unique=True)
    logo = models.ImageField(upload_to="logo/", default="logo/default.png")
    bio = models.TextField(null=True, blank=True)
    services_text = models.CharField(max_length=250, null=True, blank=True)
    portfolio = models.CharField(max_length=250, null=True, blank=True)
    location = models.TextField(null=True, blank=True)
    fullname = models.CharField(null=True, blank=True, max_length=100)
    biography = models.TextField(null=True, blank=True)
    phone_number = models.CharField(max_length=12, null=True, blank=True)
    resume_text = models.CharField(max_length=250, null=True, blank=True)
    blog_text = models.CharField(max_length=250, null=True, blank=True)
    address = models.CharField(max_length=250, null=True, blank=True)


    complete_projects = models.IntegerField(null=True, blank=True)
    s_customers = models.IntegerField(null=True, blank=True)
    work_experience = models.IntegerField(null=True, blank=True)

    email = models.EmailField(null=True, blank=True)
    insta_id = models.CharField(max_length=50, null=True, blank=True)
    tel_id = models.CharField(max_length=50, null=True, blank=True)
    github = models.CharField(max_length=50, null=True, blank=True)
    youtube_id = models.CharField(max_length=50, null=True, blank=True)

    image = models.ImageField(upload_to="profile/", default="profile/default.png")
    video_file = models.FileField(upload_to='music/', blank=True, null=True)

    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)


class Services(models.Model):
    title = models.CharField(max_length=25, null=True, blank=True)
    brief_descriptions = models.CharField(max_length=100, null=True, blank=True)
    descriptions = models.TextField(null=True, blank=True)
    image = models.ImageField(upload_to="services/", default="services/default.png")

    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)


class Portfolio(models.Model):
    title = models.CharField(max_length=25, null=True, blank=True)
    brief_descriptions = models.CharField(max_length=100, null=True, blank=True)
    descriptions = models.TextField(null=True, blank=True)
    fee = models.CharField(max_length=50, null=True, blank=True)
    tag = models.ManyToManyField('TagFieldModel', related_name='portfolio')
    image = models.ImageField(upload_to="services/", default="services/default.png")

    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

class TagFieldModel(models.Model):
    title = models.CharField(max_length=25, null=True, blank=True, unique=True)

    def __str__(self):
        return self.title

class JobModel(models.Model):
    name = models.CharField(max_length=5, null=True, blank=True, unique=True)
    title = models.CharField(max_length=25, null=True, blank=True)
    brief_descriptions = models.CharField(max_length=100, null=True, blank=True)
    descriptions = models.CharField(max_length=50, null=True, blank=True)

    az_key = models.IntegerField(null=True, blank=True)
    ta_key = models.IntegerField(null=True, blank=True)

    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)

    def disagreement(self):
        return self.ta_key - self.az_key


class CommentsType(models.IntegerChoices):
    type_a = 1, "a_type"
    type_b = 2, "b_type"


class Comments(models.Model):
    full_name = models.CharField(max_length=25, null=True, blank=True)
    comment = models.TextField(null=True, blank=True)
    job = models.CharField(max_length=25, null=True, blank=True)
    type = models.IntegerField(choices=CommentsType.choices, default=CommentsType.type_b.value)

    profile = models.ImageField(upload_to="userprofile/", default="profile/default.png", null=True, blank=True)

    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)


class BlogModel(models.Model):
    tag = models.ManyToManyField('TagFieldModel', related_name='blogstag')
    time = models.CharField(max_length=5, null=True, blank=True)
    title = models.CharField(max_length=50, null=True, blank=True)
    brief_descriptions = models.CharField(max_length=250, null=True, blank=True)
    descriptions = models.TextField(null=True, blank=True)
    image = models.ImageField(upload_to="blog-image/", default="blog/default.png", null=True, blank=True)

    author = models.CharField(max_length=25, null=True, blank=True)
    profile = models.ImageField(upload_to="author_profile/", default="profile/default.png", null=True, blank=True)

    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)


class ContactModel(models.Model):
    name = models.CharField(max_length=50, null=True, blank=True)
    phone = models.CharField(max_length=50, null=True, blank=True)
    email = models.EmailField(max_length=250, null=True, blank=True)
    subject = models.CharField(max_length=100, null=True, blank=True)
    message = models.TextField(null=True, blank=True)

    created_date = models.DateTimeField(auto_now_add=True)
    updated_date = models.DateTimeField(auto_now=True)