
#& 1) Öncə sadə bir görüntü (view) yaradaq. Yəni "http://127.0.0.1:8000/" ünvanına daxil olduqda "index.html" adlı bir səhifə göstərmək istəyirik. 

# from django.http import HttpResponse

# # Create your views here.
# def index(request):
#     return HttpResponse("home page")

#? 1) " from django.http import HttpResponse " - Burda neylədik? "HttpResponse" adlı bir sinifi "django.http" modulundan idxal etdik. Bu sinif, Django proyektinizin görünüşlərində (views) istifadə olunur və HTTP cavablarını yaratmaq üçün istifadə edilir. "HttpResponse" sinifi, bir HTTP cavabı yaratmaq və onu istifadəçiyə göndərmək üçün istifadə olunur. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "HttpResponse" sinifi, bir mətn, HTML, JSON və ya digər növ məlumatları istifadəçiyə göndərmək üçün istifadə edilə bilər.

#? 2) " def index(request): " - Burda neylədik? "index" adlı bir funksiya yaratdıq və bu funksiya, HTTP sorğusunu (request) qəbul edir. Bu funksiya, Django proyektinizin görünüşlərindən (views) biridir və bu görünüş, istifadəçilərin "http://127.0.0.1:8000/" URL-ə daxil olduqda göstəriləcək səhifəni təyin edir. "index" funksiyası, HTTP sorğusunu qəbul edir və bu sorğuya cavab olaraq bir HTTP cavabı (HttpResponse) yaradır və onu istifadəçiyə göndərir. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "index" funksiyası, istifadəçilərin "http://

#? 3) " return HttpResponse("home page") " - Burda neylədik? "index" funksiyası, HTTP sorğusunu qəbul etdikdən sonra, "HttpResponse" sinifini istifadə edərək bir HTTP cavabı yaradır və bu cavaba "home page" mətnini daxil edir. Bu cavab, istifadəçiyə göndərilir və istifadəçi, "http://127.0.0.1:8000/" URL-ə daxil olduqda "home page" mətnini görəcəkdir. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "HttpResponse" sinifi, bir mətn, HTML, JSON və ya digər növ məlumatları istifadəçiyə göndərmək üçün istifadə edilə bilər. Bu nümunədə, "home page" mətnini istifadəçiyə göndəririk.




#& 2) İndi isə əsas səhifə daxil olmaq üçün 2-ci seçimi yaradırıq. Yəni "# http://127.0.0.1:8000/index" ünvanına daxil olduqda da "index.html" adlı bir səhifə göstərmək istəyirik. - Bu dəfə isə bu faylda yazmağa ehtiyac yoxdur. Çünki biz artıq "index" adlı bir görünüş yaratmışdıq və bu görünüş, həm "http://127.0.0.1:8000/" həm də "http://127.0.0.1:8000/index" URL-lərinə daxil olduqda göstəriləcəkdir. Yəni "views.py" adlı faylın içərisində yenə də aşağıdakı kod olacaqdır:

# from django.http import HttpResponse

# # Create your views here.
# def index(request):
#     return HttpResponse("home page")




#& 3) "Blogs" adlı bir səhifə daxil olmaq üçün 3-cü seçimi yaradırıq. Yəni "http://127.0.0.1:8000/blogs" ünvanına daxil olduqda "blogs.html" adlı bir səhifə göstərmək istəyirik.

# from django.http import HttpResponse

# # Create your views here.
# def index(request):
#     return HttpResponse("home page")

# def blogs(request):
#     return HttpResponse("blogs")

#? 1) " from django.http import HttpResponse " - Burda neylədik? "HttpResponse" adlı bir sinifi "django.http" modulundan idxal etdik. Bu sinif, Django proyektinizin görünüşlərində (views) istifadə olunur və HTTP cavablarını yaratmaq üçün istifadə edilir. "HttpResponse" sinifi, bir HTTP cavabı yaratmaq və onu istifadəçiyə göndərmək üçün istifadə olunur. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "HttpResponse" sinifi, bir mətn, HTML, JSON və ya digər növ məlumatları istifadəçiyə göndərmək üçün istifadə edilə bilər.

#? 2) " def index(request): " - Burda neylədik? "index" adlı bir funksiya yaratdıq və bu funksiya, HTTP sorğusunu (request) qəbul edir. Bu funksiya, Django proyektinizin görünüşlərindən (views) biridir və bu görünüş, istifadəçilərin "http://127.0.0.1:8000/" URL-ə daxil olduqda göstəriləcək səhifəni təyin edir. "index" funksiyası, HTTP sorğusunu qəbul edir və bu sorğuya cavab olaraq bir HTTP cavabı (HttpResponse) yaradır və onu istifadəçiyə göndərir. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "index" funksiyası, istifadəçilərin "http://

#? 3) " return HttpResponse("home page") " - Burda neylədik? "index" funksiyası, HTTP sorğusunu qəbul etdikdən sonra, "HttpResponse" sinifini istifadə edərək bir HTTP cavabı yaradır və bu cavaba "home page" mətnini daxil edir. Bu cavab, istifadəçiyə göndərilir və istifadəçi, "http://127.0.0.1:8000/" URL-ə daxil olduqda "home page" mətnini görəcəkdir. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "HttpResponse" sinifi, bir mətn, HTML, JSON və ya digər növ məlumatları istifadəçiyə göndərmək üçün istifadə edilə bilər. Bu nümunədə, "home page" mətnini istifadəçiyə göndəririk.

#? 4) " def blogs(request): " - Burda neylədik? "blogs" adlı bir funksiya yaratdıq və bu funksiya, HTTP sorğusunu (request) qəbul edir. Bu funksiya, Django proyektinizin görünüşlərindən (views) biridir və bu görünüş, istifadəçilərin "http://127.0.0.1:8000/blogs" URL-ə daxil olduqda göstəriləcək səhifəni təyin edir. "blogs" funksiyası, HTTP sorğusunu qəbul edir və bu sorğuya cavab olaraq bir HTTP cavabı (HttpResponse) yaradır və onu istifadəçiyə göndərir. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "blogs" funksiyası, istifadəçilərin "http://127.0.0.1:8000/blogs" URL-ə daxil olduqda "blogs" mətnini görəcəkdir. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "HttpResponse" sinifi, bir mətn, HTML, JSON və ya digər növ məlumatları istifadəçiyə göndərmək üçün istifadə edilə bilər. Bu nümunədə, "blogs" mətnini istifadəçiyə göndəririk.

#? 5) " return HttpResponse("blogs") " - Burda neylədik? "blogs" funksiyası, HTTP sorğusunu qəbul etdikdən sonra, "HttpResponse" sinifini istifadə edərək bir HTTP cavabı yaradır və bu cavaba "blogs" mətnini daxil edir. Bu cavab, istifadəçiyə göndərilir və istifadəçi, "http://127.0.0.1:8000/blogs" URL-ə daxil olduqda "blogs" mətnini görəcəkdir. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "HttpResponse" sinifi, bir mətn, HTML, JSON və ya digər növ məlumatları istifadəçiyə göndərmək üçün istifadə edilə bilər. Bu nümunədə, "blogs" mətnini istifadəçiyə göndəririk.




#& 4) "Blogs details" adlı bir səhifə daxil olmaq üçün 4-cü seçimi yaradırıq. Məsələn "http://127.0.0.1:8000/blogs/1" ünvanına daxil olduqda "blogs details.html" adlı bir səhifə göstərmək istəyirik. Yaxud "http://127.0.0.1:8000/blogs/5" ünvanına daxil olduqda da "blogs details.html" adlı bir səhifə göstərmək istəyirik. Yəni "blogs/1", "blogs/5" və s. kimi URL-lərə daxil olduqda eyni görünüşün göstəriləcəyini təmin etmək istəyirik.

# from django.http import HttpResponse

# # Create your views here.
# def index(request):
#     return HttpResponse("home page")

# def blogs(request):
#     return HttpResponse("blogs")

# def blog_details(request, id):
#     return HttpResponse("blog details " + str(id))

#? 1) " from django.http import HttpResponse " - Burda neylədik? "HttpResponse" adlı bir sinifi "django.http" modulundan idxal etdik. Bu sinif, Django proyektinizin görünüşlərində (views) istifadə olunur və HTTP cavablarını yaratmaq üçün istifadə edilir. "HttpResponse" sinifi, bir HTTP cavabı yaratmaq və onu istifadəçiyə göndərmək üçün istifadə olunur. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "HttpResponse" sinifi, bir mətn, HTML, JSON və ya digər növ məlumatları istifadəçiyə göndərmək üçün istifadə edilə bilər.

#? 2) " def index(request): " - Burda neylədik? "index" adlı bir funksiya yaratdıq və bu funksiya, HTTP sorğusunu (request) qəbul edir. Bu funksiya, Django proyektinizin görünüşlərindən (views) biridir və bu görünüş, istifadəçilərin "http://127.0.0.1:8000/" URL-ə daxil olduqda göstəriləcək səhifəni təyin edir. "index" funksiyası, HTTP sorğusunu qəbul edir və bu sorğuya cavab olaraq bir HTTP cavabı (HttpResponse) yaradır və onu istifadəçiyə göndərir. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "index" funksiyası, istifadəçilərin "http://

#? 3) " return HttpResponse("home page") " - Burda neylədik? "index" funksiyası, HTTP sorğusunu qəbul etdikdən sonra, "HttpResponse" sinifini istifadə edərək bir HTTP cavabı yaradır və bu cavaba "home page" mətnini daxil edir. Bu cavab, istifadəçiyə göndərilir və istifadəçi, "http://127.0.0.1:8000/" URL-ə daxil olduqda "home page" mətnini görəcəkdir. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "HttpResponse" sinifi, bir mətn, HTML, JSON və ya digər növ məlumatları istifadəçiyə göndərmək üçün istifadə edilə bilər. Bu nümunədə, "home page" mətnini istifadəçiyə göndəririk.

#? 4) " def blogs(request): " - Burda neylədik? "blogs" adlı bir funksiya yaratdıq və bu funksiya, HTTP sorğusunu (request) qəbul edir. Bu funksiya, Django proyektinizin görünüşlərindən (views) biridir və bu görünüş, istifadəçilərin "http://127.0.0.1:8000/blogs" URL-ə daxil olduqda göstəriləcək səhifəni təyin edir. "blogs" funksiyası, HTTP sorğusunu qəbul edir və bu sorğuya cavab olaraq bir HTTP cavabı (HttpResponse) yaradır və onu istifadəçiyə göndərir. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "blogs" funksiyası, istifadəçilərin "http://127.0.0.1:8000/blogs" URL-ə daxil olduqda "blogs" mətnini görəcəkdir. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "HttpResponse" sinifi, bir mətn, HTML, JSON və ya digər növ məlumatları istifadəçiyə göndərmək üçün istifadə edilə bilər. Bu nümunədə, "blogs" mətnini istifadəçiyə göndəririk.

#? 5) " return HttpResponse("blogs") " - Burda neylədik? "blogs" funksiyası, HTTP sorğusunu qəbul etdikdən sonra, "HttpResponse" sinifini istifadə edərək bir HTTP cavabı yaradır və bu cavaba "blogs" mətnini daxil edir. Bu cavab, istifadəçiyə göndərilir və istifadəçi, "http://127.0.0.1:8000/blogs" URL-ə daxil olduqda "blogs" mətnini görəcəkdir. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "HttpResponse" sinifi, bir mətn, HTML, JSON və ya digər növ məlumatları istifadəçiyə göndərmək üçün istifadə edilə bilər. Bu nümunədə, "blogs" mətnini istifadəçiyə göndəririk.

#? 6) " def blog_details(request, id): " - Burda neylədik? "blog_details" adlı bir funksiya yaratdıq və bu funksiya, HTTP sorğusunu (request) və "id" adlı bir parametr qəbul edir. Bu funksiya, Django proyektinizin görünüşlərindən (views) biridir və bu görünüş, istifadəçilərin "http://127.0.0.1:8000/blogs/1" və "http://127.0.0.1:8000/blogs/5" kimi URL-lərə daxil olduqda göstəriləcək səhifəni təyin edir. "blog_details" funksiyası, HTTP sorğusunu və "id" parametrini qəbul edir və bu sorğuya cavab olaraq bir HTTP cavabı (HttpResponse) yaradır və onu istifadəçiyə göndərir. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "blog_details" funksiyası, istifadəçilərin "http://127.0.0.1:8000/blogs/1" URL-ə daxil olduqda "blog details 1" mətnini, "http://127.0.0.1:8000/blogs/5" URL-ə daxil olduqda isə "blog details 5" mətnini görəcəkdir. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "HttpResponse" sinifi, bir mətn, HTML, JSON və ya digər növ məlumatları istifadəçiyə göndərmək üçün istifadə edilə bilər. Bu nümunədə, "blog details " mətnini və "id" parametrini istifadəçiyə göndəririk.

#? 7) " return HttpResponse("blog details " + str(id)) " - Burda neylədik? "blog_details" funksiyası, HTTP sorğusunu və "id" parametrini qəbul etdikdən sonra, "HttpResponse" sinifini istifadə edərək bir HTTP cavabı yaradır və bu cavaba "blog details " mətnini və "id" parametrinin dəyərini daxil edir. Bu cavab, istifadəçiyə göndərilir və istifadəçi, "http://127.0.0.1:8000/blogs/1" URL-ə daxil olduqda "blog details 1" mətnini, "http://127.0.0.1:8000/blogs/5" URL-ə daxil olduqda isə "blog details 5" mətnini görəcəkdir. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "HttpResponse" sinifi, bir mətn, HTML, JSON və ya digər növ məlumatları istifadəçiyə göndərmək üçün istifadə edilə bilər. Bu nümunədə, "blog details " mətnini və "id" parametrinin dəyərini istifadəçiyə göndəririk.




#& 5) Bunları yazdıqdan sonra xəta verməsin düzgün işləsin deyə "myproject" adlı əsas qovluğun içərisində "myproject" qovluğunda yerləşən "urls.py" adlı fayla daxil olub aşağıdakı kodu yazırıq:

#? 1) Bu dəfə isə yaratdığımız bu faylda heçnə yazmağa ehtiyac yoxdur. Çünki biz artıq "index", "blogs", və "blog_details" adlı görünüşlər yaratmışıq.




#& 6) Əlavə olaraq bunların hamısının qabağına "user" sözünü əlavə edə bilərik. Yəni "http://127.0.0.1:8000/user/" ünvanına daxil olduqda "home page" adlı bir səhifə göstəriləcəkdir. "http://127.0.0.1:8000/user/index" ünvanına daxil olduqda "home page" adlı bir səhifə göstəriləcəkdir. "http://127.0.0.1:8000/user/blogs" ünvanına daxil olduqda "blogs" adlı bir səhifə göstəriləcəkdir. "http://127.0.0.1:8000/user/blog/1" və "http://127.0.0.1:8000/user/blog/5" və s. ünvanlarına daxil olduqda isə "blog details 1" və "blog details 5" və s. adlı səhifələr göstəriləcəkdir. Yəni "user/blogs/1", "user/blogs/5" və s. kimi URL-lərə daxil olduqda eyni görünüşün göstəriləcəyini təmin etmiş oluruq. Bunun üçün "myapp" adlı qovluğun içərisində "urls.py" adlı faylın içərisində aşağıdakı kodu yazırıq:

#? 1) Bu dəfə isə yaratdığımız bu faylda heçnə yazmağa ehtiyac yoxdur. Çünki biz artıq "index", "blogs", və "blog_details" adlı görünüşlər yaratmışıq.


# *******************************


#& 7) Öncə yaratdığımız ana qovluq olan "myproject" adlı qovluğun içərisində "myapp" adlı qovluğun içərisində "templates" adlı bir qovluq yaratmalıyıq.

# from django.http import HttpResponse

# from django.shortcuts import render

# # Create your views here.
# def index(request):
#     return render(request, "index.html")

# def blogs(request):
#     return HttpResponse("blogs")

# def blog_details(request, id):
#     return HttpResponse("blog details " + str(id))

#? 1) " from django.http import HttpResponse " - Burda neylədik? "HttpResponse" adlı bir sinifi "django.http" modulundan idxal etdik. Bu sinif, Django proyektinizin görünüşlərində (views) istifadə olunur və HTTP cavablarını yaratmaq üçün istifadə edilir. "HttpResponse" sinifi, bir HTTP cavabı yaratmaq və onu istifadəçiyə göndərmək üçün istifadə olunur. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "HttpResponse" sinifi, bir mətn, HTML, JSON və ya digər növ məlumatları istifadəçiyə göndərmək üçün istifadə edilə bilər.

#? 2) " from django.shortcuts import render " - Burda neylədik? "render" adlı bir funksiyanı "django.shortcuts" modulundan idxal etdik. Bu funksiya, Django proyektinizin görünüşlərində (views) istifadə olunur və HTML şablonlarını render etmək üçün istifadə edilir. "render" funksiyası, bir HTTP sorğusunu (request) və bir şablonun adını (template name) qəbul edir və bu şablonu render edərək bir HTTP cavabı (HttpResponse) yaradır və onu istifadəçiyə göndərir. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "render" funksiyası, HTML şablonlarını render etmək üçün istifadə edilir və bu şablonlar, Django proyektinizin görünüşlərini (views) daha dinamik və interaktiv hala gətirməyə kömək edir.

#? 3) " def index(request): " - Burda neylədik? "index" adlı bir funksiya yaratdıq və bu funksiya, HTTP sorğusunu (request) qəbul edir. Bu funksiya, Django proyektinizin görünüşlərindən (views) biridir və bu görünüş, istifadəçilərin "http://127.0.0.1:8000/user" URL-ə daxil olduqda göstəriləcək səhifəni təyin edir. "index" funksiyası, HTTP sorğusunu qəbul edir və bu sorğuya cavab olaraq bir HTTP cavabı (HttpResponse) yaradır və onu istifadəçiyə göndərir. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "index" funksiyası, istifadəçilərin "http://127.0.0.1:8000/user" və "http://127.0.0.1:8000/user/index" URL-lərinə daxil olduqda "index.html" adlı bir səhifəni görəcəkdir. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "HttpResponse" sinifi, bir mətn, HTML, JSON və ya digər növ məlumatları istifadəçiyə göndərmək üçün istifadə edilə bilər. Bu nümunədə, "index.html" adlı bir faylın içərisindəki məlumatları istifadəçiyə göndəririk.

#? 4) " return render(request, "index.html") " - Burda neylədik? "index" funksiyası, HTTP sorğusunu qəbul etdikdən sonra, "render" funksiyasını istifadə edərək bir HTTP cavabı yaradır və bu cavaba "index.html" adlı bir faylın içərisindəki məlumatları daxil edir. Bu cavab, istifadəçiyə göndərilir və istifadəçi, "http://127.0.0.1:8000/user/" yaxud "http://127.0.0.1:8000/user/index" URL-ə daxil olduqda "index.html" adlı bir səhifəni görəcəkdir. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "HttpResponse" sinifi, bir mətn, HTML, JSON və ya digər növ məlumatları istifadəçiyə göndərmək üçün istifadə edilə bilər. Bu nümunədə, "index.html" adlı bir faylın içərisindəki məlumatları istifadəçiyə göndəririk.

#? 5) " def blogs(request): " - Burda neylədik? "blogs" adlı bir funksiya yaratdıq və bu funksiya, HTTP sorğusunu (request) qəbul edir. Bu funksiya, Django proyektinizin görünüşlərindən (views) biridir və bu görünüş, istifadəçilərin "http://127.0.0.1:8000/blogs" URL-ə daxil olduqda göstəriləcək səhifəni təyin edir. "blogs" funksiyası, HTTP sorğusunu qəbul edir və bu sorğuya cavab olaraq bir HTTP cavabı (HttpResponse) yaradır və onu istifadəçiyə göndərir. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "blogs" funksiyası, istifadəçilərin "http://127.0.0.1:8000/blogs" URL-ə daxil olduqda "blogs" mətnini görəcəkdir. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "HttpResponse" sinifi, bir mətn, HTML, JSON və ya digər növ məlumatları istifadəçiyə göndərmək üçün istifadə edilə bilər. Bu nümunədə, "blogs" mətnini istifadəçiyə göndəririk.

#? 6) " return HttpResponse("blogs") " - Burda neylədik? "blogs" funksiyası, HTTP sorğusunu qəbul etdikdən sonra, "HttpResponse" sinifini istifadə edərək bir HTTP cavabı yaradır və bu cavaba "blogs" mətnini daxil edir. Bu cavab, istifadəçiyə göndərilir və istifadəçi, "http://127.0.0.1:8000/blogs" URL-ə daxil olduqda "blogs" mətnini görəcəkdir. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "HttpResponse" sinifi, bir mətn, HTML, JSON və ya digər növ məlumatları istifadəçiyə göndərmək üçün istifadə edilə bilər. Bu nümunədə, "blogs" mətnini istifadəçiyə göndəririk.

#? 7) " def blog_details(request, id): " - Burda neylədik? "blog_details" adlı bir funksiya yaratdıq və bu funksiya, HTTP sorğusunu (request) və "id" adlı bir parametr qəbul edir. Bu funksiya, Django proyektinizin görünüşlərindən (views) biridir və bu görünüş, istifadəçilərin "http://127.0.0.1:8000/blogs/1" və "http://127.0.0.1:8000/blogs/5" kimi URL-lərə daxil olduqda göstəriləcək səhifəni təyin edir. "blog_details" funksiyası, HTTP sorğusunu və "id" parametrini qəbul edir və bu sorğuya cavab olaraq bir HTTP cavabı (HttpResponse) yaradır və onu istifadəçiyə göndərir. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "blog_details" funksiyası, istifadəçilərin "http://127.0.0.1:8000/blogs/1" URL-ə daxil olduqda "blog details 1" mətnini, "http://127.0.0.1:8000/blogs/5" URL-ə daxil olduqda isə "blog details 5" mətnini görəcəkdir. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "HttpResponse" sinifi, bir mətn, HTML, JSON və ya digər növ məlumatları istifadəçiyə göndərmək üçün istifadə edilə bilər. Bu nümunədə, "blog details " mətnini və "id" parametrini istifadəçiyə göndəririk.

#? 8) " return HttpResponse("blog details " + str(id)) " - Burda neylədik? "blog_details" funksiyası, HTTP sorğusunu və "id" parametrini qəbul etdikdən sonra, "HttpResponse" sinifini istifadə edərək bir HTTP cavabı yaradır və bu cavaba "blog details " mətnini və "id" parametrinin dəyərini daxil edir. Bu cavab, istifadəçiyə göndərilir və istifadəçi, "http://127.0.0.1:8000/blogs/1" URL-ə daxil olduqda "blog details 1" mətnini, "http://127.0.0.1:8000/blogs/5" URL-ə daxil olduqda isə "blog details 5" mətnini görəcəkdir. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "HttpResponse" sinifi, bir mətn, HTML, JSON və ya digər növ məlumatları istifadəçiyə göndərmək üçün istifadə edilə bilər. Bu nümunədə, "blog details " mətnini və "id" parametrinin dəyərini istifadəçiyə göndəririk.


# *******************************


#& 8) Ancaq burada önəmli olan odur ki, "index.html" fərqli bir tətbiqin (app) daxilində də ola bilər və "settings.py"dakı "'APP_DIRS': True," ayarına görə, biz sistemə bütün tətbiqlərin daxilindəki templates qovluqlarını axtarmağı əmr etmiş oluruq. Buna görə də, məsələn, "B" tətbiqinin daxilində də "index.html" səhifəsi olmuş olsaydı, bu halda bizim əsas tətbiqimizdən önə daxil olub həmin tətbiqin "index.html" səhifəsini qarşımıza çıxara bilərdi. Bunun fərqini qoymaq (və qarışıqlığın qarşısını almaq) üçün isə "templates" qovluğunun daxilinə keçib, aidiyyatı tətbiqin adını da qovluq olaraq əlavə edək. Yəni "myapp" adlı qovluğun içərisində "templates" adlı bir qovluq var idi. Bu qovluğun içərisində isə "index.html" adlı bir fayl var idi. İndi isə "templates" adlı qovluğun içərisində "templates_myapp" adlı bir qovluq yaradırıq və "index.html" adlı faylı bu yeni yaradılan "myapp" adlı qovluğun içərisinə köçürürük. Yəni belə olacaqdır: "myproject/myapp/templates/templates_myapp/index.html". Həmçinin həmin "templates_myapp" adlı qovluğun içərisində "blogs.html" və "blog-details.html" adlı bir fayl yaradırıq. Yəni gedişat aşağıdakı kimi olacaqdır:

# from django.http import HttpResponse

# from django.shortcuts import render

# # Create your views here.
# def index(request):
#     return render(request, "templates_myapp/index.html")

# def blogs(request):
#     return render(request, "templates_myapp/blog.html")

# def blog_details(request, id):
#     return render(request, "templates_myapp/blog-details.html", {"id": id})


#! 19) Dinamik Məlumatla Çalışma. # Bunu edəndə " & 8) " burda yazdığımız bunların hamısını sildik

#? 1) " from django.http import HttpResponse " - Burda neylədik? "HttpResponse" adlı bir sinifi "django.http" modulundan idxal etdik. Bu sinif, Django proyektinizin görünüşlərində (views) istifadə olunur və HTTP cavablarını yaratmaq üçün istifadə edilir. "HttpResponse" sinifi, bir HTTP cavabı yaratmaq və onu istifadəçiyə göndərmək üçün istifadə olunur. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "HttpResponse" sinifi, bir mətn, HTML, JSON və ya digər növ məlumatları istifadəçiyə göndərmək üçün istifadə edilə bilər.

#? 2) " from django.shortcuts import render " - Burda neylədik? "render" adlı bir funksiyanı "django.shortcuts" modulundan idxal etdik. Bu funksiya, Django proyektinizin görünüşlərində (views) istifadə olunur və HTML şablonlarını render etmək üçün istifadə edilir. "render" funksiyası, bir HTTP sorğusunu (request) və bir şablonun adını (template name) qəbul edir və bu şablonu render edərək bir HTTP cavabı (HttpResponse) yaradır və onu istifadəçiyə göndərir. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "render" funksiyası, HTML şablonlarını render etmək üçün istifadə edilir və bu şablonlar, Django proyektinizin görünüşlərini (views) daha dinamik və interaktiv hala gətirməyə kömək edir.

#? 3) " def index(request): " - Burda neylədik? "index" adlı bir funksiya yaratdıq və bu funksiya, HTTP sorğusunu (request) qəbul edir. Bu funksiya, Django proyektinizin görünüşlərindən (views) biridir və bu görünüş, istifadəçilərin "http://127.0.0.1:8000/user" URL-ə daxil olduqda göstəriləcək səhifəni təyin edir. "index" funksiyası, HTTP sorğusunu qəbul edir və bu sorğuya cavab olaraq bir HTTP cavabı (HttpResponse) yaradır və onu istifadəçiyə göndərir. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "index" funksiyası, istifadəçilərin "http://127.0.0.1:8000/user" və "http://127.0.0.1:8000/user/index" URL-lərinə daxil olduqda "index.html" adlı bir səhifəni görəcəkdir. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "HttpResponse" sinifi, bir mətn, HTML, JSON və ya digər növ məlumatları istifadəçiyə göndərmək üçün istifadə edilə bilər. Bu nümunədə, "index.html" adlı bir faylın içərisindəki məlumatları istifadəçiyə göndəririk.

#? 4) " return render(request, "templates_myapp/index.html") " - Burda neylədik? "index" funksiyası, HTTP sorğusunu qəbul etdikdən sonra, "render" funksiyasını istifadə edərək bir HTTP cavabı yaradır və bu cavaba "templates_myapp/index.html" adlı bir faylın içərisindəki məlumatları daxil edir. Bu cavab, istifadəçiyə göndərilir və istifadəçi, "http://127.0.0.1:8000/user/" yaxud "http://127.0.0.1:8000/user/index" URL-ə daxil olduqda "index.html" adlı bir səhifəni görəcəkdir. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "HttpResponse" sinifi, bir mətn, HTML, JSON və ya digər növ məlumatları istifadəçiyə göndərmək üçün istifadə edilə bilər. Bu nümunədə, "index.html" adlı bir faylın içərisindəki məlumatları istifadəçiyə göndəririk.

#? 5) " def blogs(request): " - Burda neylədik? "blogs" adlı bir funksiya yaratdıq və bu funksiya, HTTP sorğusunu (request) qəbul edir. Bu funksiya, Django proyektinizin görünüşlərindən (views) biridir və bu görünüş, istifadəçilərin "http://127.0.0.1:8000/user/blogs" URL-ə daxil olduqda göstəriləcək səhifəni təyin edir. "blogs" funksiyası, HTTP sorğusunu qəbul edir və bu sorğuya cavab olaraq bir HTTP cavabı (HttpResponse) yaradır və onu istifadəçiyə göndərir. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "blogs" funksiyası, istifadəçilərin "http://127.0.0.1:8000/user/blogs" URL-ə daxil olduqda "blog.html" adlı bir səhifəni görəcəkdir. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "HttpResponse" sinifi, bir mətn, HTML, JSON və ya digər növ məlumatları istifadəçiyə göndərmək üçün istifadə edilə bilər. Bu nümunədə, "blog.html" adlı bir faylın içərisindəki məlumatları istifadəçiyə göndəririk.

#? 6) " return render(request, "templates_myapp/blog.html") " - Burda neylədik? "blogs" funksiyası, HTTP sorğusunu qəbul etdikdən sonra, "render" funksiyasını istifadə edərək bir HTTP cavabı yaradır və bu cavaba "templates_myapp/blog.html" adlı bir faylın içərisindəki məlumatları daxil edir. Bu cavab, istifadəçiyə göndərilir və istifadəçi, "http://127.0.0.1:8000/user/blogs" URL-ə daxil olduqda "blog.html" adlı bir səhifəni görəcəkdir. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "HttpResponse" sinifi, bir mətn, HTML, JSON və ya digər növ məlumatları istifadəçiyə göndərmək üçün istifadə edilə bilər. Bu nümunədə, "blog.html" adlı bir faylın içərisindəki məlumatları istifadəçiyə göndəririk.

#? 7) " def blog_details(request, id): " - Burda neylədik? "blog_details" adlı bir funksiya yaratdıq və bu funksiya, HTTP sorğusunu (request) və "id" adlı bir parametr qəbul edir. Bu funksiya, Django proyektinizin görünüşlərindən (views) biridir və bu görünüş, istifadəçilərin "http://127.0.0.1:8000/user/blogs/1" və "http://127.0.0.1:8000/user/blogs/5" və s. kimi URL-lərə daxil olduqda göstəriləcək səhifəni təyin edir. "blog_details" funksiyası, HTTP sorğusunu və "id" parametrini qəbul edir və bu sorğuya cavab olaraq bir HTTP cavabı (HttpResponse) yaradır və onu istifadəçiyə göndərir. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "blog_details" funksiyası, istifadəçilərin "http://127.0.0.1:8000/user/blogs/1" və "http://127.0.0.1:8000/user/blogs/5" və s. URL-lərinə daxil olduqda "blog-details.html" adlı bir səhifəni görəcəkdir. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "HttpResponse" sinifi, bir mətn, HTML, JSON və ya digər növ məlumatları istifadəçiyə göndərmək üçün istifadə edilə bilər. Bu nümunədə, "blog-details.html" adlı bir faylın içərisindəki məlumatları istifadəçiyə göndəririk.

#? 8) " return render(request, "templates_myapp/blog-details.html", {"id": id}) " - Burda neylədik? "blog_details" funksiyası, HTTP sorğusunu və "id" parametrini qəbul etdikdən sonra, "render" funksiyasını istifadə edərək bir HTTP cavabı yaradır və bu cavaba "templates_myapp/blog-details.html" adlı bir faylın içərisindəki məlumatları daxil edir. Həmçinin, bu funksiya, "blog-details.html" adlı fayla əlavə olaraq bir kontekst (context) da göndərir. Bu kontekst, "id" adlı bir açar (key) və "id" parametrinin dəyərini ehtiva edir. Bu cavab, istifadəçiyə göndərilir və istifadəçi, "http://127.0.0.1:8000/user/blogs/1" və "http://127.0.0.1:8000/user/blogs/5" və s. URL-lərinə daxil olduqda "blog-details.html" adlı bir səhifəni görəcəkdir. Bu, Django proyektinizin görünüşlərini (views) idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. "HttpResponse" sinifi, bir mətn, HTML, JSON və ya digər növ məlumatları istifadəçiyə göndərmək üçün istifadə edilə bilər. Bu nümunədə, "blog-details.html" adlı bir faylın içərisindəki məlumatları və əlavə olaraq "id" parametrinin dəyərini istifadəçiyə göndəririk.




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




#& 19) Dinamik Məlumatla Çalışma.

# from django.http.response import HttpResponse

# from django.shortcuts import render

# data = {
#     "blogs": [
#         {
#             "id": 1,
#             "title": "Tam Veb Proqramlaşdırma Kursu",
#             "image": "images/all.jpeg",
#             "is_active": True,
#             "is_home": False,
#             "description": "Çox gözəl bir kurs"
#         },
#         {
#             "id": 2,
#             "title": "Python kursu",
#             "image": "images/python.jpeg",
#             "is_active": True,
#             "is_home": True,
#             "description": "Çox gözəl bir kurs"
#         },
#         {
#             "id": 3,
#             "title": "JavaScript kursu",
#             "image": "images/javascript.jpeg",
#             "is_active": False,
#             "is_home": True,
#             "description": "Çox gözəl bir kurs"
#         }
#     ]
# }

# # Create your views here.
# def index(request):
#     context = {
#         "blogs": data["blogs"]
#     }
#     return render(request, "templates_myapp/index.html", context)

# def blogs(request):
#     context = {
#         "blogs": data["blogs"]
#     }
#     return render(request, "templates_myapp/blog.html", context)

# def blog_details(request, id):
#     return render(request, "templates_myapp/blog-details.html", {
#         "id": id
#     })

    
#! 20) Blog Detalının Göstərilməsi. # Bunu edəndə " & 19) " burda yazdığımız bunların hamısını sildik

    
    
    
#& 20) Blog Detalının Göstərilməsi
 
# from django.http.response import HttpResponse

# from django.shortcuts import render

# data = {
#     "blogs": [
#         {
#             "id": 1,
#             "title": "Tam Veb Proqramlaşdırma Kursu",
#             "image": "images/all.jpeg",
#             "is_active": True,
#             "is_home": False,
#             "description": "Çox gözəl bir kurs"
#         },
#         {
#             "id": 2,
#             "title": "Python kursu",
#             "image": "images/python.jpeg",
#             "is_active": True,
#             "is_home": True,
#             "description": "Çox gözəl bir kurs"
#         },
#         {
#             "id": 3,
#             "title": "JavaScript kursu",
#             "image": "images/javascript.jpeg",
#             "is_active": False,
#             "is_home": True,
#             "description": "Çox gözəl bir kurs"
#         }
#     ]
# }

# # Create your views here.
# def index(request):
#     context = {
#         "blogs": data["blogs"]
#     }
#     return render(request, "templates_myapp/index.html", context)

# def blogs(request):
#     context = {
#         "blogs": data["blogs"]
#     }
#     return render(request, "templates_myapp/blog.html", context)

# def blog_details(request, id):
#     blogs = data["blogs"]
    
#     selectedBlog = [blog for blog in blogs if blog["id"] == id][0]
    
#     return render(request, "templates_myapp/blog-details.html", {
#         "blog": selectedBlog              
#     })   
    

#! 20) Qeyd Siyahılama   # Bunu edəndə " & 20) " burda yazdığımız bunların hamısını sildik
 
    
    
    
#& 24) Qeyd Siyahılama    
    
# from django.http.response import HttpResponse

# from django.shortcuts import render

# from myapp.models import Blog

# data = {
#     "blogs": [
#         {
#             "id": 1,
#             "title": "Tam Veb Proqramlaşdırma Kursu",
#             "image": "images/all.jpeg",
#             "is_active": True,
#             "is_home": False,
#             "description": "Çox gözəl bir kurs"
#         },
#         {
#             "id": 2,
#             "title": "Python kursu",
#             "image": "images/python.jpeg",
#             "is_active": True,
#             "is_home": True,
#             "description": "Çox gözəl bir kurs"
#         },
#         {
#             "id": 3,
#             "title": "JavaScript kursu",
#             "image": "images/javascript.jpeg",
#             "is_active": False,
#             "is_home": True,
#             "description": "Çox gözəl bir kurs"
#         }
#     ]
# }

# # Create your views here.
# def index(request):
#     context = {
#         "blogs": Blog.objects.filter(is_active=True, is_home=True)
#     }
#     return render(request, "templates_myapp/index.html", context)

# def blogs(request):
#     context = {
#         "blogs": Blog.objects.filter(is_active=True)
#     }
#     return render(request, "templates_myapp/blog.html", context)

# def blog_details(request, id):
    
#     blog = Blog.objects.get(id=id)
    
#     return render(request, "templates_myapp/blog-details.html", {
#         "blog": blog              
#     })       


#! 32) Slug ilə Blog Detalının Alınması.   # Bunu edəndə " & 24) " burda yazdığımız bunların hamısını sildik
 



#& 32) Slug ilə Blog Detalının Alınması.

# from django.http.response import HttpResponse

# from django.shortcuts import render

# from myapp.models import Blog

# data = {
#     "blogs": [
#         {
#             "id": 1,
#             "title": "Tam Veb Proqramlaşdırma Kursu",
#             "image": "images/all.jpeg",
#             "is_active": True,
#             "is_home": False,
#             "description": "Çox gözəl bir kurs"
#         },
#         {
#             "id": 2,
#             "title": "Python kursu",
#             "image": "images/python.jpeg",
#             "is_active": True,
#             "is_home": True,
#             "description": "Çox gözəl bir kurs"
#         },
#         {
#             "id": 3,
#             "title": "JavaScript kursu",
#             "image": "images/javascript.jpeg",
#             "is_active": False,
#             "is_home": True,
#             "description": "Çox gözəl bir kurs"
#         }
#     ]
# }

# # Create your views here.
# def index(request):
#     context = {
#         "blogs": Blog.objects.filter(is_active=True, is_home=True)
#     }
#     return render(request, "templates_myapp/index.html", context)

# def blogs(request):
#     context = {
#         "blogs": Blog.objects.filter(is_active=True)
#     }
#     return render(request, "templates_myapp/blog.html", context)

# def blog_details(request, slug):
    
#     blog = Blog.objects.get(slug=slug)
    
#     return render(request, "templates_myapp/blog-details.html", {
#         "blog": blog              
#     })       


#! 35) Dinamik Kateqoriya Menyusu.   # Bunu edəndə " & 32) " burda yazdığımız bunların hamısını deaktiv etdik.




#& 35) Dinamik Kateqoriya Menyusu.

# from django.http.response import HttpResponse

# from django.shortcuts import render

# from myapp.models import Blog

# from myapp.models import Category

# # Create your views here.
# def index(request):
#     context = {
#         "blogs": Blog.objects.filter(is_active=True, is_home=True),
#         "categories": Category.objects.all()
#     }
#     return render(request, "templates_myapp/index.html", context)

# def blogs(request):
#     context = {
#         "blogs": Blog.objects.filter(is_active=True),
#         "categories": Category.objects.all()
#     }
#     return render(request, "templates_myapp/blog.html", context)

# def blog_details(request, slug):
    
#     blog = Blog.objects.get(slug=slug)
    
#     return render(request, "templates_myapp/blog-details.html", {
#         "blog": blog              
#     })   
    
# def blogs_by_category(request, slug):    
#     pass    


#! 37) Kateqoriyaya Görə Blog Filtrləmə.   # Bunu edəndə " & 35) " burda yazdığımız bunların hamısını deaktiv etdik.




#& 37) Kateqoriyaya Görə Blog Filtrləmə.

from django.http.response import HttpResponse

from django.shortcuts import render

from myapp.models import Blog

from myapp.models import Category

# Create your views here.
def index(request):
    context = {
        "blogs": Blog.objects.filter(is_active=True, is_home=True),
        "categories": Category.objects.all()
    }
    return render(request, "templates_myapp/index.html", context)

def blogs(request):
    context = {
        "blogs": Blog.objects.filter(is_active=True),
        "categories": Category.objects.all()
    }
    return render(request, "templates_myapp/blog.html", context)

def blog_details(request, slug):
    
    blog = Blog.objects.get(slug=slug)
    
    return render(request, "templates_myapp/blog-details.html", {
        "blog": blog              
    })   
    
def blogs_by_category(request, slug):    
    context = {
        "blogs": Blog.objects.filter(is_active=True, category__slug=slug),
        "categories": Category.objects.all()
    }
    return render(request, "templates_myapp/blog.html", context)  