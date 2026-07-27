from django.contrib import admin

# Register your models here.


#& 25) Öncə "Blog" və "Category"lərin "admin" səhifəsinə əlavə edilməsini görək.

# from .models import Blog, Category

# admin.site.register(Blog)

# admin.site.register(Category)


#! 26) İndi isə "admin" panelində "Blog" modelinə daxil olaraq yeni bir qeyd əlavə edək. Yəni özəlləşdirilmiş bir "class" sinif əlavə edib, təməl "class"ı sinifi istifadə edib üzərinə ekstra elemetlər əlavə edək. Həmçinin "list_display" sahəsi əlavə edək ki, "admin" panelində "Blog" modelindəki qeydlərin hansı sahələrinin görsənəcəyini təyin edək. Əlavə olaraq "list_editable" sahəsi əlavə edək ki, "admin" panelində "Blog" modelindəki qeydlərin hansı sahələrinin redaktə edilə biləcəyini təyin edək. Son olaraq isə "search_fields" sahəsi əlavə edək ki, "admin" panelində "Blog" modelindəki qeydlərin hansı sahələrinə görə axtarış edilə biləcəyini təyin edək. # Bunu edəndə "#& 25) Öncə "Blog" və "Category"lərin "admin" səhifəsinə əlavə edilməsi" bu hissəni deaktiv edirik.




#& 26) İndi isə "admin" panelində "Blog" modelinə daxil olaraq yeni bir qeyd əlavə edək. Yəni özəlləşdirilmiş bir "class" sinif əlavə edib, təməl "class"ı sinifi istifadə edib üzərinə ekstra elemetlər əlavə edək. Həmçinin "list_display" sahəsi əlavə edək ki, "admin" panelində "Blog" modelindəki qeydlərin hansı sahələrinin görsənəcəyini təyin edək. Əlavə olaraq "list_editable" sahəsi əlavə edək ki, "admin" panelində "Blog" modelindəki qeydlərin hansı sahələrinin redaktə edilə biləcəyini təyin edək. Son olaraq isə "search_fields" sahəsi əlavə edək ki, "admin" panelində "Blog" modelindəki qeydlərin hansı sahələrinə görə axtarış edilə biləcəyini təyin edək.

# from .models import Blog, Category

# class BlogAdmin(admin.ModelAdmin):
#     list_display = ("title", "is_active", "is_home",)
#     list_editable = ("is_active", "is_home",) 
#     search_fields = ("title", "description",)

# admin.site.register(Blog, BlogAdmin)

# admin.site.register(Category)


#! #& 29) Yeni bir "migration" yaradaq və yeni kurslar əlavə edək. Həmçinin "NULL" dəyərlərini "yalnız oxuna bilən" (read-only) edək. # Bunu edəndə "#& 26) İndi isə "admin" panelində "Blog" modelinə daxil olaraq yeni bir qeyd əlavə edək. Yəni özəlləşdirilmiş bir "class" sinif əlavə edib, təməl "class"ı sinifi istifadə edib üzərinə ekstra elemetlər əlavə edək. Həmçinin "list_display" sahəsi əlavə edək ki, "admin" panelində "Blog" modelindəki qeydlərin hansı sahələrinin görsənəcəyini təyin edək. Əlavə olaraq "list_editable" sahəsi əlavə edək ki, "admin" panelində "Blog" modelindəki qeydlərin hansı sahələrinin redaktə edilə biləcəyini təyin edək. Son olaraq isə "search_fields" sahəsi əlavə edək ki, "admin" panelində "Blog" modelindəki qeydlərin hansı sahələrinə görə axtarış edilə biləcəyini təyin edək." bu hissəni deaktiv edirik.




#& 29) Yeni bir "migration" yaradaq və yeni kurslar əlavə edək. Həmçinin "NULL" dəyərlərini "yalnız oxuna bilən" (read-only) edək.

# from .models import Blog, Category

# class BlogAdmin(admin.ModelAdmin):
#     list_display = ("title", "is_active", "is_home", "slug")
#     list_editable = ("is_active", "is_home",) 
#     search_fields = ("title", "description",)
#     readonly_fields = ("slug",)

# admin.site.register(Blog, BlogAdmin)

# admin.site.register(Category)


#! #& 37) Kateqoriyaya Görə Blog Filtrləmə. # Bunu edəndə "#& 29) Yeni bir "migration" yaradaq və yeni kurslar əlavə edək. Həmçinin "NULL" dəyərlərini "yalnız oxuna bilən" (read-only) edək." bu hissəni deaktiv edirik.




#& 37) Kateqoriyaya Görə Blog Filtrləmə.

from .models import Blog, Category

class BlogAdmin(admin.ModelAdmin):
    list_display = ("title", "is_active", "is_home", "slug")
    list_editable = ("is_active", "is_home",) 
    search_fields = ("title", "description",)
    readonly_fields = ("slug",)
    list_filter = ("category", "is_active", "is_home",)

admin.site.register(Blog, BlogAdmin)

admin.site.register(Category)