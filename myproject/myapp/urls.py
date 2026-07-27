
#& 1) Öncə sadə bir görüntü (view) yaradaq. Yəni "http://127.0.0.1:8000/" ünvanına daxil olduqda "index.html" adlı bir səhifə göstərmək istəyirik. 

# from django.urls import path

# from . import views

# http://127.0.0.1:8000/ => index.html or home page

# urlpatterns = [
#     path('', views.index, name='home page'),
# ]

#? 1) " from django.urls import path " - Burda neylədik? "path" adlı bir funksiyanı "django.urls" modulundan idxal etdik. Bu funksiya, URL-ləri müəyyən etmək və onlara uyğun görünüşləri (views) təyin etmək üçün istifadə olunur. "path" funksiyası, URL nümunələrini və onlara uyğun görünüşləri təyin etmək üçün istifadə olunur. Bu, Django proyektinizin URL-lərini idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir.

#? 2) " from . import views " - Burda neylədik? "views" adlı bir modulu cari qovluqdan (yəni "myapp" adlı tətbiqin içərisindən) idxal etdik. Bu modul, URL-lərə uyğun görünüşləri (views) təyin etmək üçün istifadə olunur. "views" modulu, Django proyektinizin görünüşlərini (views) ehtiva edir və bu görünüşlər, URL-lərə uyğun olaraq istifadəçilərə göstəriləcək səhifələri təyin edir. Bu, Django proyektinizin URL-lərini idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir.

#? 3) " urlpatterns = [path('', views.index, name='home page'),]" - Burda neylədik? "urlpatterns" adlı bir siyahı yaratdıq və bu siyahıya "path" funksiyasını istifadə edərək bir URL nümunəsi əlavə etdik. Bu nümunə, boş URL (yəni "http://127.0.0.1:8000/") üçün "views.index" adlı bir görünüşü təyin edir və bu görünüşə "home page" adını verir. Bu, Django proyektinizin URL-lərini idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. Bu nümunə, istifadəçilərin "http://127.0.0.1:8000/" URL-ə daxil olduqda "views.index" adlı görünüşün göstəriləcəyini təyin edir. "name='home page'" hissəsi isə bu URL nümunəsinə "home page" adını verir, bu da URL-ləri daha asan idarə etməyə və onlara istinad etməyə kömək edir.




#& 2) İndi isə əsas səhifə daxil olmaq üçün 2-ci seçimi yaradırıq. Yəni "# http://127.0.0.1:8000/index" ünvanına daxil olduqda da "index.html" adlı bir səhifə göstərmək istəyirik.

# from django.urls import path

# from . import views

# # http://127.0.0.1:8000/index => index.html or home page

# urlpatterns = [
#     path('', views.index, name='home page'),
#     path('index', views.index, name='home page'),
# ]

#? 1) " from django.urls import path " - Burda neylədik? "path" adlı bir funksiyanı "django.urls" modulundan idxal etdik. Bu funksiya, URL-ləri müəyyən etmək və onlara uyğun görünüşləri (views) təyin etmək üçün istifadə olunur. "path" funksiyası, URL nümunələrini və onlara uyğun görünüşləri təyin etmək üçün istifadə olunur. Bu, Django proyektinizin URL-lərini idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir.

#? 2) " from . import views " - Burda neylədik? "views" adlı bir modulu cari qovluqdan (yəni "myapp" adlı tətbiqin içərisindən) idxal etdik. Bu modul, URL-lərə uyğun görünüşləri (views) təyin etmək üçün istifadə olunur. "views" modulu, Django proyektinizin görünüşlərini (views) ehtiva edir və bu görünüşlər, URL-lərə uyğun olaraq istifadəçilərə göstəriləcək səhifələri təyin edir. Bu, Django proyektinizin URL-lərini idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir.

#? 3) " urlpatterns = [path('', views.index, name='home page'),]" - Burda neylədik? "urlpatterns" adlı bir siyahı yaratdıq və bu siyahıya "path" funksiyasını istifadə edərək bir URL nümunəsi əlavə etdik. Bu nümunə, boş URL (yəni "http://127.0.0.1:8000/") üçün "views.index" adlı bir görünüşü təyin edir və bu görünüşə "home page" adını verir. Bu, Django proyektinizin URL-lərini idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. Bu nümunə, istifadəçilərin "http://127.0.0.1:8000/" URL-ə daxil olduqda "views.index" adlı görünüşün göstəriləcəyini təyin edir. "name='home page'" hissəsi isə bu URL nümunəsinə "home page" adını verir, bu da URL-ləri daha asan idarə etməyə və onlara istinad etməyə kömək edir.

#? 4) " path('index', views.index, name='home page')," - Burda neylədik? "path" funksiyasını istifadə edərək bir URL nümunəsi əlavə etdik. Bu nümunə, "index" URL-i (yəni "http://127.0.0.1:8000/index") üçün "views.index" adlı bir görünüşü təyin edir və bu görünüşə "home page" adını verir. Bu, Django proyektinizin URL-lərini idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. Bu nümunə, istifadəçilərin "http://127.0.0.1:8000/index" URL-ə daxil olduqda "views.index" adlı görünüşün göstəriləcəyini təyin edir. "name='home page'" hissəsi isə bu URL nümunəsinə "home page" adını verir, bu da URL-ləri daha asan idarə etməyə və onlara istinad etməyə kömək edir. Bu nümunə, istifadəçilərin həm "http://127.0.0.1:8000/" həm də "http://127.0.0.1:8000/index" URL-lərinə daxil olduqda eyni görünüşün göstəriləcəyini təmin edir.




#& 3) "Blogs" adlı bir səhifə daxil olmaq üçün 3-cü seçimi yaradırıq. Yəni "http://127.0.0.1:8000/blogs" ünvanına daxil olduqda "blogs.html" adlı bir səhifə göstərmək istəyirik.

# from django.urls import path

# from . import views

# # http://127.0.0.1:8000/blogs => blogs

# urlpatterns = [
#     path('', views.index, name='home page'),
#     path('index', views.index, name='home page'),
#     path('blogs', views.blogs, name='blogs'),
# ]

#? 1) " from django.urls import path " - Burda neylədik? "path" adlı bir funksiyanı "django.urls" modulundan idxal etdik. Bu funksiya, URL-ləri müəyyən etmək və onlara uyğun görünüşləri (views) təyin etmək üçün istifadə olunur. "path" funksiyası, URL nümunələrini və onlara uyğun görünüşləri təyin etmək üçün istifadə olunur. Bu, Django proyektinizin URL-lərini idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir.

#? 2) " from . import views " - Burda neylədik? "views" adlı bir modulu cari qovluqdan (yəni "myapp" adlı tətbiqin içərisindən) idxal etdik. Bu modul, URL-lərə uyğun görünüşləri (views) təyin etmək üçün istifadə olunur. "views" modulu, Django proyektinizin görünüşlərini (views) ehtiva edir və bu görünüşlər, URL-lərə uyğun olaraq istifadəçilərə göstəriləcək səhifələri təyin edir. Bu, Django proyektinizin URL-lərini idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir.

#? 3) " urlpatterns = [path('', views.index, name='home page'),]" - Burda neylədik? "urlpatterns" adlı bir siyahı yaratdıq və bu siyahıya "path" funksiyasını istifadə edərək bir URL nümunəsi əlavə etdik. Bu nümunə, boş URL (yəni "http://127.0.0.1:8000/") üçün "views.index" adlı bir görünüşü təyin edir və bu görünüşə "home page" adını verir. Bu, Django proyektinizin URL-lərini idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. Bu nümunə, istifadəçilərin "http://127.0.0.1:8000/" URL-ə daxil olduqda "views.index" adlı görünüşün göstəriləcəyini təyin edir. "name='home page'" hissəsi isə bu URL nümunəsinə "home page" adını verir, bu da URL-ləri daha asan idarə etməyə və onlara istinad etməyə kömək edir.

#? 4) " path('index', views.index, name='home page')," - Burda neylədik? "path" funksiyasını istifadə edərək bir URL nümunəsi əlavə etdik. Bu nümunə, "index" URL-i (yəni "http://127.0.0.1:8000/index") üçün "views.index" adlı bir görünüşü təyin edir və bu görünüşə "home page" adını verir. Bu, Django proyektinizin URL-lərini idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. Bu nümunə, istifadəçilərin "http://127.0.0.1:8000/index" URL-ə daxil olduqda "views.index" adlı görünüşün göstəriləcəyini təyin edir. "name='home page'" hissəsi isə bu URL nümunəsinə "home page" adını verir, bu da URL-ləri daha asan idarə etməyə və onlara istinad etməyə kömək edir. Bu nümunə, istifadəçilərin həm "http://127.0.0.1:8000/" həm də "http://127.0.0.1:8000/index" URL-lərinə daxil olduqda eyni görünüşün göstəriləcəyini təmin edir.

#? 5) " path('blogs', views.blogs, name='blogs'), " - Burda neylədik? "path" funksiyasını istifadə edərək bir URL nümunəsi əlavə etdik. Bu nümunə, "blogs" URL-i (yəni "http://127.0.0.1:8000/blogs") üçün "views.blogs" adlı bir görünüşü təyin edir və bu görünüşə "blogs" adını verir. Bu, Django proyektinizin URL-lərini idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. Bu nümunə, istifadəçilərin "http://127.0.0.1:8000/blogs" URL-ə daxil olduqda "views.blogs" adlı görünüşün göstəriləcəyini təyin edir. "name='blogs'" hissəsi isə bu URL nümunəsinə "blogs" adını verir, bu da URL-ləri daha asan idarə etməyə və onlara istinad etməyə kömək edir.




#& 4) "Blogs details" adlı bir səhifə daxil olmaq üçün 4-cü seçimi yaradırıq. Məsələn "http://127.0.0.1:8000/blogs/1" ünvanına daxil olduqda "blogs details.html" adlı bir səhifə göstərmək istəyirik. Yaxud "http://127.0.0.1:8000/blogs/5" ünvanına daxil olduqda da "blogs details.html" adlı bir səhifə göstərmək istəyirik. Yəni "blogs/1", "blogs/5" və s. kimi URL-lərə daxil olduqda eyni görünüşün göstəriləcəyini təmin etmək istəyirik.

# from django.urls import path

# from . import views

# # http://127.0.0.1:8000/blogs => blogs

# urlpatterns = [
#     path('', views.index, name='home page'),
#     path('index', views.index, name='home page'),
#     path('blogs', views.blogs, name='blogs'),
#     path('blogs/<int:id>', views.blog_details),
# ]

#? 1) " from django.urls import path " - Burda neylədik? "path" adlı bir funksiyanı "django.urls" modulundan idxal etdik. Bu funksiya, URL-ləri müəyyən etmək və onlara uyğun görünüşləri (views) təyin etmək üçün istifadə olunur. "path" funksiyası, URL nümunələrini və onlara uyğun görünüşləri təyin etmək üçün istifadə olunur. Bu, Django proyektinizin URL-lərini idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir.

#? 2) " from . import views " - Burda neylədik? "views" adlı bir modulu cari qovluqdan (yəni "myapp" adlı tətbiqin içərisindən) idxal etdik. Bu modul, URL-lərə uyğun görünüşləri (views) təyin etmək üçün istifadə olunur. "views" modulu, Django proyektinizin görünüşlərini (views) ehtiva edir və bu görünüşlər, URL-lərə uyğun olaraq istifadəçilərə göstəriləcək səhifələri təyin edir. Bu, Django proyektinizin URL-lərini idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir.

#? 3) " urlpatterns = [path('', views.index, name='home page'),]" - Burda neylədik? "urlpatterns" adlı bir siyahı yaratdıq və bu siyahıya "path" funksiyasını istifadə edərək bir URL nümunəsi əlavə etdik. Bu nümunə, boş URL (yəni "http://127.0.0.1:8000/") üçün "views.index" adlı bir görünüşü təyin edir və bu görünüşə "home page" adını verir. Bu, Django proyektinizin URL-lərini idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. Bu nümunə, istifadəçilərin "http://127.0.0.1:8000/" URL-ə daxil olduqda "views.index" adlı görünüşün göstəriləcəyini təyin edir. "name='home page'" hissəsi isə bu URL nümunəsinə "home page" adını verir, bu da URL-ləri daha asan idarə etməyə və onlara istinad etməyə kömək edir.

#? 4) " path('index', views.index, name='home page')," - Burda neylədik? "path" funksiyasını istifadə edərək bir URL nümunəsi əlavə etdik. Bu nümunə, "index" URL-i (yəni "http://127.0.0.1:8000/index") üçün "views.index" adlı bir görünüşü təyin edir və bu görünüşə "home page" adını verir. Bu, Django proyektinizin URL-lərini idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. Bu nümunə, istifadəçilərin "http://127.0.0.1:8000/index" URL-ə daxil olduqda "views.index" adlı görünüşün göstəriləcəyini təyin edir. "name='home page'" hissəsi isə bu URL nümunəsinə "home page" adını verir, bu da URL-ləri daha asan idarə etməyə və onlara istinad etməyə kömək edir. Bu nümunə, istifadəçilərin həm "http://127.0.0.1:8000/" həm də "http://127.0.0.1:8000/index" URL-lərinə daxil olduqda eyni görünüşün göstəriləcəyini təmin edir.

#? 5) " path('blogs', views.blogs, name='blogs'), " - Burda neylədik? "path" funksiyasını istifadə edərək bir URL nümunəsi əlavə etdik. Bu nümunə, "blogs" URL-i (yəni "http://127.0.0.1:8000/blogs") üçün "views.blogs" adlı bir görünüşü təyin edir və bu görünüşə "blogs" adını verir. Bu, Django proyektinizin URL-lərini idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. Bu nümunə, istifadəçilərin "http://127.0.0.1:8000/blogs" URL-ə daxil olduqda "views.blogs" adlı görünüşün göstəriləcəyini təyin edir. "name='blogs'" hissəsi isə bu URL nümunəsinə "blogs" adını verir, bu da URL-ləri daha asan idarə etməyə və onlara istinad etməyə kömək edir.

#? 6) " path('blogs/<int:id>', views.blog_details), " - Burda neylədik? "path" funksiyasını istifadə edərək bir URL nümunəsi əlavə etdik. Bu nümunə, "blogs/<int:id>" URL-i (yəni "http://127.0.0.1:8000/blogs/1", "http://127.0.0.1:8000/blogs/5" və s.) üçün "views.blog_details" adlı bir görünüşü təyin edir. Bu nümunədə "<int:id>" hissəsi, URL-də bir tam ədəd (integer) parametrini qəbul edir və bu parametr "id" adlandırılır. Bu, Django proyektinizin URL-lərini idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. Bu nümunə, istifadəçilərin "http://127.0.0.1:8000/blogs/1", "http://127.0.0.1:8000/blogs/5" və s. URL-lərinə daxil olduqda "views.blog_details" adlı görünüşün göstəriləcəyini təyin edir. Bu nümunə, istifadəçilərin "blogs/1", "blogs/5" və s. kimi URL-lərə daxil olduqda eyni görünüşün göstəriləcəyini təmin edir, lakin bu görünüşdə "id" parametrinin dəyəri fərqli olacaqdır. Bu, dinamik URL-lər yaratmağa və onlara uyğun görünüşləri təyin etməyə imkan verir.




#& 5) Bunları yazdıqdan sonra xəta verməsin düzgün işləsin deyə "myproject" adlı əsas qovluğun içərisində "myproject" qovluğunda yerləşən "urls.py" adlı fayla daxil olub aşağıdakı kodu yazırıq:

#? 1) Bu dəfə isə yaratdığımız bu faylda heçnə yazmağa ehtiyac yoxdur. Çünki biz artıq "index", "blogs", və "blog_details" adlı görünüşlər yaratmışıq.




#& 6) Əlavə olaraq bunların hamısının qabağına "user" sözünü əlavə edə bilərik. Yəni "http://127.0.0.1:8000/user/" ünvanına daxil olduqda "home page" adlı bir səhifə göstəriləcəkdir. "http://127.0.0.1:8000/user/index" ünvanına daxil olduqda "home page" adlı bir səhifə göstəriləcəkdir. "http://127.0.0.1:8000/user/blogs" ünvanına daxil olduqda "blogs" adlı bir səhifə göstəriləcəkdir. "http://127.0.0.1:8000/user/blog/1" və "http://127.0.0.1:8000/user/blog/5" və s. ünvanlarına daxil olduqda isə "blog details 1" və "blog details 5" və s. adlı səhifələr göstəriləcəkdir. Yəni "user/blogs/1", "user/blogs/5" və s. kimi URL-lərə daxil olduqda eyni görünüşün göstəriləcəyini təmin etmiş oluruq. Bunun üçün "myapp" adlı qovluğun içərisində "urls.py" adlı faylın içərisində aşağıdakı kodu yazırıq:

#? 1) Bu dəfə isə yaratdığımız bu faylda heçnə yazmağa ehtiyac yoxdur. Çünki biz artıq "index", "blogs", və "blog_details" adlı görünüşlər yaratmışıq.


# *******************************


#& 7) Öncə yaratdığımız ana qovluq olan "myproject" adlı qovluğun içərisində "myapp" adlı qovluğun içərisində "templates" adlı bir qovluq yaratmalıyıq.

#? 1) Bu dəfə isə yaratdığımız bu faylda heçnə yazmağa ehtiyac yoxdur. Çünki biz artıq "index", "blogs", və "blog_details" adlı görünüşlər yaratmışıq.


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




#& 18) Page Links

# from django.urls import path

# from . import views

# # http://127.0.0.1:8000/blogs => blogs

# urlpatterns = [
#     path('', views.index, name='home'),
#     path('index', views.index, name='home'),
#     path('blogs', views.blogs, name='blogs'),
#     path('blogs/<int:id>', views.blog_details, name='blog details'),
# ]


#! 32) Slug ilə Blog Detalının Alınması.  # bunu edəndə "#& 18) Page Links" hissəsindəki bütün kodları deaktiv edirik.




#& 32) Slug ilə Blog Detalının Alınması.

# from django.urls import path

# from . import views

# # http://127.0.0.1:8000/blogs => blogs

# urlpatterns = [
#     path('', views.index, name='home'),
#     path('index', views.index, name='home'),
#     path('blogs', views.blogs, name='blogs'),
#     path('blogs/<slug:slug>', views.blog_details, name='blog details'),
# ]


#! 35) Dinamik Kateqoriya Menyusu.  # bunu edəndə "#& 32) Slug ilə Blog Detalının Alınması." hissəsindəki bütün kodları deaktiv edirik.




#& 35) Dinamik Kateqoriya Menyusu.

from django.urls import path

from . import views

# http://127.0.0.1:8000/blogs => blogs

urlpatterns = [
    path('', views.index, name='home'),
    path('index', views.index, name='home'),
    path('blogs', views.blogs, name='blogs'),
    path('category/<slug:slug>', views.blogs_by_category, name='blogs_by_category'), 
    path('blogs/<slug:slug>', views.blog_details, name='blog details'),
]