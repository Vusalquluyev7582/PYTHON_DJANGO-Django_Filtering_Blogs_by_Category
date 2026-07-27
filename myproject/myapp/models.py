from django.db import models # Bu zatən var idi. Biz yazmadıq bunu

# Create your models here.


#& 20) Blog Detalının Göstərilməsi.

# class Blog(models.Model):
#     title = models.CharField(max_length=200)
#     image = models.ImageField(max_length=50)
#     description = models.TextField()
#     is_active = models.BooleanField(default=False)
#     is_home = models.BooleanField(default=False)

# class Category(models.Model):
#     name = models.CharField(max_length=150)
    
    
#! 27) Blog SlugField. # Bunu edəndə "#& 20) Blog Detalının Göstərilməsi." bu hissəni deaktiv edirik.
    
    
    
    
#& 27) Blog SlugField.

# class Blog(models.Model):
#     title = models.CharField(max_length=200)
#     image = models.ImageField(max_length=50)
#     description = models.TextField()
#     is_active = models.BooleanField(default=False)
#     is_home = models.BooleanField(default=False)
#     slug = models.SlugField(null=True, unique=True, db_index=True)

# class Category(models.Model):
#     name = models.CharField(max_length=150)    


#! 28) "NULL" dəyərlərini doldurmaq.  # Bunu edəndə "#& 27) Blog SlugField" bu hissəni deaktiv edirik.




#& 28) "NULL" dəyərlərini doldurmaq.

# from django.utils.text import slugify

# class Blog(models.Model):
#     title = models.CharField(max_length=200)
#     image = models.ImageField(max_length=50)
#     description = models.TextField()
#     is_active = models.BooleanField(default=False)
#     is_home = models.BooleanField(default=False)
#     slug = models.SlugField(null=True, blank=True, unique=True, db_index=True)
    
#     def __str__(self):
#         return f"{self.title}"
    
#     def save(self, *args, **kwargs):
#         self.slug = slugify(self.title)
#         super().save(*args, **kwargs)
        
    
# class Category(models.Model):
#     name = models.CharField(max_length=150)
    
#     def __str__(self):
#         return self.name


#! 29) Yeni bir "migration" yaradaq və yeni kurslar əlavə edək. Həmçinin "NULL" dəyərlərini "yalnız oxuna bilən" (read-only) edək.  # Bunu edəndə "#& 28) "NULL" dəyərlərini doldurmaq." bu hissəni deaktiv edirik.




#& 29) Yeni bir "migration" yaradaq və yeni kurslar əlavə edək. Həmçinin "NULL" dəyərlərini "yalnız oxuna bilən" (read-only) edək.

# from django.utils.text import slugify

# class Blog(models.Model):
#     title = models.CharField(max_length=200)
#     image = models.ImageField(max_length=50)
#     description = models.TextField()
#     is_active = models.BooleanField(default=False)
#     is_home = models.BooleanField(default=False)
#     slug = models.SlugField(null=False, blank=True, unique=True, db_index=True, editable=False) # "null=True"dan "False" çevirdik və "editable=False" əlavə etdik.
    
#     def __str__(self):
#         return f"{self.title}"
    
#     def save(self, *args, **kwargs):
#         self.slug = slugify(self.title)
#         super().save(*args, **kwargs)

   
#! 33) İmage Uploads.  # Bunu edəndə "#& 29) Yeni bir "migration" yaradaq və yeni kurslar əlavə edək. Həmçinin "NULL" dəyərlərini "yalnız oxuna bilən" (read-only) edək." bu hissəni deaktiv edirik.
        
    
    
    
# class Category(models.Model):
#     name = models.CharField(max_length=150)
    
#     def __str__(self):
#         return self.name
    

#! 30) Category SlugField.  # Bunu edəndə "#& 29) "Yeni bir "migration" yaradaq və yeni kurslar əlavə edək. Həmçinin "NULL" dəyərlərini "yalnız oxuna bilən" (read-only) edək." bu hissə də "class Category" hissəsinə aid olan hissəni deaktiv edirik.
   
    
    
    
#& 30) Category SlugField.

# class Category(models.Model):
#     name = models.CharField(max_length=150)
    
#     slug = models.SlugField(null=True, blank=True, unique=True, db_index=True, editable=False)
    
#     def save(self, *args, **kwargs):
#         self.slug = slugify(self.name)
#         super().save(*args, **kwargs)
        
    
#     def __str__(self):
#      return self.name    


#! 31) Yeni bir "migration" yaradaq və yeni kurslar əlavə edək.  # Bunu edəndə "#& 30) Category SlugField." bu hissəni deaktiv edirik.




#& 31) Yeni bir "migration" yaradaq və yeni kurslar əlavə edək.

# class Category(models.Model):
#     name = models.CharField(max_length=150)
    
#     slug = models.SlugField(null=False, blank=True, unique=True, db_index=True, editable=False)  # "null=True"dan "False" çevirdik.
    
#     def save(self, *args, **kwargs):
#         self.slug = slugify(self.name)
#         super().save(*args, **kwargs)
        
    
#     def __str__(self):
#      return self.name    
 

#! 36) Many To One Münasibət Tipi.  # Bunu edəndə "#& 31) Yeni bir "migration" yaradaq və yeni kurslar əlavə edək." bu hissəni deaktiv edirik. 

  

 
#& 33) İmage Uploads.
 
# from django.utils.text import slugify

# class Blog(models.Model):
#     title = models.CharField(max_length=200)
#     image = models.ImageField(upload_to="blogs") # "upload_to" arqumenti əlavə etdik. Bu, yüklənmiş şəkillərin "media" qovluğunda "blogs" adlı bir alt qovluğa saxlanmasını təmin edəcəkdir.
#     description = models.TextField()
#     is_active = models.BooleanField(default=False)
#     is_home = models.BooleanField(default=False)
#     slug = models.SlugField(null=False, blank=True, unique=True, db_index=True, editable=False) # "null=True"dan "False" çevirdik və "editable=False" əlavə etdik.
    
#     def __str__(self):
#         return f"{self.title}"
    
#     def save(self, *args, **kwargs):
#         self.slug = slugify(self.title)
#         super().save(*args, **kwargs)
        
        
#! 34) Html Editor.  # Bunu edəndə "#& 33) İmage Uploads." bu hissəni deaktiv edirik.
        
        
      
      
#& 34) Html Editor.      
        
# from django.utils.text import slugify

# from ckeditor.fields import RichTextField 

# class Blog(models.Model):
#     title = models.CharField(max_length=200)
#     image = models.ImageField(upload_to="blogs")
#     description = RichTextField ()
#     is_active = models.BooleanField(default=False)
#     is_home = models.BooleanField(default=False)
#     slug = models.SlugField(null=False, blank=True, unique=True, db_index=True, editable=False) 
    
#     def __str__(self):
#         return f"{self.title}"
    
#     def save(self, *args, **kwargs):
#         self.slug = slugify(self.title)
#         super().save(*args, **kwargs)        
        
        
#! 36) Many To One Münasibət Tipi.  # Bunu edəndə "#& 34) Html Editor." bu hissəni deaktiv edirik.     
        
        
        
        
#& 36) Many To One Münasibət Tipi.   

from django.utils.text import slugify

from ckeditor.fields import RichTextField     

class Category(models.Model):
    name = models.CharField(max_length=150)
    
    slug = models.SlugField(null=False, blank=True, unique=True, db_index=True, editable=False)
    
    def save(self, *args, **kwargs):
        self.slug = slugify(self.name)
        super().save(*args, **kwargs)
        
    
    def __str__(self):
     return self.name   
 
class Blog(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to="blogs")
    description = RichTextField ()
    is_active = models.BooleanField(default=False)
    is_home = models.BooleanField(default=False)
    slug = models.SlugField(null=False, blank=True, unique=True, db_index=True, editable=False) 
    category = models.ForeignKey(Category, default=1, on_delete=models.CASCADE) # "ForeignKey" sahəsi əlavə etdik. 
    
    def __str__(self):
        return f"{self.title}"
    
    def save(self, *args, **kwargs):
        self.slug = slugify(self.title)
        super().save(*args, **kwargs)   