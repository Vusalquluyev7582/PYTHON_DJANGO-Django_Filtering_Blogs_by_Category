"""
URL configuration for myproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
# from django.urls import path

# urlpatterns = [
#     path('admin/', admin.site.urls),
# ]


#& 5) Bunları yazdıqdan sonra xəta verməsin düzgün işləsin deyə "myproject" adlı əsas qovluğun içərisində "myproject" qovluğunda yerləşən "urls.py" adlı fayla yəni bu fayla daxil olub aşağıdakı kodu yazırıq:

# from django.urls import include

# urlpatterns = [
#     path('admin/', admin.site.urls),
    
#     path('', include('myapp.urls')),
# ]

#? 1) " from django.urls import include " - Burda neylədik? "include" adlı bir funksiyanı "django.urls" modulundan idxal etdik. Bu funksiya, URL konfiqurasiyalarını daxil etmək üçün istifadə olunur. Yəni, proyektinizin əsas URL konfiqurasiyasına başqa bir tətbiqin URL konfiqurasiyasını daxil etmək üçün "include" funksiyasından istifadə edirik. Bu, proyektinizin URL strukturunu daha modular və təşkilatlanmış hala gətirməyə kömək edir. Məsələn, əgər "blog" adlı bir tətbiqiniz varsa və onun öz URL konfiqurasiyası varsa, onu əsas URL konfiqurasiyasına daxil etmək üçün "include('blog.urls')" yazırıq. Bu, "blog" tətbiqinin URL-lərini əsas proyektin URL-lərinə əlavə edəcəkdir.

#? 2) " urlpatterns = [path('', include('myapp.urls')), " - Burda neylədik? "urlpatterns" adlı bir siyahı yaratdıq və bu siyahıya "path('', include('myapp.urls'))" adlı bir element əlavə etdik. Bu, proyektin əsas URL konfiqurasiyasına "myapp" adlı tətbiqin URL konfiqurasiyasını daxil etmək üçün istifadə olunur. "path('', include('myapp.urls'))" yazısı, proyektin kök URL-ə (yəni '/') daxil olan istəkləri "myapp" tətbiqinin URL konfiqurasiyasına yönləndirir. Bu o deməkdir ki, əgər istifadəçi proyektin kök URL-ə daxil olarsa, Django "myapp" tətbiqinin URL-lərini yoxlayacaq və uyğun bir görünüşü (view) çağıracaqdır. Bu, proyektinizin URL strukturunu daha modular və təşkilatlanmış hala gətirməyə kömək edir, çünki hər bir tətbiqin öz URL konfiqurasiyası ola bilər və bu konfiqurasiyalar əsas proyektin URL konfiqurasiyasına daxil edilə bilər.




#& 6) Əlavə olaraq bunların hamısının qabağına "user" sözünü əlavə edə bilərik. Yəni "http://127.0.0.1:8000/user/" ünvanına daxil olduqda "home page" adlı bir səhifə göstəriləcəkdir. "http://127.0.0.1:8000/user/index" ünvanına daxil olduqda "home page" adlı bir səhifə göstəriləcəkdir. "http://127.0.0.1:8000/user/blogs" ünvanına daxil olduqda "blogs" adlı bir səhifə göstəriləcəkdir. "http://127.0.0.1:8000/user/blog/1" və "http://127.0.0.1:8000/user/blog/5" və s. ünvanlarına daxil olduqda isə "blog details 1" və "blog details 5" və s. adlı səhifələr göstəriləcəkdir. Yəni "user/blogs/1", "user/blogs/5" və s. kimi URL-lərə daxil olduqda eyni görünüşün göstəriləcəyini təmin etmiş oluruq. Bunun üçün "myapp" adlı qovluğun içərisində "urls.py" adlı faylın içərisində aşağıdakı kodu yazırıq:

# from django.urls import path, include

# urlpatterns = [
#     path('admin/', admin.site.urls),
    
#     path('user/', include('myapp.urls')),
# ]

#? 1) " from django.urls import path, include " - Burda neylədik? "path" və "include" adlı iki funksiyanı "django.urls" modulundan idxal etdik. "path" funksiyası, URL-ləri görünüşlərə (views) yönləndirmək üçün istifadə olunur. "include" funksiyası isə, URL konfiqurasiyalarını daxil etmək üçün istifadə olunur. Yəni, proyektinizin əsas URL konfiqurasiyasına başqa bir tətbiqin URL konfiqurasiyasını daxil etmək üçün "include" funksiyasından istifadə edirik. Bu, proyektinizin URL strukturunu daha modular və təşkilatlanmış hala gətirməyə kömək edir. Məsələn, əgər "blog" adlı bir tətbiqiniz varsa və onun öz URL konfiqurasiyası varsa, onu əsas URL konfiqurasiyasına daxil etmək üçün "include('blog.urls')" yazırıq. Bu, "blog" tətbiqinin URL-lərini əsas proyektin URL-lərinə əlavə edəcəkdir.

#? 2) " urlpatterns = [path('user/', include('myapp.urls')), " - Burda neylədik? "urlpatterns" adlı bir siyahı yaratdıq və bu siyahıya "path('user/', include('myapp.urls'))" adlı bir element əlavə etdik. Bu, proyektin əsas URL konfiqurasiyasına "myapp" adlı tətbiqin URL konfiqurasiyasını daxil etmək üçün istifadə olunur. "path('user/', include('myapp.urls'))" yazısı, proyektin "user/" URL-ə daxil olan istəkləri "myapp" tətbiqinin URL konfiqurasiyasına yönləndirir. Bu o deməkdir ki, əgər istifadəçi proyektin "user/" URL-ə daxil olarsa, Django "myapp" tətbiqinin URL-lərini yoxlayacaq və uyğun bir görünüşü (view) çağıracaqdır. Bu, proyektinizin URL strukturunu daha modular və təşkilatlanmış hala gətirməyə kömək edir, çünki hər bir tətbiqin öz URL konfiqurasiyası ola bilər və bu konfiqurasiyalar əsas proyektin URL konfiqurasiyasına daxil edilə bilər.


# *******************************


#& 7) Öncə yaratdığımız ana qovluq olan "myproject" adlı qovluğun içərisində "myapp" adlı qovluğun içərisində "templates" adlı bir qovluq yaratmalıyıq.

# from django.urls import path, include

# urlpatterns = [
#     path('admin/', admin.site.urls),
    
#     path('user/', include('myapp.urls')),
# ]


#! 33) İmage Uploads.  # Bunu edəndə "#& 7) Öncə yaratdığımız ana qovluq olan "myproject" adlı qovluğun içərisində "myapp" adlı qovluğun içərisində "templates" adlı bir qovluq yaratmalıyıq." bu hissəni deaktiv edirik.


#? 1) " from django.urls import path, include " - Burda neylədik? "path" və "include" adlı iki funksiyanı "django.urls" modulundan idxal etdik. "path" funksiyası, URL-ləri görünüşlərə (views) yönləndirmək üçün istifadə olunur. "include" funksiyası isə, URL konfiqurasiyalarını daxil etmək üçün istifadə olunur. Yəni, proyektinizin əsas URL konfiqurasiyasına başqa bir tətbiqin URL konfiqurasiyasını daxil etmək üçün "include" funksiyasından istifadə edirik. Bu, proyektinizin URL strukturunu daha modular və təşkilatlanmış hala gətirməyə kömək edir. Məsələn, əgər "blog" adlı bir tətbiqiniz varsa və onun öz URL konfiqurasiyası varsa, onu əsas URL konfiqurasiyasına daxil etmək üçün "include('blog.urls')" yazırıq. Bu, "blog" tətbiqinin URL-lərini əsas proyektin URL-lərinə əlavə edəcəkdir.

#? 2) " urlpatterns = [path('user/', include('myapp.urls')), " - Burda neylədik? "urlpatterns" adlı bir siyahı yaratdıq və bu siyahıya "path('user/', include('myapp.urls'))" adlı bir element əlavə etdik. Bu, proyektin əsas URL konfiqurasiyasına "myapp" adlı tətbiqin URL konfiqurasiyasını daxil etmək üçün istifadə olunur. "path('user/', include('myapp.urls'))" yazısı, proyektin "user/" URL-ə daxil olan istəkləri "myapp" tətbiqinin URL konfiqurasiyasına yönləndirir. Bu o deməkdir ki, əgər istifadəçi proyektin "user/" URL-ə daxil olarsa, Django "myapp" tətbiqinin URL-lərini yoxlayacaq və uyğun bir görünüşü (view) çağıracaqdır. Bu, proyektinizin URL strukturunu daha modular və təşkilatlanmış hala gətirməyə kömək edir, çünki hər bir tətbiqin öz URL konfiqurasiyası ola bilər və bu konfiqurasiyalar əsas proyektin URL konfiqurasiyasına daxil edilə bilər.


# *******************************


#& 8) Ancaq burada önəmli olan odur ki, "index.html" fərqli bir tətbiqin (app) daxilində də ola bilər və "settings.py"dakı "'APP_DIRS': True," ayarına görə, biz sistemə bütün tətbiqlərin daxilindəki templates qovluqlarını axtarmağı əmr etmiş oluruq. Buna görə də, məsələn, "B" tətbiqinin daxilində də "index.html" səhifəsi olmuş olsaydı, bu halda bizim əsas tətbiqimizdən önə daxil olub həmin tətbiqin "index.html" səhifəsini qarşımıza çıxara bilərdi. Bunun fərqini qoymaq (və qarışıqlığın qarşısını almaq) üçün isə "templates" qovluğunun daxilinə keçib, aidiyyatı tətbiqin adını da qovluq olaraq əlavə edək. Yəni "myapp" adlı qovluğun içərisində "templates" adlı bir qovluq var idi. Bu qovluğun içərisində isə "index.html" adlı bir fayl var idi. İndi isə "templates" adlı qovluğun içərisində "templates_myapp" adlı bir qovluq yaradırıq və "index.html" adlı faylı bu yeni yaradılan "myapp" adlı qovluğun içərisinə köçürürük. Yəni belə olacaqdır: "myproject/myapp/templates/templates_myapp/index.html". Həmçinin həmin "templates_myapp" adlı qovluğun içərisində "blogs.html" və "blog-details.html" adlı bir fayl yaradırıq. Yəni gedişat aşağıdakı kimi olacaqdır:

#? 1) Bu dəfə isə yaratdığımız bu faylda heçnə yazmağa ehtiyac yoxdur. Çünki biz artıq "index", "blogs", və "blog_details" adlı görünüşlər yaratmışıq.




#& 9) Öncə yaratdığımız ana qovluq olan "myproject" adlı qovluğun içərisində "templates" adlı bir qovluq yaratmalıyıq.

#? 1) Bu dəfə isə yaratdığımız bu faylda heçnə yazmağa ehtiyac yoxdur. Çünki biz artıq "index", "blogs", və "blog_details" adlı görünüşlər yaratmışıq.




#& 10) Öncə yaratdığımız ana qovluq olan "myproject" adlı qovluğun içərisində "static" adlı bir qovluq yaratmalıyıq.

#? 1) Bu dəfə isə yaratdığımız bu faylda heçnə yazmağa ehtiyac yoxdur. Çünki biz artıq "index", "blogs", və "blog_details" adlı görünüşlər yaratmışıq.




#& 11) Ana səhifəmizə "index.html"a şəkil əlavə edək.

#? 1) Bu dəfə isə yaratdığımız bu faylda heçnə yazmağa ehtiyac yoxdur. Çünki biz artıq "index", "blogs", və "blog_details" adlı görünüşlər yaratmışıq.




#& 12) Bu dəfə ana qovluq olan "myproject" adlı qovluğun içərisində yox bu çölündə "static" adlı bir qovluq yaradaq səhifələrin arxa-fon rəngini dəyişək va ana səhifəyə yəni "index.html"a ordan bir şəkil əlavə edək.

#? 1) Bu dəfə isə yaratdığımız bu faylda heçnə yazmağa ehtiyac yoxdur. Çünki biz artıq "index", "blogs", və "blog_details" adlı görünüşlər yaratmışıq.




#& 13) Hər bir səhifənin özünə bir "css" faylı əlavə edək.

#? 1) Bu dəfə isə yaratdığımız bu faylda heçnə yazmağa ehtiyac yoxdur. Çünki biz artıq "index", "blogs", və "blog_details" adlı görünüşlər yaratmışıq.




#& 25) Admin Proyekti

admin.site.site_url = '/user/'




#& 33) İmage Uploads.

from django.urls import path, include

from django.conf.urls.static import static

from django.conf import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    
    path('user/', include('myapp.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)