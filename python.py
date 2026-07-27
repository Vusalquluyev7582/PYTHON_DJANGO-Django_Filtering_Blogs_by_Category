#*ANCHOR - Kateqoriyaya Görə Blog Filtrləmə


#^ Kateqoriyaya Görə Blog Filtrləmə - edərək Django proyektində kateqoriyaya görə blog filtrləmə funksionallığını necə əlavə etmək olar, onu öyrənəcəyik. Bu, istifadəçilərin blogları kateqoriyalarına görə süzməsinə imkan verəcəkdir.


#& 1) "Kateqoriyaya Görə Blog Filtrləmə"

#? 1) Öncə Django-nu qlobal mühitdə quraşdıraq. 

#^ Öncə Django-nu qlobal mühitdə quraşdıraq. 
#^ 1) Django-nu qlobal mühitdə quraşdırmaq üçün terminalda aşağıdakı əmri daxil edin:
#* pip install Django==6.0.5
#^ Bu əmr, django adlı xarici paketi quracaqdır. Əgər başqa bir paket qurmaq istəyirsinizsə, "django" yerinə həmin paketin adını yazın.
#^ 2) Əgər pip quraşdırılmamışsa, əvvəlcə pip-i quraşdırmalısınız. Bunu etmək üçün aşağıdakı əmri daxil edin:
#* python -m ensurepip --upgrade
#^ 3) Pip quraşdırıldıqdan sonra, yenidən pip install əmrini istifadə edərək xarici paketləri qura bilərsiniz.
#^ 4) Quraşdırılan paketin düzgün işlədiyini yoxlamaq üçün Terminalda aşağıdakı əmri daxil edin:
#* django-admin --version
#^ 5) Versiya məlumatını yoxlamaq üçün aşağıdakı əmri daxil edin:
#* pip --version
#^ 6) Quraşdırılan paketin versiyasını yoxlamaq üçün aşağıdakı əmri daxil edin:
#* pip show django
#^ 7) Quraşdırılan paketi silmək üçün aşağıdakı əmri daxil edin:
#* pip uninstall django
#* y düyməsinə basaraq təsdiqləyin.
#^ 8) Quraşdırılan paketin siyahısını görmək üçün aşağıdakı əmri daxil edin:
#* pip list 


# *******************************


#^ Daha sonra bir Django proyekti yaradaq. 
#^ 1) Django proyektini yaratmaq üçün aşağıdakı addımları izləyə bilərsiniz:
#^ 2) Terminalı açın (Command Prompt, PowerShell, Terminal, və s.).
#^ 3) Terminalda aşağıdakı əmri daxil edin:
#* django-admin
#^ Bu əmr, Django-nun komanda xətti vasitəsini işə salacaqdır. Bu vasitə, Django proyektlərini yaratmaq və idarə etmək üçün istifadə olunur. "django-admin" əmrini daxil etdikdən sonra, terminalda Django-nun komanda xətti vasitəsinin mövcud olduğunu görəcəksiniz. Yəni "[django]", "check", "compilemessages", "createcachetable", "dbshell", "diffsettings", "dumpdata", "flush", "inspectdb", "loaddata", "makemessages", "makemigrations", "migrate", "optimizemigration", "runserver", "sendtestemail", "shell", "showmigrations", "sqlflush", "sqlmigrate", "sqlsequencereset", "squashmigrations", "startapp", "startproject", "test", "testserver" kimi əmrləri görəcəksiniz. Bu, Django-nun komanda xətti vasitəsinin düzgün işlədiyini göstərir. 
#^ 4) İndi Django proyektinizi yaratmağa başlaya bilərsiniz. Onun üçün aşağıdakı əmri daxil edin:
#* django-admin startproject myproject
#^ Bu əmr, "myproject" adlı yeni bir Django proyektini yaradacaqdır. "myproject" yerinə istədiyiniz proyekt adını yaza bilərik. Amma arada boşluq olmamalıdır. Əgər boşluq varsa, əmr düzgün işləməyəcəkdir. Dediyimiz kimi "myproject" adlı bir qovluq yaradılacaqdır. Bu qovluğun içərisində "manage.py" adlı bir fayl və "myproject" adlı bir alt qovluq olacaqdır. "manage.py" faylı, Django proyektini idarə etmək üçün istifadə olunan bir komanda xətti vasitəsidir. "myproject" alt qovluğu isə proyektin əsas konfiqurasiya fayllarını və tətbiqetmələrini saxlayır. Alt qovluq olan "myproject" içərisində "__init__.py", "asgi.py" "settings.py", "urls.py", və "wsgi.py" adlı fayllar olacaqdır. Bu fayllar, proyektin konfiqurasiyası, URL yönləndirməsi və tətbiqetmələrin işlənməsi üçün istifadə olunur. Django proyektini yaratdıqdan sonra, bu faylları redaktə edərək veb tətbiqinizi inkişaf etdirə bilərsiniz. Və əsas faylımız "manage.py" faylıdır. Bu fayl, Django proyektini idarə etmək üçün istifadə olunan bir komanda xətti vasitəsidir. "manage.py" faylını istifadə edərək, Django proyektinizi işlətmək, tətbiqetmələr yaratmaq, məlumat bazası əməliyyatları və digər idarəetmə funksiyalarını yerinə yetirə bilərsiniz. 
#^ 5) "manage.py" faylını terminalda istifadə edərkən aşağıdakı əmrləri daxil edə bilərsiniz:
#* python manage.py
#^ 6) Proyekt yaradıldıqdan sonra, terminalda aşağıdakı əmri daxil edin:
#* cd myproject
#^ Bu əmr, terminalda "myproject" adlı proyekt qovluğuna keçid edəcəkdir. Yəni belə olacaq "C:\Users\Quliyev\Desktop\meselen\myproject>". Əgər qovluqun adı başqadırsa o zaman "myproject" yerinə proyektinizin adını yazın.
#^ 7) Proyekt qovluğuna keçdikdən sonra, terminalda aşağıdakı əmri daxil edin:
#* python manage.py runserver
#^ Bu əmri işlətdikdə yaratdığımız "myproject" adlı qovluqda "db.sqlite3" adlı bir fayl yaradılacaqdır. Bu fayl, Django proyektinizin məlumat bazasıdır. Django, SQLite adlı bir məlumat bazası istifadə edir və bu fayl, məlumat bazasının saxlanması üçün istifadə olunur. "db.sqlite3" faylı, Django proyektinizin məlumat bazasını idarə etmək və məlumatları saxlamaq üçün istifadə olunur. Django proyektinizi inkişaf etdirdikcə, bu faylın içərisində məlumatlar əlavə olunacaq və dəyişikliklər ediləcəkdir. Yəni Django proyektinizi işlətmək üçün "python manage.py runserver" əmrini daxil etdikdə, Django serveri başlayacaq və "db.sqlite3" faylı yaradılacaqdır. Belə yazdıqda, Django proyektiniz işləməyə başlayacaq və terminalda "Starting development server at "http://127.0.0.1:8000/" görünəcəkdir. Bu, Django proyektinizin yerli serverdə işlədiyini göstərir. İndi veb brauzerinizə "http://127.0.0.1:8000/" ünvanını daxil edin və Django proyektinizin ana səhifəsini görəcəksiniz. Bu, Django proyektinizin uğurla yaradıldığını və işlədiyini göstərir. 
#^ İndi proyektinizi inkişaf etdirməyə başlaya bilərsiniz.
#^ 8) Bu "http://127.0.0.1:8000/" ünvanını, brauzerinizdə açdığınız zaman Django proyektinizin ana səhifəsini göstəriləcək. Bu ünvan, Django proyektinizin yerli serverdə işlədiyini göstərir.
#^ 9) Django proyektini dayandırmaq üçün terminalda "Ctrl + C" düymələrini basın. Bu, Django serverini dayandıracaq və terminalda "Quit the server with CONTROL-C." mesajını görəcəksiniz. Django proyektinizi yenidən işlətmək istədiyiniz zaman, yenidən "python manage.py runserver" əmrini daxil edin.
#^ 10) Virtual mühiti yaratmamışdan qabaq Django proyektini dayandıraq. Django proyektini dayandırmaq üçün terminalda "Ctrl + C" düymələrini basın. Bu, Django serverini dayandıracaq və terminalda "Quit the server with CONTROL-C." mesajını görəcəksiniz. İndi virtual mühit yaratmağa başlaya bilərsiniz.


# *******************************


#^ Django proyektini yaratdıqdan sonra, virtual mühit yarada bilərik.
#^ 11) Virtual mühit yaratmaq üçün terminalda aşağıdakı əmri daxil edin:
#* python -m venv my-env
#^ Bu əmri yazdıqda "myproject" qovluğumuzda "my-env" adlı bir qovluq yaradılacaqdır. Bu qovluğun içərisində virtual mühitin faylları və qovluqları yerləşəcəkdir və bu əmri yazdıqda "visual studio code"də aşağıda bir yazı görünəckdir. Bu yazıda "visual studio code" bizə virtual mühitin yaradıldığını və bu virtual mühiti aktivləşdirməyimizi təklif edir. "Yes" düyməsini basaraq virtual mühiti aktivləşdirə bilərsiniz. Virtual mühiti aktivləşdirdikdən sonra, terminalda virtual mühitin adını görəcəksiniz. Məsələn, "(my-env)" kimi bir yazı görünəcəkdir. Bu, virtual mühitin aktiv olduğunu göstərir. Həmçinin "visual studio code"un sol aşağı küncündə, terminalın yanında virtual mühitin adını və versiyasını göstərəcəkdir. Bu, virtual mühitin aktiv olduğunu və istifadə edildiyini göstərir. İndi virtual mühitdə işləməyə başlaya bilərsiniz. Yəni sonda yazdığımız "my-env" virtual mühitin adıdır. İstədiyiniz adı verə bilərsiniz, amma arada boşluq olmamalıdır. Əgər boşluq varsa, əmr düzgün işləməyəcəkdir. Bu əmr, "my-env" adlı bir virtual mühit yaradacaqdır. Virtual mühit yaradıldıqdan sonra, bu mühiti aktivləşdirməlisiniz ki, layihəniz üçün izolyasiya edilmiş bir mühitdə işləyə biləsiniz. Virtual mühiti aktivləşdirmək üçün aşağıdakı əmrləri istifadə edə bilərsiniz:
#^ 12) Quraşdırılmış paketləri və onların versiyalarını görmək üçün terminalda aşağıdakı əmri daxil edin:
#* pip freeze
#^ Bu əmr, quraşdırılmış paketləri və onların versiyalarını göstərəcəkdir. Bu, qovluğumuzun içərisində hansı paketlərin quraşdırıldığını görmək üçün istifadə olunur. Artıq virtual mühitdə işləməyə başlaya bilərsiniz və layihəniz üçün lazım olan paketləri quraşdıra bilərsiniz. Virtual mühit, layihənizin asılılıqlarını və paketlərini digər layihələrdən ayrı tutmanıza imkan verir, bu da layihələrinizin bir-birinə müdaxilə etmədən işləməsini təmin edir.

#& Virtual mühit 

#^ 13) Virtual mühiti aktivləşdirdikdən sonra, ora keçmək üçün terminalda aşağıdakı əmri daxil edin:
#* my-env\Scripts\activate
#^ Bu əmr, "my-env" adlı virtual mühiti aktivləşdirəcəkdir və bu dəfə terminalda olduğumuz yerin qarşısında "(my-env)" yazısı görünəcəkdir. Yəni belə yazılacaqdır: "(my-env) PS D:\Y-Dərslər-2\1) PYTHON\37) Django - Web Proqramlaşdırma\3 - 306) Virtual Environments\myproject>". 
#^ 14) Əgər virtual mühiti deaktivləşdirmək istəsəniz, terminalda aşağıdakı əmri daxil edin:
#* deactivate
#^ 15) İndi isə virtual mühitə Django-nu quraşdıraq. Virtual mühitə Django quraşdırmaq üçün terminalda aşağıdakı əmri daxil edin:
#* pip install Django==6.0.5
#^ Bu əmr, virtual mühitdə django adlı xarici paketi quracaqdır. Əgər başqa bir paket qurmaq istəyirsinizsə, "django" yerinə həmin paketin adını yazın.
#^ 16) Virtual mühitdə quraşdırılmış paketləri və onların versiyalarını görmək üçün terminalda aşağıdakı əmri daxil edin:
#* pip freeze
#^ Bu əmr, virtual mühitdə quraşdırılmış paketləri və onların versiyalarını göstərəcəkdir. Bu, virtual mühitdə hansı paketlərin quraşdırıldığını görmək üçün istifadə olunur və quraşdırılan paket adları siyahısında "Django==6.0.5"də var. Yəni artıq bu virtual mühitimizdə Django-nunda olduğunu bildirir. Artıq virtual mühitdə Django-nu quraşdırdınız və layihəniz üçün lazım olan paketləri quraşdıra bilərsiniz. 

#^ 17) Virtual mühitədə Django-nu quraşdırdıqdan sonra, Django proyektimizi işlədək. Bunun üçün birinci olaraq virtual mühitdən ana qovluğa keçək. Terminalda aşağıdakı əmri daxil edin:
#* cd ..
#^ Bu əmr, terminalda bir səviyyə yuxarı çıxacaqdır və "myproject" adlı qovluğa keçəcəkdir. İndi terminalda olduğumuz yerin qarşısında "(my-env) PS D:\Y-Dərslər-2\1) PYTHON\37) Django - Web Proqramlaşdırma\3 - 306) Virtual Environments>" yazısı görünəcəkdir. 
#^ 18) Daha sonra biz "myproject" adlı qovluğa keçid etməliyik. Bunun üçün terminalda aşağıdakı əmri daxil edin:
#* cd myproject
#^ Bu əmr, terminalda "myproject" adlı qovluğa keçid edəcəkdir. İndi terminalda olduğumuz yerin qarşısında "(my-env) PS D:\Y-Dərslər-2\1) PYTHON\37) Django - Web Proqramlaşdırma\3 - 306) Virtual Environments\myproject>" yazısı görünəcəkdir. 
#^ 19) İndi virtual mühitdə Django proyektinizi işlətməyə başlaya bilərsiniz. Bunun üçün terminalda aşağıdakı əmri daxil edin:    
#* python manage.py runserver
#^ Belə yazdıqda, Django proyektiniz işləməyə başlayacaq və terminalda "Starting development server at "http://127.0.0.1:8000/" görünəcəkdir. Bu, Django proyektinizin yerli serverdə işlədiyini göstərir. İndi veb brauzerinizə "http://127.0.0.1:8000/" ünvanını daxil edin və Django proyektinizin ana səhifəsini görəcəksiniz. Bu, Django proyektinizin uğurla yaradıldığını və işlədiyini göstərir. İndi proyektinizi inkişaf etdirməyə başlaya bilərsiniz.
#^ 20) Bu "http://127.0.0.1:8000/" ünvanını, brauzerinizdə açdığınız zaman Django proyektinizin ana səhifəsini göstəriləcək. Bu ünvan, Django proyektinizin yerli serverdə işlədiyini göstərir.


# *******************************


#^ 21) Django proyektini dayandırmaq üçün terminalda "Ctrl + C" düymələrini basın. Bu, Django serverini dayandıracaq və terminalda "Quit the server with CONTROL-C." mesajını görəcəksiniz. Django proyektinizi yenidən işlətmək istədiyiniz zaman, yenidən "python manage.py runserver" əmrini daxil edin.
#^ 22) Virtual mühiti yaratmamışdan qabaq Django proyektini dayandıraq. Django proyektini dayandırmaq üçün terminalda "Ctrl + C" düymələrini basın. Bu, Django serverini dayandıracaq və terminalda "Quit the server with CONTROL-C." mesajını görəcəksiniz. İndi virtual mühit yaratmağa başlaya bilərsiniz.
#^ Django tətbiqlərini yaratdığımız qovluğun içində yəni "myproject" adlı qovluğun içində yaratmalıyıq. Django tətbiqləri yaratmaq üçün terminalda aşağıdakı əmri daxil edin:
#^ 23) Onun üçün biz "myproject" adlı qovluğa keçid etməliyik. Hazırda elə "myproject" qovluğundayıq. Əgər ana qovluqda olsaydıq, terminalda aşağıdakı əmri daxil edərək "myproject" adlı qovluğa keçid edə bilərdik:
#* cd myproject
#^ 24) İndi Django tətbiqini yaratmaq üçün terminalda aşağıdakı əmri daxil edin:
#* python manage.py startapp myapp
#^ Bu əmr, "myapp" adlı yeni bir Django tətbiqini yaradacaqdır. "myapp" yerinə istədiyiniz tətbiq adını yaza bilərsiniz, amma arada boşluq olmamalıdır. Əgər boşluq varsa, əmr düzgün işləməyəcəkdir. Bu əmr işlədikdə, "myproject" adlı qovluğun içərisində "myapp" adlı yeni bir qovluq yaradılacaqdır. Bu qovluğun içərisində "__init__.py", "admin.py", "apps.py", "models.py", "tests.py", və "views.py" adlı fayllar olacaqdır. Bu fayllar, Django tətbiqinizin müxtəlif funksiyalarını idarə etmək üçün istifadə olunur. Məsələn, "models.py" faylı məlumat bazası modellərini yaratmaq üçün istifadə olunur, "views.py" faylı isə veb səhifələrini və tətbiqin görünüşünü idarə etmək üçün istifadə olunur. Django tətbiqini yaratdıqdan sonra, bu faylları redaktə edərək tətbiqinizi inkişaf etdirə bilərsiniz.


# *******************************


#^ Daha sonra "Pillow" kitabxanasını quraşdıraq. 
#^ 1) "Pillow" kitabxanasını quraşdırmaq üçün terminalda aşağıdakı əmri daxil edin:
#* python -m pip install Pillow
#^ Bu əmr, Pillow adlı xarici paketi quracaqdır. Pillow, Python Imaging Library (PIL) kitabxanasının bir çatallanmasıdır və şəkil işləmə funksionallığını təmin edir. Django proyektinizdə şəkil yükləmə və işləmə funksiyalarını istifadə etmək üçün Pillow kitabxanasını quraşdırmanız vacibdir. Pillow kitabxanasını quraşdırdıqdan sonra, Django proyektinizdə şəkil yükləmə və işləmə funksiyalarını istifadə edə bilərsiniz.
#^ 2) Əgər pip quraşdırılmamışsa, əvvəlcə pip-i quraşdırmalısınız. Bunu etmək üçün aşağıdakı əmri daxil edin:
#* python -m ensurepip --upgrade
#^ 3) Pip quraşdırıldıqdan sonra, yenidən pip install əmrini istifadə edərək xarici paketləri qura bilərsiniz.
#^ 4) Quraşdırılan paketin düzgün işlədiyini yoxlamaq üçün Terminalda aşağıdakı əmri daxil edin:
#* python -m PIL --version
#^ 5) Versiya məlumatını yoxlamaq üçün aşağıdakı əmri daxil edin:
#* pip --version
#^ 6) Quraşdırılan paketin versiyasını yoxlamaq üçün aşağıdakı əmri daxil edin:
#* pip show Pillow
#^ 7) Quraşdırılan paketi silmək üçün aşağıdakı əmri daxil edin:
#* pip uninstall Pillow
#* y düyməsinə basaraq təsdiqləyin.
#^ 8) Quraşdırılan paketin siyahısını görmək üçün aşağıdakı əmri daxil edin:
#* pip list 


#? 25) Bunları yazdıqdan sonra "myproject" adlı əsas qovluğun içərisində "myproject" qovluğunda yerləşən "settings.py" faylını açırıq və onun "INSTALLED_APPS" adlı siyahısına (adətən 33-cü sətrə düşür bu yer) "myapp" adlı tətbiqimizi əlavə edirik. Yəni "INSTALLED_APPS" siyahısında 'django.contrib.admin','django.contrib.auth','django.contrib.contenttypes','django.contrib.sessions','django.contrib.messages','django.contrib.staticfiles', kimi yazılar var. Bu yazıların altına yaxud ilk sətrinə 'myapp', yazırıq. Biz ilk sətirə yazacayıq.
#? Yəni belə olacaqdır: INSTALLED_APPS = ['myapp', 'django.contrib.admin','django.contrib.auth','django.contrib.contenttypes','django.contrib.sessions','django.contrib.messages','django.contrib.staticfiles',] Bu, "myapp" adlı tətbiqin "INSTALLED_APPS" siyahısına əlavə edildiyini göstərir. Bu, Django proyektinizin "myapp" adlı tətbiqi tanımasını və onunla əlaqəli funksionallığı istifadə etməsini təmin edir. İndi "myapp" adlı tətbiqinizin fayllarını redaktə edərək tətbiqinizi inkişaf etdirə bilərsiniz. Məsələn, "models.py" faylında məlumat bazası modelləri yarada bilərsiniz, "views.py" faylında isə veb səhifələrini və tətbiqin görünüşünü idarə edə bilərsiniz. 
#? Və az öncə yaratdığımız "myapp" adlı qovluğunun içərisində olan "apps.py" adlı faylı açdıqda, onun içərisində "from django.apps import AppConfig: name = 'myapp'" yazıldığını görəcəksiniz. Yəni "name" hissəsinə yaratdığımız qovluğun adı yazılmışdır. Bu, "myapp" adlı tətbiqin konfiqurasiya faylıdır və bu fayl, Django proyektinizin "myapp" adlı tətbiqini tanımasını və onunla əlaqəli funksionallığı istifadə etməsini təmin edir. "apps.py" faylında "MyappConfig" adlı bir sinif yaradılır və bu sinif, "AppConfig" sinifindən miras alınır. "name" atributu isə tətbiqin adını göstərir. İndi "myapp" adlı tətbiqinizin fayllarını redaktə edərək tətbiqinizi inkişaf etdirə bilərsiniz. Django tətbiqini yaratdıqdan sonra, onu "INSTALLED_APPS" siyahısına əlavə etmək, tətbiqinizi proyektinizdə istifadə etməyə başlamaq üçün vacib bir addımdır. 


# *******************************


#& 1) Öncə sadə bir görüntü (view) yaradaq. Yəni "http://127.0.0.1:8000/" ünvanına daxil olduqda "index.html" adlı bir səhifə göstərmək istəyirik. 

#? 1) Onun üçün yaratdığımız "myapp" adlı qovluğun içərisində "urls.py" adlı bir fayl yaradırıq.

#? 2) "urls.py" adlı faylın içərisində aşağıdakı kodu yazırıq:
# from django.urls import path

# from . import views

# # http://127.0.0.1:8000/ => index.html
# # http://127.0.0.1:8000/index => index.html

# urlpatterns = [
#     path('', views.index, name='home page'),
# ]

#? 3) Daha sonra "myapp" adlı qovluğun içərisində "views.py" adlı fayla daxil olub aşağıdakı kodu yazırıq:
# from django.shortcuts import render # Bu sətr zatən var idi. Biz yazmadıq bunu.

# from django.http import HttpResponse

# # Create your views here.
# def index(request):
#     return HttpResponse("home page")




#& 2) İndi isə əsas səhifə daxil olmaq üçün 2-ci seçimi yaradırıq. Yəni "# http://127.0.0.1:8000/index" ünvanına daxil olduqda da "index.html" adlı bir səhifə göstərmək istəyirik.

#? 1) "urls.py" adlı faylın içərisində aşağıdakı kodu yazırıq:
# from django.urls import path

# from . import views

# # http://127.0.0.1:8000/index => index.html or home page

# urlpatterns = [
#     path('', views.index, name='home page'),
#     path('index', views.index, name='home page'),
# ]

#? 2) Bu dəfə isə "views.py" adlı faylına heçnə yazmağa ehtiyac yoxdur. Çünki biz artıq "index" adlı bir görünüş yaratmışdıq və bu görünüş, həm "http://127.0.0.1:8000/" həm də "http://127.0.0.1:8000/index" URL-lərinə daxil olduqda göstəriləcəkdir. Yəni "views.py" adlı faylın içərisində yenə də aşağıdakı kod olacaqdır:
# from django.shortcuts import render # Bu sətr zatən var idi. Biz yazmadıq bunu.

# from django.http import HttpResponse

# # Create your views here.
# def index(request):
#     return HttpResponse("home page")




#& 3) "Blogs" adlı bir səhifə daxil olmaq üçün 3-cü seçimi yaradırıq. Yəni "http://127.0.0.1:8000/blogs" ünvanına daxil olduqda "blog.html" adlı bir səhifə göstərmək istəyirik.

#? 1) "urls.py" adlı faylın içərisində aşağıdakı kodu yazırıq:
# from django.urls import path

# from . import views

# # http://127.0.0.1:8000/blogs => blogs

# urlpatterns = [
#     path('', views.index, name='home page'),
#     path('index', views.index, name='home page'),
#     path('blogs', views.blogs, name='blogs'),
# ]

#? 2) Daha sonra "myapp" adlı qovluğun içərisində "views.py" adlı fayla daxil olub aşağıdakı kodu yazırıq:
# from django.shortcuts import render # Bu sətr zatən var idi. Biz yazmadıq bunu.

# from django.http import HttpResponse

# # Create your views here.
# def index(request):
#     return HttpResponse("home page")

# def blogs(request):
#     return HttpResponse("blogs")




#& 4) "Blogs details" adlı bir səhifə daxil olmaq üçün 4-cü seçimi yaradırıq. Məsələn "http://127.0.0.1:8000/blogs/1" ünvanına daxil olduqda "blogs details.html" adlı bir səhifə göstərmək istəyirik. Yaxud "http://127.0.0.1:8000/blogs/5" ünvanına daxil olduqda da "blogs details.html" adlı bir səhifə göstərmək istəyirik. Yəni "blogs/1", "blogs/5" və s. kimi URL-lərə daxil olduqda eyni görünüşün göstəriləcəyini təmin etmək istəyirik.

#? 1) "urls.py" adlı faylın içərisində aşağıdakı kodu yazırıq:
# from django.urls import path

# from . import views

# # http://127.0.0.1:8000/blog/1 => blogs
# # http://127.0.0.1:8000/blogs/1 => blog-details
# # http://127.0.0.1:8000/blogs/5 => blog-details

# urlpatterns = [
#     path('', views.index, name='home page'),
#     path('index', views.index, name='home page'),
#     path('blogs', views.blogs, name='blogs'),
#     path('blogs/<int:id>', views.blog_details),
# ]

#? 2) Daha sonra "myapp" adlı qovluğun içərisində "views.py" adlı fayla daxil olub aşağıdakı kodu yazırıq:
# from django.shortcuts import render # Bu sətr zatən var idi. Biz yazmadıq bunu.

# from django.http import HttpResponse

# # Create your views here.
# def index(request):
#     return HttpResponse("home page")

# def blogs(request):
#     return HttpResponse("blogs")

# def blog_details(request, id):
#     return HttpResponse("blog details " + str(id))




#& 5) Bunları yazdıqdan sonra xəta verməsin düzgün işləsin deyə "myproject" adlı əsas qovluğun içərisində "myproject" qovluğunda yerləşən "urls.py" adlı fayla daxil olub aşağıdakı kodu yazırıq:

#? 1) Bu dəfə isə yaratdığımız "urls.py" faylına heçnə yazmağa ehtiyac yoxdur. Çünki biz artıq "index", "blogs", və "blog_details" adlı görünüşlər yaratmışıq.

#? 2) Bu dəfə isə əvvəlcədən olan "views.py" adlı faylına heçnə yazmağa ehtiyac yoxdur. Çünki biz artıq "index", "blogs", və "blog_details" adlı görünüşlər yaratmışıq.

#? 3) "myproject" adlı əsas qovluğun içərisində "myproject" qovluğunda yerləşən "urls.py" adlı faylın içərisində aşağıdakı kodu yazırıq:

# from django.urls import path, include

# urlpatterns = [
#     path('admin/', admin.site.urls), # Bu sətr zatən var idi. Biz yazmadıq bunu.
    
#     path('', include('myapp.urls')),
# ]

#* Bunların hamısın belə yazdıqdan sonra, "http://127.0.0.1:8000/" və "http://127.0.0.1:8000/index" ünvanına daxil olduqda "home page" adlı bir səhifə göstəriləcəkdir. "http://127.0.0.1:8000/blogs" ünvanına daxil olduqda "blogs" adlı bir səhifə göstəriləcəkdir. "http://127.0.0.1:8000/blogs/1" və "http://127.0.0.1:8000/blogs/5" və s. ünvanlarına daxil olduqda isə "blog details 1" və "blog details 5" və s. adlı səhifələr göstəriləcəkdir. Yəni "blogs/1", "blogs/5" və s. kimi URL-lərə daxil olduqda eyni görünüşün göstəriləcəyini təmin etmiş oluruq. Bu, Django proyektinizin URL-lərini və görüntülərini (views) düzgün şəkildə qurduğunuzu göstərir. 




#& 6) Əlavə olaraq bunların hamısının qabağına "user" sözünü əlavə edə bilərik. Yəni "http://127.0.0.1:8000/user/" ünvanına daxil olduqda "home page" adlı bir səhifə göstəriləcəkdir. "http://127.0.0.1:8000/user/index" ünvanına daxil olduqda "home page" adlı bir səhifə göstəriləcəkdir. "http://127.0.0.1:8000/user/blogs" ünvanına daxil olduqda "blogs" adlı bir səhifə göstəriləcəkdir. "http://127.0.0.1:8000/user/blog/1" və "http://127.0.0.1:8000/user/blog/5" və s. ünvanlarına daxil olduqda isə "blog details 1" və "blog details 5" və s. adlı səhifələr göstəriləcəkdir. Yəni "user/blogs/1", "user/blogs/5" və s. kimi URL-lərə daxil olduqda eyni görünüşün göstəriləcəyini təmin etmiş oluruq. Bunun üçün "myapp" adlı qovluğun içərisində "urls.py" adlı faylın içərisində aşağıdakı kodu yazırıq:
# # http://127.0.0.1:8000/user => index.html
# # http://127.0.0.1:8000/user/index => index.html
# # http://127.0.0.1:8000/user/blogs => blogs
# # http://127.0.0.1:8000/user/blogs/1 => blog-details
# # http://127.0.0.1:8000/user/blogs/5 => blog-details

#? 1) Bu dəfə isə yaratdığımız "urls.py" faylına heçnə yazmağa ehtiyac yoxdur. Çünki biz artıq "index", "blogs", və "blog_details" adlı görünüşlər yaratmışıq.

#? 2) Bu dəfə isə əvvəlcədən olan "views.py" adlı faylına heçnə yazmağa ehtiyac yoxdur. Çünki biz artıq "index", "blogs", və "blog_details" adlı görünüşlər yaratmışıq.

#? 3) "myproject" adlı əsas qovluğun içərisində "myproject" qovluğunda yerləşən "urls.py" adlı faylın içərisində aşağıdakı kodu yazırıq:

# from django.urls import path, include

# urlpatterns = [
#     path('admin/', admin.site.urls), # Bu sətr zatən var idi. Biz yazmadıq bunu.
    
#     path('user/', include('myapp.urls')),
# ]

#* Bunların hamısın belə yazdıqdan sonra, "http://127.0.0.1:8000/user" və "http://127.0.0.1:8000/user/index" ünvanına daxil olduqda "home page" adlı bir səhifə göstəriləcəkdir. "http://127.0.0.1:8000/user/blogs" ünvanına daxil olduqda "blogs" adlı bir səhifə göstəriləcəkdir. "http://127.0.0.1:8000/user/blogs/1" və "http://127.0.0.1:8000/user/blogs/5" və s. ünvanlarına daxil olduqda isə "blog details 1" və "blog details 5" və s. adlı səhifələr göstəriləcəkdir. Yəni "blogs/1", "blogs/5" və s. kimi URL-lərə daxil olduqda eyni görünüşün göstəriləcəyini təmin etmiş oluruq. Bu, Django proyektinizin URL-lərini və görüntülərini (views) düzgün şəkildə qurduğunuzu göstərir. 


# *******************************


#& 7) Öncə yaratdığımız ana qovluq olan "myproject" adlı qovluğun içərisində "myapp" adlı qovluğun içərisində "templates" adlı bir qovluq yaratmalıyıq.

#? 1) "myapp" adlı qovluğun içərisində "templates" adlı bir qovluq yaradırıq.

#? 2) "templates" adlı bir qovluğun içərisində "index.html" adlı bir fayl yaradırıq.

#? 3) "index.html" adlı faylın içərisini "!" deyərək doldururuq.

#? 4) "index.html" adlı faylın içərisində şablonu doldurduqdan sonra aşağıdakı kodu yazırıq:

# <h1>HomePage</h1>

#? 5) Daha sonra "myapp" adlı qovluğun içərisində "views.py" adlı fayla daxil olub aşağıdakı kodu yazırıq:

# from django.http import HttpResponse

# from django.shortcuts import render # Bu sətr bu dəfə biz yazdıq. Çünki biz artıq "index.html" adlı bir fayl yaratmışıq və bu faylı göstərmək üçün "render" funksiyasını istifadə edəcəyik.

# # Create your views here.
# def index(request):
#     return render(request, "index.html")

# def blogs(request):
#     return HttpResponse("blogs")

# def blog_details(request, id):
#     return HttpResponse("blog details " + str(id))

#* Bunların hamısın belə yazdıqdan sonra, ""http://127.0.0.1:8000/user" və "http://127.0.0.1:8000/user/index" ünvanına daxil olduqda "index.html" adlı bir səhifə göstəriləcəkdir. Yəni bizə görünən yazı artıq "home page" deyil, "index.html"dakı "HomePage" olacaqdır. Bu, Django proyektinizin URL-lərini və görüntülərini (views) düzgün şəkildə qurduğunuzu və "index.html" adlı faylın içərisindəki şablonu düzgün şəkildə göstərdiyinizi göstərir.




#& 8) Ancaq burada önəmli olan odur ki, "index.html" fərqli bir tətbiqin (app) daxilində də ola bilər və "settings.py"dakı "'APP_DIRS': True," ayarına görə, biz sistemə bütün tətbiqlərin daxilindəki templates qovluqlarını axtarmağı əmr etmiş oluruq. Buna görə də, məsələn, "B" tətbiqinin daxilində də "index.html" səhifəsi olmuş olsaydı, bu halda bizim əsas tətbiqimizdən önə daxil olub həmin tətbiqin "index.html" səhifəsini qarşımıza çıxara bilərdi. Bunun fərqini qoymaq (və qarışıqlığın qarşısını almaq) üçün isə "templates" qovluğunun daxilinə keçib, aidiyyatı tətbiqin adını da qovluq olaraq əlavə edək. Yəni "myapp" adlı qovluğun içərisində "templates" adlı bir qovluq var idi. Bu qovluğun içərisində isə "index.html" adlı bir fayl var idi. İndi isə "templates" adlı qovluğun içərisində "templates_myapp" adlı bir qovluq yaradırıq və "index.html" adlı faylı bu yeni yaradılan "myapp" adlı qovluğun içərisinə köçürürük. Yəni belə olacaqdır: "myproject/myapp/templates/templates_myapp/index.html". Həmçinin həmin "templates_myapp" adlı qovluğun içərisində "blog.html" və "blog-details.html" adlı bir fayl yaradırıq. Yəni gedişat aşağıdakı kimi olacaqdır:

#? 1) "myapp" adlı qovluğun içərisində olan "templates" adlı qovluğun içərisində "templates_myapp" yaradırıq.

#? 2) "index.html" adlı faylı "templates_myapp" adlı qovluğun içərisinə köçürürük.

#? 3) "templates_myapp" adlı qovluğun içərisində "blog.html" adlı bir fayl yaradırıq.

#? 4) "blog.html" adlı faylın içərisini "!" deyərək doldururuq.

#? 5) "blog.html" adlı faylın içərisində şablonu doldurduqdan sonra aşağıdakı kodu yazırıq:

# <h1>Blogs</h1>

#? 6) "templates_myapp" adlı qovluğun içərisində "blog-details.html" adlı bir fayl yaradırıq.

#? 7) "blog-details.html" adlı faylın içərisini "!" deyərək doldururuq.

#? 8) "blog-details.html" adlı faylın içərisində şablonu doldurduqdan sonra aşağıdakı kodu yazırıq:

# <h1>Blogs Details {{ id }}</h1>

#? 9) Daha sonra "myapp" adlı qovluğun içərisində "views.py" adlı fayla daxil olub aşağıdakı kodu yazırıq:

# from django.http import HttpResponse

# from django.shortcuts import render

# # Create your views here.
# def index(request):
#     return render(request, "templates_myapp/index.html")

# def blogs(request):
#     return render(request, "templates_myapp/blog.html")

# def blog_details(request, id):
#     return render(request, "templates_myapp/blog-details.html", {"id": id})

#* Bunların hamısın belə yazdıqdan sonra, "http://127.0.0.1:8000/user" və "http://127.0.0.1:8000/user/index" ünvanına daxil olduqda "index.html" adlı bir səhifə göstəriləcəkdir. Yəni bizə görünən yazı artıq "home page" deyil, "index.html"dakı "HomePage" olacaqdır. "http://127.0.0.1:8000/user/blogs" ünvanına daxil olduqda "blog.html" adlı bir səhifə göstəriləcəkdir. Yəni bizə görünən yazı artıq "blogs" deyil, "blog.html"dakı "Blogs" olacaqdır. "http://127.0.0.1:8000/user/blogs/1" və "http://127.0.0.1:8000/user/blogs/5" və s. ünvanlarına daxil olduqda isə "blog-details.html" adlı bir səhifə göstəriləcəkdir. Yəni bizə görünən yazı artıq "blog details 1" və "blog details 5" və s. deyil, "blog-details.html"dakı "Blogs Details 1" və "Blogs Details 5" və s. olacaqdır. Bu, Django proyektinizin URL-lərini və görüntülərini (views) düzgün şəkildə qurduğunuzu və "index.html", "blog.html", və "blog-details.html" adlı faylların içərisindəki şablonları düzgün şəkildə göstərdiyinizi göstərir.


#^ Bu qovluq mütləq "templates" adlanmalıdır. Çünki ana qovluq olan "myproject" adlı qovluğun içərisində olan "myproject" adlı qovluqda yerləşən "settings.py" adlı faylın içərisində "TEMPLATES" adlı bir siyahı var. Bu siyahının içərisində "DIRS" adlı bir açar var. Bu açarın dəyəri isə boş bir siyahıdır. Yəni belə yazılmışdır: TEMPLATES = [ { 'BACKEND': 'django.template.backends.django.DjangoTemplates', 'DIRS': [], 'APP_DIRS': True, 'OPTIONS': { 'context_processors': [ 'django.template.context_processors.debug', 'django.template.context_processors.request', 'django.contrib.auth.context_processors.auth', 'django.contrib.messages.context_processors.messages', ], }, }, ]. Burda "'APP_DIRS': True," hissəsi var. Bu hissə, Django-nun tətbiqetmələrinizin içərisində "templates" adlı qovluqları axtarmasını təmin edir. Yəni Django, tətbiqetmələrinizin içərisində "templates" adlı qovluqları axtaracaq və bu qovluqların içərisindəki HTML fayllarını istifadə edəcəkdir. Bu səbəbdən, "myapp" adlı qovluğun içərisində "templates" adlı bir qovluq yaratmalısınız və bu qovluğun içərisində HTML fayllarınızı yerləşdirməlisiniz. Beləliklə, Django proyektinizin görünüşünü və tərtibatını idarə etmək üçün templates konseptini düzgün şəkildə istifadə etmiş olacaqsınız.


# *******************************


#& 9) Öncə yaratdığımız ana qovluq olan "myproject" adlı qovluğun içərisində "templates" adlı bir qovluq yaratmalıyıq.

#? 1) "myproject" adlı qovluğun içərisində "templates" adlı bir qovluq yaradırıq.

#? 2) Sonra "myproject" adlı əsas qovluğun içərisində "myproject" qovluğunda yerləşən "settings.py" faylını açırıq.

#? 3) "settings.py" adlı faylın içərisində "TEMPLATES" adlı bir siyahı var. Bu siyahının içərisində "DIRS" adlı bir açar var. Bu açarın dəyəri isə boş bir siyahıdır. Yəni belə yazılmışdır: TEMPLATES = [ { 'BACKEND': 'django.template.backends.django.DjangoTemplates', 'DIRS': [], 'APP_DIRS': True, 'OPTIONS': { 'context_processors': [ 'django.template.context_processors.debug', 'django.template.context_processors.request', 'django.contrib.auth.context_processors.auth', 'django.contrib.messages.context_processors.messages', ], }, }, ]. Burda "'DIRS': []," hissəsi var. Bu hissə, Django-nun templates qovluğunun yerini göstərmək üçün istifadə olunur. Yəni Django, templates qovluğunun yerini bu hissədə göstərilən yerdən axtaracaqdır. Bu səbəbdən, "DIRS" adlı açarın dəyərini aşağıdakı kimi dəyişdiririk: TEMPLATES = [ { 'BACKEND': 'django.template.backends.django.DjangoTemplates', 'DIRS': [BASE_DIR / "templates"], 'APP_DIRS': True, 'OPTIONS': { 'context_processors': [ 'django.template.context_processors.debug', 'django.template.context_processors.request', 'django.contrib.auth.context_processors.auth', 'django.contrib.messages.context_processors.messages', ], }, }, ]. Burda "BASE_DIR / "templates"" hissəsi var. Bu hissə, Django-nun templates qovluğunun yerini göstərir. Yəni Django, templates qovluğunu "myproject/templates" yolunda axtaracaqdır. Bu səbəbdən, "myproject" adlı əsas qovluğun içərisində "templates" adlı bir qovluq yaratmalısınız və bu qovluğun içərisində HTML fayllarınızı yerləşdirməlisiniz. Beləliklə, Django proyektinizin görünüşünü və tərtibatını idarə etmək üçün templates konseptini düzgün şəkildə istifadə etmiş olacaqsınız.

#? 4) "myproject" adlı qovluğun içərisində "templates" adlı qovluğun içərisində "base.html" adlı bir fayl yaradırıq.

#? 4) "base.html" adlı faylın içərisini "!" deyərək doldururuq.

#? 5) "base.html" adlı faylın içərisində şablonu doldurduqdan sonra aşağıdakı kodu yazırıq:

# <!DOCTYPE html>
# <html lang="en">

# <head>
#     <meta charset="UTF-8">
#     <meta name="viewport" content="width=device-width, initial-scale=1.0">
#     <title>{% block title %} {%endblock%} | MyProject</title>
# </head>

# <body>

# <ul>
#     <li><a href="">Homepage</a></li>
#     <li><a href="">Blogs</a></li>
# </ul>

# {% block content %} {% endblock %}

# </body>

# </html>

#? 1) " <title>{% block title %} {%endblock%} | MyProject</title> " - Burda neylədik? "base.html" adlı faylın içərisində şablonu doldurduqdan sonra yuxarıdakı kodu yazdıq. Bu kod, HTML-də veb səhifənin başlığını təyin etmək üçün istifadə olunur. "{% block title %} {%endblock%}" hissəsi Django-nun şablon blokları mexanizmini istifadə edərək, "title" adlı bir blok təyin edir. Bu o deməkdir ki, genişləndirilmiş şablonlarda (məsələn, "index.html") bu blokun içərisində müəyyən edilmiş məzmun göstəriləcəkdir. "| MyProject" hissəsi isə başlığın sonunda "MyProject" yazısını əlavə edir, bu da veb saytın adını göstərmək üçün istifadə olunur.

#? 2) " <ul> <li><a href="">Homepage</a></li> <li><a href="">Blogs</a></li> </ul> " - Burda neylədik? "index.html" adlı faylın içərisində şablonu doldurduqdan sonra yuxarıdakı kodu yazdıq. Bu kod, HTML-də sırasız siyahı (unordered list) yaratmaq üçün istifadə olunur. "<ul>" elementi sırasız siyahının başlanğıcını göstərir, "<li>" elementləri isə siyahı maddelerini təmsil edir. Hər bir "<li>" elementi içərisində bir "<a>" elementi var, bu da hiperlink (hyperlink) yaratmaq üçün istifadə olunur. Hiperlinkin "href" atributu boş buraxılmışdır, bu da o deməkdir ki, bu linklər hələ müəyyən bir URL-ə yönləndirilməyib. Bu kod, veb səhifənin naviqasiyasını təmin etmək üçün istifadə olunur və istifadəçilərə "Homepage" və "Blogs" səhifələrinə keçid imkanı verir.
    
#? 3) " {% block content %} {% endblock %} " - Burda neylədik? "index.html" adlı faylın içərisində şablonu doldurduqdan sonra yuxarıdakı kodu yazdıq. Bu kod, Django-nun şablon blokları mexanizmini istifadə edərək, "content" adlı bir blok təyin edir. Bu o deməkdir ki, "base.html" faylında "content" adlı bir blok varsa, bu blokun içərisində "index.html" və ya digər genişləndirilmiş şablonlarda müəyyən edilmiş məzmun göstəriləcəkdir. Bu blok, əsas şablonda ümumi strukturu təmin etmək və genişləndirilmiş şablonlarda fərqli məzmun əlavə etmək üçün istifadə olunur. 

#! "base.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 6) Daha sonra "myproject" adlı əsas qovluğun içərisində olan "myapp" adlı qovluğun içərisində "templates" adlı bir qovluq var idi. Bu qovluğun içərisində "templates_myapp" adlı bir qovluq var idi. Bu qovluğun içərisində isə "index.html", "blog.html", və "blog-details.html" adlı fayllar var idi. Bu yazılışda biz bütün faylların içərisindəkiləri silməliyik. Ancaq mən silməyəcəm hamısını deaktiv edəcəm. İndi isə bu faylların içərisindəki kodu aşağıdakı kimi dəyişdiririk: Öncə "index.html" adlı faylın içərisindəki kodu aşağıdakı kimi dəyişdiririk:

# {extends "base.html" %}

# {% block title %} Homepage {% endblock %}

# {% block content %} <h1>Homepage</h1> {% endblock %}

#? 1) " {% extends "base.html" %} " - Burda neylədik? "index.html" adlı faylın içərisində şablonu doldurduqdan sonra yuxarıdakı kodu yazdıq. Bu kod, Django-nun şablon genişləndirmə mexanizmini istifadə edərək, "base.html" adlı əsas şablonu genişləndirir. Bu o deməkdir ki, "index.html" faylı "base.html" faylında müəyyən edilmiş ümumi strukturu və dizaynı miras alır və yalnız özünə məxsus məzmunu əlavə edir.

#? 2) " {% block title %} Homepage {% endblock %} " - Burda neylədik? "index.html" adlı faylın içərisində şablonu doldurduqdan sonra yuxarıdakı kodu yazdıq. Bu kod, Django-nun şablon blokları mexanizmini istifadə edərək, "title" adlı bir blok təyin edir və bu blokun içərisində "Homepage" yazısını yerləşdirir. Bu o deməkdir ki, "base.html" faylında "title" adlı bir blok varsa, bu blokun içərisində "Homepage" yazısı göstəriləcəkdir.

#? 3) " {% block content %} <h1>Homepage</h1> {% endblock %} " - Burda neylədik? "index.html" adlı faylın içərisində şablonu doldurduqdan sonra yuxarıdakı kodu yazdıq. Bu kod, Django-nun şablon blokları mexanizmini istifadə edərək, "content" adlı bir blok təyin edir və bu blokun içərisində "<h1>Homepage</h1>" HTML elementini yerləşdirir. Bu o deməkdir ki, "base.html" faylında "content" adlı bir blok varsa, bu blokun içərisində "<h1>Homepage</h1>" elementi göstəriləcəkdir.

#! "index.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 7) Daha sonra "myproject" adlı əsas qovluğun içərisində olan "myapp" adlı qovluğun içərisində "templates" adlı bir qovluq var idi. Bu qovluğun içərisində "templates_myapp" adlı bir qovluq var idi. Bu qovluğun içərisində isə "index.html", "blog.html", və "blog-details.html" adlı fayllar var idi. Bu yazılışda biz bütün faylların içərisindəkiləri silməliyik. Ancaq mən silməyəcəm hamısını deaktiv edəcəm. İndi isə bu faylların içərisindəki kodu aşağıdakı kimi dəyişdiririk: İndi isə "blog.html" adlı faylın içərisindəki kodu aşağıdakı kimi dəyişdiririk:

# {extends "base.html" %}

# {% block title %} Blogs {% endblock %}

# {% block content %} <h1>Blogs</h1> {% endblock %}

#? 1) " {% extends "base.html" %} " - Burda neylədik? "index.html" adlı faylın içərisində şablonu doldurduqdan sonra yuxarıdakı kodu yazdıq. Bu kod, Django-nun şablon genişləndirmə mexanizmini istifadə edərək, "base.html" adlı əsas şablonu genişləndirir. Bu o deməkdir ki, "index.html" faylı "base.html" faylında müəyyən edilmiş ümumi strukturu və dizaynı miras alır və yalnız özünə məxsus məzmunu əlavə edir.

#? 2) " {% block title %} Blogs {% endblock %} " - Burda neylədik? "index.html" adlı faylın içərisində şablonu doldurduqdan sonra yuxarıdakı kodu yazdıq. Bu kod, Django-nun şablon blokları mexanizmini istifadə edərək, "title" adlı bir blok təyin edir və bu blokun içərisində "Blogs" yazısını yerləşdirir. Bu o deməkdir ki, "base.html" faylında "title" adlı bir blok varsa, bu blokun içərisində "Blogs" yazısı göstəriləcəkdir.

#? 3) " {% block content %} <h1>Blogs</h1> {% endblock %} " - Burda neylədik? "index.html" adlı faylın içərisində şablonu doldurduqdan sonra yuxarıdakı kodu yazdıq. Bu kod, Django-nun şablon blokları mexanizmini istifadə edərək, "content" adlı bir blok təyin edir və bu blokun içərisində "<h1>Blogs</h1>" HTML elementini yerləşdirir. Bu o deməkdir ki, "base.html" faylında "content" adlı bir blok varsa, bu blokun içərisində "<h1>Blogs</h1>" elementi göstəriləcəkdir.

#! "blog.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 8) Daha sonra "myproject" adlı əsas qovluğun içərisində olan "myapp" adlı qovluğun içərisində "templates" adlı bir qovluq var idi. Bu qovluğun içərisində "templates_myapp" adlı bir qovluq var idi. Bu qovluğun içərisində isə "index.html", "blog.html", və "blog-details.html" adlı fayllar var idi. Bu yazılışda biz bütün faylların içərisindəkiləri silməliyik. Ancaq mən burda "blog-details.html"in içində olan hərşeyi siləcəm çünki hamısını deaktiv etsək belə işləməyəcək kodumuz. İndi isə bu faylların içərisindəki kodu aşağıdakı kimi dəyişdiririk: Son olaraq isə "blog-details.html" adlı faylın içərisindəki kodu aşağıdakı kimi dəyişdiririk:

# {extends "base.html" %}

# {% block title %} Blog Details {% endblock %}

# {% block content %} <h1>Blogs Details {{ id }}</h1> {% endblock %}

#?  1) " {% extends "base.html" %} " - Burda neylədik? "index.html" adlı faylın içərisində şablonu doldurduqdan sonra yuxarıdakı kodu yazdıq. Bu kod, Django-nun şablon genişləndirmə mexanizmini istifadə edərək, "base.html" adlı əsas şablonu genişləndirir. Bu o deməkdir ki, "index.html" faylı "base.html" faylında müəyyən edilmiş ümumi strukturu və dizaynı miras alır və yalnız özünə məxsus məzmunu əlavə edir.

#? 2) " {% block title %} Blog Details {% endblock %} " - Burda neylədik? "index.html" adlı faylın içərisində şablonu doldurduqdan sonra yuxarıdakı kodu yazdıq. Bu kod, Django-nun şablon blokları mexanizmini istifadə edərək, "title" adlı bir blok təyin edir və bu blokun içərisində "Blog Details" yazısını yerləşdirir. Bu o deməkdir ki, "base.html" faylında "title" adlı bir blok varsa, bu blokun içərisində "Blog Details" yazısı göstəriləcəkdir.

#?  3) " {% block content %} <h1>Blogs Details {{ id }}</h1> {% endblock %} " - Burda neylədik? "index.html" adlı faylın içərisində şablonu doldurduqdan sonra yuxarıdakı kodu yazdıq. Bu kod, Django-nun şablon blokları mexanizmini istifadə edərək, "content" adlı bir blok təyin edir və bu blokun içərisində "<h1>Blogs Details {{ id }}</h1>" HTML elementini yerləşdirir. Bu o deməkdir ki, "base.html" faylında "content" adlı bir blok varsa, bu blokun içərisində "<h1>Blogs Details {{ id }}</h1>" elementi göstəriləcəkdir. Burada "{{ id }}" hissəsi isə Django-nun şablon dəyişənidir və bu dəyişən, görünüş funksiyasından (view function) göndərilən "id" adlı dəyişənin dəyərini göstərəcəkdir. 

#! "blog-details.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.

#* Bunların hamısın belə yazdıqdan sonra, 

#* "http://127.0.0.1:8000/user" və "http://127.0.0.1:8000/user/index" ünvanına daxil olduqda "index.html" adlı bir səhifə göstəriləcəkdir. Yəni bizə görünən yazı artıq "home page" deyil, "index.html"dakı "Homepage" və "base.html" adlı faylın içərisindəki "ul" və "li" elementləri ilə yaratdığımız "Homepage" və "Blogs" adlı linklər olacaqdır. Əlavə olaraq "http://127.0.0.1:8000/user" və "http://127.0.0.1:8000/user/index" ünvanına daxil olduqda səhifənin başlığında "Homepage | MyProject" yazısı olacaqdır. Bu yazı da "base.html" adlı faylın içərisindəki "title" elementinin içərisindəki "{% block title %} {%endblock%} | MyProject" kodu ilə yaradılmışdır. Yəni "index.html" adlı faylın içərisindəki "{% block title %} Homepage {% endblock %}" kodu ilə "Homepage" yazısı yaradılmışdır və bu yazı "base.html" adlı faylın içərisindəki "title" elementinin içərisindəki "{% block title %} {%endblock%} | MyProject" kodu ilə birləşdirilərək "Homepage | MyProject" yazısı yaradılmışdır. 

#* "http://127.0.0.1:8000/user/blogs" ünvanına daxil olduqda "blog.html" adlı bir səhifə göstəriləcəkdir. Yəni bizə görünən yazı artıq "Blogs" deyil, "blog.html"dakı "Blogs" olacaqdır. Yəni bizə görünən yazı artıq "Blogs" deyil, "blog.html"dakı "Blogs" və "base.html" adlı faylın içərisindəki "ul" və "li" elementləri ilə yaratdığımız "Homepage" və "Blogs" adlı linklər olacaqdır. Əlavə olaraq "http://127.0.0.1:8000/user/blogs" ünvanına daxil olduqda səhifənin başlığında "Blogs | MyProject" yazısı olacaqdır. Bu yazı da "base.html" adlı faylın içərisindəki "title" elementinin içərisindəki "{% block title %} {%endblock%} | MyProject" kodu ilə yaradılmışdır. Yəni "blog.html" adlı faylın içərisindəki "{% block title %} Blogs {% endblock %}" kodu ilə "Blogs" yazısı yaradılmışdır və bu yazı "base.html" adlı faylın içərisindəki "title" elementinin içərisindəki "{% block title %} {%endblock%} | MyProject" kodu ilə birləşdirilərək "Blogs | MyProject" yazısı yaradılmışdır.

#* "http://127.0.0.1:8000/user/blogs/1" və "http://127.0.0.1:8000/user/blogs/5" və s. ünvanlarına daxil olduqda isə "blog-details.html" adlı bir səhifə göstəriləcəkdir. Yəni bizə görünən yazı artıq "blog details 1" və "blog details 5" və s. deyil, "blog-details.html"dakı "Blogs Details 1" və "Blogs Details 5" və s. Həmçinin "base.html" adlı faylın içərisindəki "ul" və "li" elementləri ilə yaratdığımız "Homepage" və "Blogs" adlı linklər olacaqdır. Əlavə olaraq "http://127.0.0.1:8000/user/blogs/1" və "http://127.0.0.1:8000/user/blogs/5" və s. ünvanlarına daxil olduqda səhifənin başlığında "Blog Details | MyProject" yazısı olacaqdır. Bu yazı da "base.html" adlı faylın içərisindəki "title" elementinin içərisindəki "{% block title %} {%endblock%} | MyProject" kodu ilə yaradılmışdır. Yəni "blog-details.html" adlı faylın içərisindəki "{% block title %} Blog Details {% endblock %}" kodu ilə "Blog Details" yazısı yaradılmışdır və bu yazı "base.html" adlı faylın içərisindəki "title" elementinin içərisindəki "{% block title %} {%endblock%} | MyProject" kodu ilə birləşdirilərək "Blog Details | MyProject" yazısı yaradılmışdır.


# *******************************


#& 10) Öncə yaratdığımız ana qovluq olan "myproject" adlı qovluğun içərisində "static" adlı bir qovluq yaratmalıyıq.

#? 1) "myproject" adlı qovluğun içərisində "static" adlı bir qovluq yaradırıq.

#? 2) "myproject" adlı qovluğun içərisində "static" adlı bir qovluğun içərisində "files" adlı bir qovluq yaradırıq.

#? 3) "files" adlı qovluğun içərisində "css" adlı bir qovluq yaradırıq.

#? 4) "css" adlı qovluğun içərisində "style.css" adlı bir fayl yaradırıq.

#? 5) Sonra "myproject" adlı qovluğun içərisində "templates" adlı qovluğun içərisində olan "base.html" səhifəsinin içərisində aşağıdakı kodu yazırıq:

# {% load static %} # Keçən dərsin kodları yerində qalır. Biz yalnız bu sətri əlavə edirik.

# <link rel="stylesheet" href="{% static 'files/css/style.css' %}"> # Keçən dərsin kodları yerində qalır. Biz yalnız bu sətri əlavə edirik.

#? 1) " {% load static %} " - Burda neylədik? Bu kod, Django-nun statik fayllarını (static files) idarə etmək üçün istifadə olunan "static" adlı bir template tag kitabxanasını yükləyir. Bu, şablonunuzda statik faylları (məsələn, CSS, JavaScript, şəkillər) istifadə etmək üçün lazım olan bir addımdır.

#? 2) " <link rel="stylesheet" href="{% static 'files/css/style.css' %}"> " - Burda neylədik? Bu kod, HTML-də bir stil cədvəli (stylesheet) əlavə etmək üçün istifadə olunur. "rel="stylesheet"" hissəsi, bu linkin bir stil cədvəli olduğunu göstərir. "href="{% static 'files/css/style.css' %}"" hissəsi isə stil cədvəlinin yerini göstərir. "{% static 'files/css/style.css' %}" kodu, Django-nun statik fayllarını idarə etmək üçün istifadə olunan "static" template teqini istifadə edərək, "files/css/style.css" adlı statik faylın URL-sini generasiya edir. Bu o deməkdir ki, Django bu kodu işlədərkən "files/css/style.css" adlı faylın URL-sini yaradacaq və bu URL vasitəsilə stil cədvəlini veb səhifəyə əlavə edəcəkdir.

#! "base.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 6) Daha sonra "style.css" adlı faylın içərisində aşağıdakı kodu yazırıq:

# body {
#     background-color: blue;
# }

#? 1) " body {background-color: blue;} " - Burda neylədik? "style.css" adlı faylın içərisində şablonu doldurduqdan sonra yuxarıdakı kodu yazdıq. Bu kod, CSS (Cascading Style Sheets) dilində yazılmış bir stil qaydasıdır. "body" seçicisi, HTML sənədinin "body" elementini təmsil edir, yəni veb səhifənin əsas məzmununu əhatə edən hissəni. "{background-color: blue;}" hissəsi isə bu seçicinin stil xüsusiyyətlərini təyin edir. Bu o deməkdir ki, bu kod veb səhifənin arxa plan rəngini mavi (blue) olaraq təyin edir. Yəni bu kodu əlavə etdikdən sonra veb səhifənizin arxa planı mavi rəngdə olacaqdır.

#! "style.css" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verər deyə, hər ehtimal bura əlavə etdim.


#? 7) Sonra "myproject" adlı əsas qovluğun içərisində "myproject" qovluğunda yerləşən "settings.py" faylını açırıq.

#? 8) "settings.py" adlı faylın içərisində aşağıdakı kod yazılıb. Əgər bizim qovluğumuzun adı "static" deyilsə, onda orda "static" sözünün yerinə qovluğumuzun adını yazmalıyıq. 

# STATIC_URL = 'static/' # Bu sətr zatən var idi. Biz yazmadıq bunu.

#? 1) " STATIC_URL = 'static/' " - Burda neylədik? "settings.py" adlı faylın içərisinde şablonu doldurduqdan sonra yuxarıdakı kodu yazdıq. Bu kod, Django proyektinizin statik fayllarının URL yolunu təyin edir. "STATIC_URL" adlı dəyişən, statik fayllarınızın URL-də necə görüneceğini belirler. Bu o deməkdir ki, veb səhifənizdə statik faylları (məsələn, CSS, JavaScript, şəkillər) istifadə edərkən, bu faylların URL-ləri "static/" prefiksi ilə başlayacaqdır. Məsələn, "style.css" adlı bir CSS faylını istifadə etmək istədiyinizde, bu faylın URL-si "http://127.0.0.1:8000/user/static/files/css/style.css" kimi görünəcəkdir. Bu kod, Django-nun statik fayllarını düzgün şəkildə idarə etməsi və veb səhifənizin düzgün görünməsi üçün vacibdir.

#! "settings.py" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verər deyə, hər ehtimal bura əlavə etdim.

#* Bunların hamısın belə yazdıqdan sonra, 

#* "http://127.0.0.1:8000/user" və "http://127.0.0.1:8000/user/index" ünvanına daxil olduqda "index.html" adlı bir səhifə göstəriləcəkdir. Yəni bizə görünən yazı artıq "home page" deyil, "index.html"dakı "Homepage" və "base.html" adlı faylın içərisindəki "ul" və "li" elementləri ilə yaratdığımız "Homepage" və "Blogs" adlı linklər olacaqdır. Əlavə olaraq "http://127.0.0.1:8000/user" və "http://127.0.0.1:8000/user/index" ünvanına daxil olduqda səhifənin başlığında "Homepage | MyProject" yazısı olacaqdır. Bu yazı da "base.html" adlı faylın içərisindəki "title" elementinin içərisindəki "{% block title %} {%endblock%} | MyProject" kodu ilə yaradılmışdır. Yəni "index.html" adlı faylın içərisindəki "{% block title %} Homepage {% endblock %}" kodu ilə "Homepage" yazısı yaradılmışdır və bu yazı "base.html" adlı faylın içərisindəki "title" elementinin içərisindəki "{% block title %} {%endblock%} | MyProject" kodu ilə birləşdirilərək "Homepage | MyProject" yazısı yaradılmışdır. Əlavə olaraq "http://127.0.0.1:8000/user" və "http://127.0.0.1:8000/user/index" ünvanlarına daxil olduqda veb səhifənin arxa plan rəngi mavi olacaqdır. Bu da "base.html" adlı faylın içərisindəki "{% load static %}" kodu ilə yüklənmiş "style.css" adlı faylın içərisindəki "body {background-color: blue;}" kodu ilə yaradılmışdır.

#* "http://127.0.0.1:8000/user/blogs" ünvanına daxil olduqda "blog.html" adlı bir səhifə göstəriləcəkdir. Yəni bizə görünən yazı artıq "Blogs" deyil, "blog.html"dakı "Blogs" olacaqdır. Yəni bizə görünən yazı artıq "Blogs" deyil, "blog.html"dakı "Blogs" və "base.html" adlı faylın içərisindəki "ul" və "li" elementləri ilə yaratdığımız "Homepage" və "Blogs" adlı linklər olacaqdır. Əlavə olaraq "http://127.0.0.1:8000/user/blogs" ünvanına daxil olduqda səhifənin başlığında "Blogs | MyProject" yazısı olacaqdır. Bu yazı da "base.html" adlı faylın içərisindəki "title" elementinin içərisindəki "{% block title %} {%endblock%} | MyProject" kodu ilə yaradılmışdır. Yəni "blog.html" adlı faylın içərisindəki "{% block title %} Blogs {% endblock %}" kodu ilə "Blogs" yazısı yaradılmışdır və bu yazı "base.html" adlı faylın içərisindəki "title" elementinin içərisindəki "{% block title %} {%endblock%} | MyProject" kodu ilə birləşdirilərək "Blogs | MyProject" yazısı yaradılmışdır. Əlavə olaraq "http://127.0.0.1:8000/user/blogs" ünvanına daxil olduqda veb səhifənin arxa plan rəngi mavi olacaqdır. Bu da "base.html" adlı faylın içərisindəki "{% load static %}" kodu ilə yüklənmiş "style.css" adlı faylın içərisindəki "body {background-color: blue;}" kodu ilə yaradılmışdır.

#* "http://127.0.0.1:8000/user/blogs/1" və "http://127.0.0.1:8000/user/blogs/5" və s. ünvanlarına daxil olduqda isə "blog-details.html" adlı bir səhifə göstəriləcəkdir. Yəni bizə görünən yazı artıq "blog details 1" və "blog details 5" və s. deyil, "blog-details.html"dakı "Blogs Details 1" və "Blogs Details 5" və s. Həmçinin "base.html" adlı faylın içərisindəki "ul" və "li" elementləri ilə yaratdığımız "Homepage" və "Blogs" adlı linklər olacaqdır. Əlavə olaraq "http://127.0.0.1:8000/user/blogs/1" və "http://127.0.0.1:8000/user/blogs/5" və s. ünvanlarına daxil olduqda səhifənin başlığında "Blog Details | MyProject" yazısı olacaqdır. Bu yazı da "base.html" adlı faylın içərisindəki "title" elementinin içərisindəki "{% block title %} {%endblock%} | MyProject" kodu ilə yaradılmışdır. Yəni "blog-details.html" adlı faylın içərisindəki "{% block title %} Blog Details {% endblock %}" kodu ilə "Blog Details" yazısı yaradılmışdır və bu yazı "base.html" adlı faylın içərisindəki "title" elementinin içərisindəki "{% block title %} {%endblock%} | MyProject" kodu ilə birləşdirilərək "Blog Details | MyProject" yazısı yaradılmışdır. Əlavə olaraq "http://127.0.0.1:8000/user/blogs/1" və "http://127.0.0.1:8000/user/blogs/5" və s. ünvanlarına daxil olduqda veb səhifənin arxa plan rəngi mavi olacaqdır. Bu da "base.html" adlı faylın içərisindəki "{% load static %}" kodu ilə yüklənmiş "style.css" adlı faylın içərisindəki "body {background-color: blue;}" kodu ilə yaradılmışdır.




#& 11) Ana səhifəmizə "index.html"a şəkil əlavə edək.

#? 1) Öncə bir şəkil yükləyirik. Şəkilimiz "python django" şəkili olacaqdır.

#? 2) "myproject" adlı əsas qovluğun içərisində "static" adlı qovluğun içərisində "files" adlı qovluğun içərisində "images" adlı bir qovluq yaradırıq.

#? 3) Yüklədiyimiz şəkili "images" adlı qovluğun içərisinə yerləşdiririk.

#? 4) Sonra "myproject" adlı əsas qovluğun içərisində "myapp" adlı qovluğun içərisində olan "templates" adlı bir qovluq var idi. Bu qovluğun içərisində "templates_myapp" adlı bir qovluq var idi. Bu qovluğun içərisində isə "index.html" faylı var idi. O fayla aşağıdakı kodu yazırıq:

# {% load static %}

# <img src="{% static 'files/images/python_django.jpg' %}" alt="Python Django" width="500" height="300">

#? 1) " {% load static %} " - Burda neylədik? Bu kod, Django-nun statik fayllarını (static files) idarə etmək üçün istifadə olunan "static" adlı bir template tag kitabxanasını yükləyir. Bu, şablonunuzda statik faylları (məsələn, CSS, JavaScript, şəkillər) istifadə etmək üçün lazım olan bir addımdır.

#? 2) " <img src="{% static 'files/images/python_django.jpg' %}" alt="Python Django" width="500" height="300"> " - Burda neylədik? Bu kod, HTML-də bir şəkil (image) elementi yaratmaq üçün istifadə olunur. "<img>" elementi, veb səhifəyə bir şəkil əlavə etmək üçün istifadə edilir. "src="{% static 'files/images/python_django.jpg' %}"" hissəsi, şəkilin mənbəyini (source) göstərir. "{% static 'files/images/python_django.jpg' %}" kodu, Django-nun statik fayllarını idarə etmək üçün istifadə olunan "static" template teqini istifadə edərək, "files/images/python_django.jpg" adlı statik faylın URL-sini generasiya edir. Bu o deməkdir ki, Django bu kodu işlədərkən "files/images/python_django.jpg" adlı faylın URL-sini yaradacaq və bu URL vasitəsilə şəkili veb səhifəyə əlavə edəcəkdir. "alt="Python Django"" hissəsi isə şəkil yüklənmədikdə və ya görüntülənə bilmədikdə göstəriləcək alternativ mətni təyin edir. width="500" və height="300" hissələri isə şəklin enini və hündürlüyünü piksel olaraq təyin edir. Bu o deməkdir ki, bu kodu əlavə etdikdən sonra veb səhifənizdə "python_django.jpg" adlı bir şəkil görünəcəkdir və bu şəkil 500 piksel enində, 300 piksel hündürlüyündə olacaqdır.

#! "index.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.

#* Bunların hamısın belə yazdıqdan sonra, 

#* "http://127.0.0.1:8000/user" və "http://127.0.0.1:8000/user/index" ünvanına daxil olduqda "index.html" adlı bir səhifə göstəriləcəkdir. Yəni bizə görünən yazı artıq "home page" deyil, "index.html"dakı "Homepage" və "base.html" adlı faylın içərisindəki "ul" və "li" elementləri ilə yaratdığımız "Homepage" və "Blogs" adlı linklər olacaqdır. Əlavə olaraq "http://127.0.0.1:8000/user" və "http://127.0.0.1:8000/user/index" ünvanına daxil olduqda səhifənin başlığında "Homepage | MyProject" yazısı olacaqdır. Bu yazı da "base.html" adlı faylın içərisindəki "title" elementinin içərisindəki "{% block title %} {%endblock%} | MyProject" kodu ilə yaradılmışdır. Yəni "index.html" adlı faylın içərisindəki "{% block title %} Homepage {% endblock %}" kodu ilə "Homepage" yazısı yaradılmışdır və bu yazı "base.html" adlı faylın içərisindəki "title" elementinin içərisindəki "{% block title %} {%endblock%} | MyProject" kodu ilə birləşdirilərək "Homepage | MyProject" yazısı yaradılmışdır. Əlavə olaraq "http://127.0.0.1:8000/user" və "http://127.0.0.1:8000/user/index" ünvanlarına daxil olduqda veb səhifənin arxa plan rəngi mavi olacaqdır. Bu da "base.html" adlı faylın içərisindəki "{% load static %}" kodu ilə yüklənmiş "style.css" adlı faylın içərisindəki "body {background-color: blue;}" kodu ilə yaradılmışdır və bu dəfə yalnız bu səhifədə yəni ana səhifə olan "index.html" adlı faylda "python_django.jpg" adlı bir şəkil görünəcəkdir və bu şəkil 500 piksel enində, 300 piksel hündürlüyündə olacaqdır.

#* "http://127.0.0.1:8000/user/blogs" ünvanına daxil olduqda "blog.html" adlı bir səhifə göstəriləcəkdir. Yəni bizə görünən yazı artıq "Blogs" deyil, "blog.html"dakı "Blogs" olacaqdır. Yəni bizə görünən yazı artıq "Blogs" deyil, "blog.html"dakı "Blogs" və "base.html" adlı faylın içərisindəki "ul" və "li" elementləri ilə yaratdığımız "Homepage" və "Blogs" adlı linklər olacaqdır. Əlavə olaraq "http://127.0.0.1:8000/user/blogs" ünvanına daxil olduqda səhifənin başlığında "Blogs | MyProject" yazısı olacaqdır. Bu yazı da "base.html" adlı faylın içərisindəki "title" elementinin içərisindəki "{% block title %} {%endblock%} | MyProject" kodu ilə yaradılmışdır. Yəni "blog.html" adlı faylın içərisindəki "{% block title %} Blogs {% endblock %}" kodu ilə "Blogs" yazısı yaradılmışdır və bu yazı "base.html" adlı faylın içərisindəki "title" elementinin içərisindəki "{% block title %} {%endblock%} | MyProject" kodu ilə birləşdirilərək "Blogs | MyProject" yazısı yaradılmışdır. Əlavə olaraq "http://127.0.0.1:8000/user/blogs" ünvanına daxil olduqda veb səhifənin arxa plan rəngi mavi olacaqdır. Bu da "base.html" adlı faylın içərisindəki "{% load static %}" kodu ilə yüklənmiş "style.css" adlı faylın içərisindəki "body {background-color: blue;}" kodu ilə yaradılmışdır.

#* "http://127.0.0.1:8000/user/blogs/1" və "http://127.0.0.1:8000/user/blogs/5" və s. ünvanlarına daxil olduqda isə "blog-details.html" adlı bir səhifə göstəriləcəkdir. Yəni bizə görünən yazı artıq "blog details 1" və "blog details 5" və s. deyil, "blog-details.html"dakı "Blogs Details 1" və "Blogs Details 5" və s. Həmçinin "base.html" adlı faylın içərisindəki "ul" və "li" elementləri ilə yaratdığımız "Homepage" və "Blogs" adlı linklər olacaqdır. Əlavə olaraq "http://127.0.0.1:8000/user/blogs/1" və "http://127.0.0.1:8000/user/blogs/5" və s. ünvanlarına daxil olduqda səhifənin başlığında "Blog Details | MyProject" yazısı olacaqdır. Bu yazı da "base.html" adlı faylın içərisindəki "title" elementinin içərisindəki "{% block title %} {%endblock%} | MyProject" kodu ilə yaradılmışdır. Yəni "blog-details.html" adlı faylın içərisindəki "{% block title %} Blog Details {% endblock %}" kodu ilə "Blog Details" yazısı yaradılmışdır və bu yazı "base.html" adlı faylın içərisindəki "title" elementinin içərisindəki "{% block title %} {%endblock%} | MyProject" kodu ilə birləşdirilərək "Blog Details | MyProject" yazısı yaradılmışdır. Əlavə olaraq "http://127.0.0.1:8000/user/blogs/1" və "http://127.0.0.1:8000/user/blogs/5" və s. ünvanlarına daxil olduqda veb səhifənin arxa plan rəngi mavi olacaqdır. Bu da "base.html" adlı faylın içərisindəki "{% load static %}" kodu ilə yüklənmiş "style.css" adlı faylın içərisindəki "body {background-color: blue;}" kodu ilə yaradılmışdır.




#& 12) Bu dəfə ana qovluq olan "myproject" adlı qovluğun içərisində yox bu çölündə "static" adlı bir qovluq yaradaq səhifələrin arxa-fon rəngini dəyişək va ana səhifəyə yəni "index.html"a ordan bir şəkil əlavə edək.

#? 1) "myproject" adlı qovluğun içərisində yox bu çölündə "static" adlı bir qovluq yaradırıq.

#? 2) "static" qovluğunun içində "css" adlı bir qovluq yaradırıq.

#? 3) "css" adlı qovluğun içərisində "style.css" adlı bir fayl yaradırıq.

#? 4) Sonra hal-hazırda bizə lazım olmasa belə "js" adlı bir qovluq yaradırıq.

#? 5) "js" adlı qovluğun içərisində "script.js" adlı bir fayl yaradırıq.

#? 6) Sonra "images" adlı bir qovluq yaradırıq.

#? 7) "images" adlı qovluğun içərisində yeni bir "python_django2.jpg" adlı şəkil yerləşdiririk.

#? 8) Sonra "myproject" adlı əsas qovluğun içərisində "myproject" qovluğunda yerləşən "settings.py" faylını açırıq.

#? 9) "settings.py" adlı faylın içərisində aşağıdakı kodu yazırıq:

# STATICIFILES_DIRS = [
#     BASE_DIR / "static",
# ]

#? 1) " STATICIFILES_DIRS = [BASE_DIR.parent / "static",] " - Burda neylədik? "settings.py" adlı faylın içərisində şablonu doldurduqdan sonra yuxarıdakı kodu yazdıq. Bu kod, Django proyektinizin əlavə statik fayl qovluqlarını təyin edir. "STATICFILES_DIRS" adlı dəyişən, Django-nun statik fayllarını axtaracağı əlavə qovluqları siyahı şəklində təyin edir. "BASE_DIR / "static"" hissəsi isə "static" adlı qovluğun proyektin əsas qovluğunda yerləşdiyini göstərir. Bu o deməkdir ki, Django bu kodu işlədərkən "static" adlı qovluğu proyektin əsas qovluğunda axtaracaq və bu qovluğun içərisindəki statik faylları (məsələn, CSS, JavaScript, şəkillər) istifadə etmək üçün hazır vəziyyətə gətirəcəkdir. Bu kodu əlavə etdikdən sonra veb səhifənizdəki statik fayllar düzgün şəkildə işləyəcəkdir.

#! "settings.py" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verər deyə, hər ehtimal bura əlavə etdim.


#? 10) Sonra "myproject" adlı əsas qovluğun içərisində "myapp" adlı qovluğun içərisində olan "templates" adlı bir qovluq var idi. Bu qovluğun içərisində "templates_myapp" adlı bir qovluq var idi. Bu qovluğun içərisində isə "index.html" faylı var idi. O fayla aşağıdakı kodu yazırıq:

# <img src="{% static 'images/python_django2.jpg' %}" alt="Python Django" width="500" height="300"> <!-- 12-də bu əlavə olundu -->

#? 1) " <img src="{% static 'images/python_django2.jpg' %}" alt="Python Django" width="500" height="300"> " - Burda neylədik? Bu kod, HTML-də bir şəkil (image) elementi yaratmaq üçün istifadə olunur. "<img>" elementi, veb səhifəyə bir şəkil əlavə etmək üçün istifadə edilir. "src="{% static 'images/python_django2.jpg' %}"" hissəsi, şəkilin mənbəyini (source) göstərir. "{% static 'images/python_django2.jpg' %}" kodu, Django-nun statik fayllarını idarə etmək üçün istifadə olunan "static" template teqini istifadə edərək, "images/python_django2.jpg" adlı statik faylın URL-sini generasiya edir. Bu o deməkdir ki, Django bu kodu işlədərkən "images/python_django2.jpg" adlı faylın URL-sini yaradacaq və bu URL vasitəsilə şəkili veb səhifəyə əlavə edəcəkdir. "alt="Python Django"" hissəsi isə şəkil yüklənmədikdə və ya görüntülənə bilmədikdə göstəriləcək alternatif mətni təyin edir. width="500" və height="300" hissələri isə şəklin enini və hündürlüyünü piksel olaraq təyin edir. Bu o deməkdir ki, bu kodu əlavə etdikdən sonra veb səhifənizdə "python_django2.jpg" adlı bir şəkil görünəcəkdir və bu şəkil 500 piksel enində, 300 piksel hündürlüyündə olacaqdır.


#? 11) Daha sonra "style.css" adlı faylın içərisində aşağıdakı kodu yazırıq:

# body {
#     background-color: blue;
# }

#? 1) " body {background-color: blue;} " - Burda neylədik? "style.css" adlı faylın içərisində şablonu doldurduqdan sonra yuxarıdakı kodu yazdıq. Bu kod, CSS (Cascading Style Sheets) dilində yazılmış bir stil qaydasıdır. "body" seçicisi, HTML sənədinin "body" elementini təmsil edir, yəni veb səhifənin əsas məzmununu əhatə edən hissəni. "{background-color: blue;}" hissəsi isə bu seçicinin stil xüsusiyyətlərini təyin edir. Bu o deməkdir ki, bu kod veb səhifənin arxa plan rəngini göy (blue) olaraq təyin edir. Yəni bu kodu əlavə etdikdən sonra veb səhifənizin arxa planı göy rəngdə olacaqdır.

#! "style.css" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verər deyə, hər ehtimal bura əlavə etdim.


#? 12) Sonra "myproject" adlı qovluğun içərisində "templates" adlı qovluğun içərisində olan "base.html" səhifəsinin içərisində aşağıdakı kodu yazırıq:

# <link rel="stylesheet" href="{% static 'css/style.css' %}">

#? 1) " <link rel="stylesheet" href="{% static 'css/style.css' %}"> " - Burda neylədik? Bu kod, HTML-də bir stil cədvəli (stylesheet) əlavə etmək üçün istifadə olunur. "rel="stylesheet"" hissəsi, bu linkin bir stil cədvəli olduğunu göstərir. "href="{% static '/css/style.css' %}"" hissəsi isə stil cədvəlinin yerini göstərir. "{% static '/css/style.css' %}" kodu, Django-nun statik fayllarını idarə etmək üçün istifadə olunan "static" template teqini istifadə edərək, "/css/style.css" adlı statik faylın URL-sini generasiya edir. Bu o deməkdir ki, Django bu kodu işlədərkən "/css/style.css" adlı faylın URL-sini yaradacaq və bu URL vasitəsilə stil cədvəlini veb səhifəyə əlavə edəcəkdir. Yəni biz bu dəfə xarici bir "static" qovluğu yaratdıq və bu qovluğun içərisində "css" adlı bir qovluq yaratdıq və bu qovluğun içərisində "style.css" adlı bir fayl yaratdıq. Səhifələrin arxa fon rəngi burdan dəyişdi.

#! "base.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.

#* Bunların hamısın belə yazdıqdan sonra, 

#* "http://127.0.0.1:8000/user" və "http://127.0.0.1:8000/user/index" ünvanına daxil olduqda "index.html" adlı bir səhifə göstəriləcəkdir. Yəni bizə görünən yazı artıq "home page" deyil, "index.html"dakı "Homepage" və "base.html" adlı faylın içərisindəki "ul" və "li" elementləri ilə yaratdığımız "Homepage" və "Blogs" adlı linklər olacaqdır. Əlavə olaraq "http://127.0.0.1:8000/user" və "http://127.0.0.1:8000/user/index" ünvanına daxil olduqda səhifənin başlığında "Homepage | MyProject" yazısı olacaqdır. Bu yazı da "base.html" adlı faylın içərisindəki "title" elementinin içərisindəki "{% block title %} {%endblock%} | MyProject" kodu ilə yaradılmışdır. Yəni "index.html" adlı faylın içərisindəki "{% block title %} Homepage {% endblock %}" kodu ilə "Homepage" yazısı yaradılmışdır və bu yazı "base.html" adlı faylın içərisindəki "title" elementinin içərisindəki "{% block title %} {%endblock%} | MyProject" kodu ilə birləşdirilərək "Homepage | MyProject" yazısı yaradılmışdır. Əlavə olaraq "http://127.0.0.1:8000/user" və "http://127.0.0.1:8000/user/index" ünvanlarına daxil olduqda veb səhifənin arxa plan rəngi mavi olacaqdır. Bu da "base.html" adlı faylın içərisindəki "{% load static %}" kodu ilə yüklənmiş "style.css" adlı faylın içərisindəki "body {background-color: blue;}" kodu ilə yaradılmışdır və bu dəfə yalnız bu səhifədə yəni ana səhifə olan "index.html" adlı faylda "python_django.jpg" adlı bir şəkil görünəcəkdir və bu şəkil 500 piksel enində, 300 piksel hündürlüyündə olacaqdır. Amma bu dəfə biz qovluğu xaricdə yaratdıq və bu qovluğun içərisində "css" adlı bir qovluq yaratdıq və bu qovluğun içərisində "style.css" adlı bir fayl yaratdıq. Səhifələrin arxa fon rəngi burdan dəyişdi.

#* "http://127.0.0.1:8000/user/blogs" ünvanına daxil olduqda "blog.html" adlı bir səhifə göstəriləcəkdir. Yəni bizə görünən yazı artıq "Blogs" deyil, "blog.html"dakı "Blogs" olacaqdır. Yəni bizə görünən yazı artıq "Blogs" deyil, "blog.html"dakı "Blogs" və "base.html" adlı faylın içərisindəki "ul" və "li" elementləri ilə yaratdığımız "Homepage" və "Blogs" adlı linklər olacaqdır. Əlavə olaraq "http://127.0.0.1:8000/user/blogs" ünvanına daxil olduqda səhifənin başlığında "Blogs | MyProject" yazısı olacaqdır. Bu yazı da "base.html" adlı faylın içərisindəki "title" elementinin içərisindəki "{% block title %} {%endblock%} | MyProject" kodu ilə yaradılmışdır. Yəni "blog.html" adlı faylın içərisindəki "{% block title %} Blogs {% endblock %}" kodu ilə "Blogs" yazısı yaradılmışdır və bu yazı "base.html" adlı faylın içərisindəki "title" elementinin içərisindəki "{% block title %} {%endblock%} | MyProject" kodu ilə birləşdirilərək "Blogs | MyProject" yazısı yaradılmışdır. Əlavə olaraq "http://127.0.0.1:8000/user/blogs" ünvanına daxil olduqda veb səhifənin arxa plan rəngi mavi olacaqdır. Bu da "base.html" adlı faylın içərisindəki "{% load static %}" kodu ilə yüklənmiş "style.css" adlı faylın içərisindəki "body {background-color: blue;}" kodu ilə yaradılmışdır. Amma bu dəfə biz qovluğu xaricdə yaratdıq və bu qovluğun içərisində "css" adlı bir qovluq yaratdıq və bu qovluğun içərisində "style.css" adlı bir fayl yaratdıq. Səhifələrin arxa fon rəngi burdan dəyişdi.

#* "http://127.0.0.1:8000/user/blogs/1" və "http://127.0.0.1:8000/user/blogs/5" və s. ünvanlarına daxil olduqda isə "blog-details.html" adlı bir səhifə göstəriləcəkdir. Yəni bizə görünən yazı artıq "blog details 1" və "blog details 5" və s. deyil, "blog-details.html"dakı "Blogs Details 1" və "Blogs Details 5" və s. Həmçinin "base.html" adlı faylın içərisindəki "ul" və "li" elementləri ilə yaratdığımız "Homepage" və "Blogs" adlı linklər olacaqdır. Əlavə olaraq "http://127.0.0.1:8000/user/blogs/1" və "http://127.0.0.1:8000/user/blogs/5" və s. ünvanlarına daxil olduqda səhifənin başlığında "Blog Details | MyProject" yazısı olacaqdır. Bu yazı da "base.html" adlı faylın içərisindəki "title" elementinin içərisindəki "{% block title %} {%endblock%} | MyProject" kodu ilə yaradılmışdır. Yəni "blog-details.html" adlı faylın içərisindəki "{% block title %} Blog Details {% endblock %}" kodu ilə "Blog Details" yazısı yaradılmışdır və bu yazı "base.html" adlı faylın içərisindəki "title" elementinin içərisindəki "{% block title %} {%endblock%} | MyProject" kodu ilə birləşdirilərək "Blog Details | MyProject" yazısı yaradılmışdır. Əlavə olaraq "http://127.0.0.1:8000/user/blogs/1" və "http://127.0.0.1:8000/user/blogs/5" və s. ünvanlarına daxil olduqda veb səhifənin arxa plan rəngi mavi olacaqdır. Bu da "base.html" adlı faylın içərisindəki "{% load static %}" kodu ilə yüklənmiş "style.css" adlı faylın içərisindəki "body {background-color: blue;}" kodu ilə yaradılmışdır. Amma bu dəfə biz qovluğu xaricdə yaratdıq və bu qovluğun içərisində "css" adlı bir qovluq yaratdıq və bu qovluğun içərisində "style.css" adlı bir fayl yaratdıq. Səhifələrin arxa fon rəngi burdan dəyişdi.




#& 13) Hər bir səhifənin özünə bir "css" faylı əlavə edək.

#? 1) "myproject" adlı qovluğun içərisində "templates" adlı qovluğun içərisində olan "base.html" səhifəsinin içərisində aşağıdakı kodu yazırıq:

# <link rel="stylesheet" href="{% static 'css/base.css' %}">

# {% block css_files %} {% endblock %}

#? 1) " <link rel="stylesheet" href="{% static 'css/base.css' %}"> " - Burda neylədik? Bu kod, HTML-də bir stil cədvəli (stylesheet) əlavə etmək üçün istifadə olunur. "rel="stylesheet"" hissəsi, bu linkin bir stil cədvəli olduğunu göstərir. "href="{% static 'css/base.css' %}"" hissesi ise stil cədvəlinin yerini göstərir. "{% static 'css/base.css' %}" kodu, Django-nun statik fayllarını idarə etmək üçün istifadə olunan "static" template teqini istifadə edərək, "css/base.css" adlı statik faylın URL'sini generasiya edər. Bu o deməkdir ki, Django bu kodu işlədərkən "css/base.css" adlı faylın URL'sini yaradacaq və bu URL vasitəsilə stil cədvəlini veb səhifəyə əlavə edəcəkdir. Yəni biz bu kodu əlavə etdikdən sonra veb səhifənizdə "base.css" adlı bir stil cədvəli əlavə edilmiş olacaqdır.

#? 2) " {% block css_files %} {% endblock %} " - Burda neylədik? Bu kod, Django şablonlarında istifadə olunan bir blok (block) təyin edir. "css_files" adlı bir blok yaratırıq və bu blokun içərisində heç bir şey yazmırıq. Bu o deməkdir ki, bu blokun içərisindəki məzmunu digər şablonlarda doldurmaq üçün hazır vəziyyətə gətiririk. Yəni bu kodu əlavə etdikdən sonra digər şablonlarda "css_files" adlı bloku dolduraraq hər bir səhifəyə özünə məxsus CSS fayllarını əlavə edə biləcəyik.

#! "base.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 2) Sonra "myproject" adlı əsas qovluğun içərisində "myapp" adlı qovluğun içərisində olan "templates" adlı bir qovluq var idi. Bu qovluğun içərisində "templates_myapp" adlı bir qovluq var idi. Bu qovluğun içərisində isə "index.html" faylı var idi. O fayla aşağıdakı kodu yazırıq:

# {% block css_files %} 

# <link rel="stylesheet" href="{% static 'css/home.css' %}"> 

# {% endblock %}

#? 1) " {% block css_files %} " - Burda neylədik? Bu kod, "base.html" adlı şablonda təyin etdiyimiz "css_files" adlı bloku doldurmaq üçün istifadə olunur. Bu o deməkdir ki, bu kodu əlavə etdikdən sonra "base.html" adlı şablonda təyin etdiyimiz "css_files" adlı blokun içərisindəki məzmunu doldurmuş oluruq. Yəni bu kodu əlavə etdikdən sonra "base.html" adlı şablonda təyin etdiyimiz "css_files" adlı blokun içərisindəki məzmunu doldurmuş oluruq və bu blokun içərisindəki məzmunu digər şablonlarda istifadə edə biləcəyik.

#? 2) " <link rel="stylesheet" href="{% static 'css/home.css' %}"> " - Burda neylədik? Bu kod, HTML-də bir stil cədvəli (stylesheet) əlavə etmək üçün istifadə olunur. "rel="stylesheet"" hissəsi, bu linkin bir stil cədvəli olduğunu göstərir. "href="{% static 'css/home.css' %}"" hissəsi isə stil cədvəlinin yerini göstərir. {% static 'css/home.css' %} kodu, Django-nun statik fayllarını idarə etmək üçün istifadə olunan static şablon teqi (template tag) vasitəsilə css/home.css adlı statik faylın URL-ini yaradır (generasiya edir). Bu o deməkdir ki, Django bu kodu icra edərkən css/home.css faylının ünvanını formalaşdıracaq və həmin URL vasitəsilə stil cədvəlini veb-səhifəyə birləşdirəcəkdir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizə home.css adlı stil cədvəli uğurla tətbiq olunmuş (əlavə edilmiş) olacaqdır.

#? 3) " {% endblock %} " - Burda neylədik? Bu kod, Django şablonlarında istifadə olunan bir blokun (block) sonunu göstərir. Yəni bu kod, "css_files" adlı blokun sonunu göstərir və bu o deməkdir ki, bu kodu əlavə etdikdən sonra "css_files" adlı blokun içərisindəki məzmunun sonunu təyin etmiş oluruq. Bu kodu əlavə etdikdən sonra "css_files" adlı blokun içərisindəki məzmunun sonunu təyin etmiş oluruq və bu blokun içərisindəki məzmunu digər şablonlarda istifadə edə biləcəyik.

#! "index.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 3) Sonra "myapp" adlı qovluğun içərisində "css" adlı bir qovluq var idi. Bu qovluğun içərisində isə "style.css" adlı bir fayl var idi. 

# h1 {
#     color: white;
#     font-size: 40px;
#     border-bottom: 1px solid red;
# }

#? 1) " h1 {color: white; font-size: 40px; border-bottom: 1px solid red;} " - Burda neylədik? Bu kod, CSS (Cascading Style Sheets) dilində yazılmış bir stil qaydasıdır. "h1" seçicisi, HTML sənədindəki "h1" elementlərini təmsil edir, yəni başlıq səviyyəsi 1 olan elementləri. "{color: white; font-size: 40px; border-bottom: 1px solid red;}" hissəsi isə bu seçicinin stil xüsusiyyətlərini təyin edir. Bu o deməkdir ki, bu kod "h1" elementlərinin mətn rəngini ağ (white), şrift ölçüsünü 40 piksel (font-size: 40px) və altına qırmızı (red) rəngdə 1 piksel qalınlığında bir xətt (border-bottom: 1px solid red) əlavə edəcəkdir. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki "h1" elementlerinin mətn rəngi ağ olacaq, şrift ölçüsü 40 piksel olacaq və altlarında qırmızı rəngdə bir xətt görünəcəkdir.

#! "style.css" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verər deyə, hər ehtimal bura əlavə etdim.


#? 4) Sonra "static" adlı qovluğun içərisində "css" adlı bir qovluq var idi. Bu qovluğun içərisində yeni bir "base.css" adlı bir fayl yaradırıq. Bu "css" faylı bütün səhifələr üçün ortaq istifadə olunacaq. Bu "base.css" adlı faylın içərisində aşağıdakı kodu yazırıq:

# body {
#     background-color: blue;
# }

#? 1) " body {background-color: blue;} " - Burda neylədik? "base.css" adlı faylın içərisində şablonu doldurduqdan sonra yuxarıdakı kodu yazdıq. Bu kod, CSS (Cascading Style Sheets) dilində yazılmış bir stil qaydasıdır. "body" seçicisi, HTML sənədinin "body" elementini təmsil edir, yəni veb səhifənin əsas məzmununu əhatə edən hissəni. "{background-color: blue;}" hissəsi isə bu seçicinin stil xüsusiyyətlərini təyin edir. Bu o deməkdir ki, bu kod veb səhifənin arka plan rəngini mavi (blue) olaraq təyin edir. Yəni bu kodu əlavə etdikdən sonra veb səhifənizin arxa planı mavi rəngdə olacaqdır.

#! "base.css" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verər deyə, hər ehtimal bura əlavə etdim.


#? 5) Daha sonra "myproject" adlı əsas qovluğun içərisində "myapp" adlı qovluğun içərisində olan "templates" adlı bir qovluq var idi. Bu qovluğun içərisində "templates_myapp" adlı bir qovluq var idi. Bu qovluğun içərisində isə "css" adlı bir qovluq var idi. Bu qovluğun içərisində "home.css" adlı bir fayl yaradırıq. Bu "home.css" adlı faylın içərisində aşağıdakı kodu yazırıq:

# body {
#     display: flex;
#     justify-content: center;
#     align-items: center;
# }

#? 1) " body {display: flex; justify-content: center; align-items: center;} " - Burda neylədik? "home.css" adlı faylın içərisinde şablonu doldurduqdan sonra yuxarıdaki kodu yazdıq. Bu kod, CSS (Cascading Style Sheets) dilinde yazılmış bir stil qaydasıdır. "body" seçicisi, HTML sənədinin "body" elementini ifadə edir, yəni veb-səhifənin əsas məzmununu əhatə edən hissəni göstərir. {display: flex; justify-content: center; align-items: center;} hissəsi isə bu seçicinin (selector) stil xüsusiyyətlərini təyin edir. Bu o deməkdir ki, həmin kod veb-səhifənin əsas məzmununu çevik qutu (flexbox) strukturuna gətirir, həmçinin daxildəki elementləri həm üfüqi (justify-content: center), həm də şaquli (align-items: center) olaraq mərkəzə doğru ortalayır. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizin əsas məzmunu tam mərkəzdə qərarlaşmış olacaqdır.

#! "home.css" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verər deyə, hər ehtimal bura əlavə etdim.


#? 6) Daha sonra "myproject" adlı əsas qovluğun içərisində "myapp" adlı qovluğun içərisində olan "templates" adlı bir qovluq var idi. Bu qovluğun içərisində "templates_myapp" adlı bir qovluq var idi. Bu qovluğun içərisində isə "blog.html" adlı bir fayl var idi. O fayla aşağıdakı kodu yazırıq:

# {% extends "base.html" %}

# {% load static %}  # 13-də bu əlavə olundu 

# {% block title %} Blogs {% endblock %}

# {% block content %} <h1>Blogs</h1> {% endblock %}


# {% block css_files %} 

# <link rel="stylesheet" href="{% static 'files/css/style.css' %}"> 

# {% endblock %}

#? 1) " {% load static %} " - Burda neylədik? Bu kod, Django-nun statik fayllarını idarə etmək üçün istifadə olunan "static" adlı bir template tag kitabxanasını yükləyir. Bu, şablonunuzda statik faylları (məsələn, CSS, JavaScript, şəkillər) istifadə etmək üçün lazım olan bir addımdır.

#? 2) " {% block css_files %} " - Burda neylədik? Bu kod, "base.html" adlı şablonda təyin etdiyimiz "css_files" adlı bloku doldurmaq üçün istifadə olunur. Bu o deməkdir ki, bu kodu əlavə etdikdən sonra "base.html" adlı şablonda təyin etdiyimiz "css_files" adlı blokun içərisindəki məzmunu doldurmuş oluruq. Yəni bu kodu əlavə etdikdən sonra "base.html" adlı şablonda təyin etdiyimiz "css_files" adlı blokun içərisindəki məzmunu doldurmuş oluruq və bu blokun içərisindəki məzmunu digər şablonlarda istifadə edə biləcəyik.

#? 3) " <link rel="stylesheet" href="{% static 'files/css/style.css' %}"> " - Burda neylədik? Bu kod, HTML-də bir stil cədvəli (stylesheet) əlavə etmək üçün istifadə olunur. "rel="stylesheet"" hissəsi, bu linkin bir stil cədvəli olduğunu göstərir. "href="{% static 'files/css/style.css' %}"" hissesi ise stil cədvəlinin yerini göstərir. "{% static 'files/css/style.css' %}" kodu, Django-nun statik fayllarını idarə etmek için kullanılan "static" template tagini kullanarak, "files/css/style.css" adlı statik dosyanın URL'sini generasiya eder. Bu o deməkdir ki, Django bu kodu işlədərkən "files/css/style.css" adlı dosyanın URL'sini yaradacaq və bu URL vasitəsilə stil cədvəlini veb səhifəyə əlavə edəcəkdir. Yəni biz bu kodu əlavə etdikdən sonra veb səhifənizdə "style.css" adlı bir stil cədvəli əlavə edilmiş olacaqdır.

#? 4) " {% endblock %} " - Burda neylədik? Bu kod, Django şablonlarında istifadə olunan bir blokun (block) sonunu göstərir. Yəni bu kod, "css_files" adlı blokun sonunu göstərir və bu o deməkdir ki, bu kodu əlavə etdikdən sonra "css_files" adlı blokun içərisindəki məzmunun sonunu təyin etmiş oluruq. Bu kodu əlavə etdikdən sonra "css_files" adlı blokun içərisindəki məzmunun sonunu təyin etmiş oluruq və bu blokun içərisindəki məzmunu digər şablonlarda istifadə edə biləcəyik.

#! "blog.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 7) Daha sonra "myproject" adlı əsas qovluğun içərisində "myapp" adlı qovluğun içərisində olan "templates" adlı bir qovluq var idi. Bu qovluğun içərisində "templates_myapp" adlı bir qovluq var idi. Bu qovluğun içərisində isə "blog-details.html" adlı bir fayl var idi. O fayla aşağıdakı kodu yazırıq:

# {% extends "base.html" %}

# {% load static %}  # 13-də bu əlavə 

# {% block title %} Blog Details {% endblock %}

# {% block content %} <h1>Blogs Details {{ id }}</h1> {% endblock %}


# {% block css_files %} 

# <link rel="stylesheet" href="{% static 'files/css/style.css' %}"> 

# {% endblock %}

#? 1) " {% load static %} " - Burda neylədik? Bu kod, Django-nun statik fayllarını idarə etmək üçün istifadə olunan "static" adlı bir template tag kitabxanasını yükləyir. Bu, şablonunuzda statik faylları (məsələn, CSS, JavaScript, şəkillər) istifadə etmək üçün lazım olan bir addımdır.

#? 2) " {% block css_files %} " - Burda neylədik? Bu kod, "base.html" adlı şablonda təyin etdiyimiz "css_files" adlı bloku doldurmaq üçün istifadə olunur. Bu o deməkdir ki, bu kodu əlavə etdikdən sonra "base.html" adlı şablonda təyin etdiyimiz "css_files" adlı blokun içərisindəki məzmunu doldurmuş oluruq. Yəni bu kodu əlavə etdikdən sonra "base.html" adlı şablonda təyin etdiyimiz "css_files" adlı blokun içərisindəki məzmunu doldurmuş oluruq və bu blokun içərisindəki məzmunu digər şablonlarda istifadə edə biləcəyik.

#? 3) " <link rel="stylesheet" href="{% static 'files/css/style.css' %}"> " - Burda neylədik? Bu kod, HTML-də bir stil cədvəli (stylesheet) əlavə etmək üçün istifadə olunur. "rel="stylesheet"" hissəsi, bu linkin bir stil cədvəli olduğunu göstərir. "href="{% static 'files/css/style.css' %}"" hissesi ise stil cədvəlinin yerini göstərir. "{% static 'files/css/style.css' %}" kodu, Django-nun statik fayllarını idarə etmek için kullanılan "static" template tagini kullanarak, "files/css/style.css" adlı statik dosyanın URL'sini generasiya eder. Bu o deməkdir ki, Django bu kodu işlədərkən "files/css/style.css" adlı dosyanın URL'sini yaradacaq və bu URL vasitəsilə stil cədvəlini veb səhifəyə əlavə edəcəkdir. Yəni biz bu kodu əlavə etdikdən sonra veb səhifənizdə "style.css" adlı bir stil cədvəli əlavə edilmiş olacaqdır.

#? 4) " {% endblock %} " - Burda neylədik? Bu kod, Django şablonlarında istifadə olunan bir blokun (block) sonunu göstərir. Yəni bu kod, "css_files" adlı blokun sonunu göstərir və bu o deməkdir ki, bu kodu əlavə etdikdən sonra "css_files" adlı blokun içərisindəki məzmunun sonunu təyin etmiş oluruq. Bu kodu əlavə etdikdən sonra "css_files" adlı blokun içərisindəki məzmunun sonunu təyin etmiş oluruq və bu blokun içərisindəki məzmunu digər şablonlarda istifadə edə biləcəyik.

#! "blog-details.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.

#* Bunların hamısın belə yazdıqdan sonra, 

#* "http://127.0.0.1:8000/user" və "http://127.0.0.1:8000/user/index" ünvanına daxil olduqda "index.html" adlı bir səhifə göstəriləcəkdir. Yəni bizə görünən yazı artıq "home page" deyil, "index.html"dakı "Homepage" və "base.html" adlı faylın içərisindəki "ul" və "li" elementləri ilə yaratdığımız "Homepage" və "Blogs" adlı linklər olacaqdır. Əlavə olaraq "http://127.0.0.1:8000/user" və "http://127.0.0.1:8000/user/index" ünvanına daxil olduqda səhifənin başlığında "Homepage | MyProject" yazısı olacaqdır. Bu yazı da "base.html" adlı faylın içərisindəki "title" elementinin içərisindəki "{% block title %} {%endblock%} | MyProject" kodu ilə yaradılmışdır. Yəni "index.html" adlı faylın içərisindəki "{% block title %} Homepage {% endblock %}" kodu ilə "Homepage" yazısı yaradılmışdır və bu yazı "base.html" adlı faylın içərisindəki "title" elementinin içərisindəki "{% block title %} {%endblock%} | MyProject" kodu ilə birləşdirilərək "Homepage | MyProject" yazısı yaradılmışdır. Əlavə olaraq "http://127.0.0.1:8000/user" və "http://127.0.0.1:8000/user/index" ünvanlarına daxil olduqda veb səhifənin arxa plan rəngi mavi olacaqdır. Bu da "base.html" adlı faylın içərisindəki "{% load static %}" kodu ilə yüklənmiş "style.css" adlı faylın içərisindəki "body {background-color: blue;}" kodu ilə yaradılmışdır və bu dəfə yalnız bu səhifədə yəni ana səhifə olan "index.html" adlı faylda "python_django.jpg" adlı bir şəkil görünəcəkdir və bu şəkil 500 piksel enində, 300 piksel hündürlüyündə olacaqdır. Amma bu dəfə biz qovluğu xaricdə yaratdıq və bu qovluğun içərisində "css" adlı bir qovluq yaratdıq və bu qovluğun içərisində "style.css" adlı bir fayl yaratdıq. Səhifələrin arxa fon rəngi burdan dəyişdi. Və bu dəfə biz "index.html" adlı faylın görünüşünü "home.css" adlı faylın içərisindəki kodlarla dəyişdik. Yəni "index.html" adlı faylın içərisindəki "body" elementinin içərisindəki bütün elementləri çevik qutu (flexbox) strukturuna gətirdik, həmçinin daxildəki elementləri həm üfüqi (justify-content: center), həm də şaquli (align-items: center) olaraq mərkəzə doğru ortaladıq. Yəni bu kodu əlavə etdikdən sonra veb səhifənizin əsas məzmunu tam mərkəzdə qərarlaşmış olacaqdır.

#* "http://127.0.0.1:8000/user/blogs" ünvanına daxil olduqda "blog.html" adlı bir səhifə göstəriləcəkdir. Yəni bizə görünən yazı artıq "Blogs" deyil, "blog.html"dakı "Blogs" olacaqdır. Yəni bizə görünən yazı artıq "Blogs" deyil, "blog.html"dakı "Blogs" və "base.html" adlı faylın içərisindəki "ul" və "li" elementləri ilə yaratdığımız "Homepage" və "Blogs" adlı linklər olacaqdır. Əlavə olaraq "http://127.0.0.1:8000/user/blogs" ünvanına daxil olduqda səhifənin başlığında "Blogs | MyProject" yazısı olacaqdır. Bu yazı da "base.html" adlı faylın içərisindəki "title" elementinin içərisindəki "{% block title %} {%endblock%} | MyProject" kodu ilə yaradılmışdır. Yəni "blog.html" adlı faylın içərisindəki "{% block title %} Blogs {% endblock %}" kodu ilə "Blogs" yazısı yaradılmışdır və bu yazı "base.html" adlı faylın içərisindəki "title" elementinin içərisindəki "{% block title %} {%endblock%} | MyProject" kodu ilə birləşdirilərək "Blogs | MyProject" yazısı yaradılmışdır. Əlavə olaraq "http://127.0.0.1:8000/user/blogs" ünvanına daxil olduqda veb səhifənin arxa plan rəngi mavi olacaqdır. Bu da "base.html" adlı faylın içərisindəki "{% load static %}" kodu ilə yüklənmiş "style.css" adlı faylın içərisindəki "body {background-color: blue;}" kodu ilə yaradılmışdır. Amma bu dəfə biz qovluğu xaricdə yaratdıq və bu qovluğun içərisində "css" adlı bir qovluq yaratdıq və bu qovluğun içərisində "style.css" adlı bir fayl yaratdıq. Səhifələrin arxa fon rəngi burdan dəyişdi. Və bu dəfə biz "blog.html" adlı faylın görünüşünü "style.css" adlı faylın içərisindəki kodlarla dəyişdik. Yəni "blog.html" adlı faylın içərisindəki "h1" elementinin rəngini ağ (white) etdik, şrift ölçüsünü 40 piksel (font-size: 40px) etdik və altına qırmızı (red) rəngdə 1 piksel qalınlığında bir xətt (border-bottom: 1px solid red) əlavə etdik. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki "h1" elementlerinin mətn rəngi ağ olacaq, şrift ölçüsü 40 piksel olacaq və altlarında qırmızı rəngdə bir xətt görünəcəkdir.

#* "http://127.0.0.1:8000/user/blogs/1" və "http://127.0.0.1:8000/user/blogs/5" və s. ünvanlarına daxil olduqda isə "blog-details.html" adlı bir səhifə göstəriləcəkdir. Yəni bizə görünən yazı artıq "blog details 1" və "blog details 5" və s. deyil, "blog-details.html"dakı "Blogs Details 1" və "Blogs Details 5" və s. Həmçinin "base.html" adlı faylın içərisindəki "ul" və "li" elementləri ilə yaratdığımız "Homepage" və "Blogs" adlı linklər olacaqdır. Əlavə olaraq "http://127.0.0.1:8000/user/blogs/1" və "http://127.0.0.1:8000/user/blogs/5" və s. ünvanlarına daxil olduqda səhifənin başlığında "Blog Details | MyProject" yazısı olacaqdır. Bu yazı da "base.html" adlı faylın içərisindəki "title" elementinin içərisindəki "{% block title %} {%endblock%} | MyProject" kodu ilə yaradılmışdır. Yəni "blog-details.html" adlı faylın içərisindəki "{% block title %} Blog Details {% endblock %}" kodu ilə "Blog Details" yazısı yaradılmışdır və bu yazı "base.html" adlı faylın içərisindəki "title" elementinin içərisindəki "{% block title %} {%endblock%} | MyProject" kodu ilə birləşdirilərək "Blog Details | MyProject" yazısı yaradılmışdır. Əlavə olaraq "http://127.0.0.1:8000/user/blogs/1" və "http://127.0.0.1:8000/user/blogs/5" və s. ünvanlarına daxil olduqda veb səhifənin arxa plan rəngi mavi olacaqdır. Bu da "base.html" adlı faylın içərisindəki "{% load static %}" kodu ilə yüklənmiş "style.css" adlı faylın içərisindəki "body {background-color: blue;}" kodu ilə yaradılmışdır. Amma bu dəfə biz qovluğu xaricdə yaratdıq və bu qovluğun içərisində "css" adlı bir qovluq yaratdıq və bu qovluğun içərisində "style.css" adlı bir fayl yaratdıq. Səhifələrin arxa fon rəngi burdan dəyişdi. Və bu dəfə biz "blog-details.html" adlı faylın görünüşünü "style.css" adlı faylın içərisindəki kodlarla dəyişdik. Yəni "blog-details.html" adlı faylın içərisindəki "h1" elementinin rəngini ağ (white) etdik, şrift ölçüsünü 40 piksel (font-size: 40px) etdik və altına qırmızı (red) rəngdə 1 piksel qalınlığında bir xətt (border-bottom: 1px solid red) əlavə etdik. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki "h1" elementlerinin mətn rəngi ağ olacaq, şrift ölçüsü 40 piksel olacaq və altlarında qırmızı rəngdə bir xətt görünəcəkdir.


#^ Yəni son elədiyimizdə "index.html" faylı stillərini "home.css" və "style.css" adlı fayllardan almış oldu

#^ "blog.html" faylı stillərini "style.css" adlı fayldan almış oldu

#^ "blog-details.html" faylı stillərini "style.css" adlı fayldan almış oldu

#^ "base.css" isə hər üç səhifənin ortaq stillərini saxlayır. Yəni "base.css" adlı faylın içərisindəki kodlar "index.html", "blog.html" və "blog-details.html" adlı faylların hamısında tətbiq olunur. Yəni "base.css" adlı faylın içərisindəki kodlar hər üç səhifənin ortaq stillərini saxlayır və bu kodlar hər üç səhifədə tətbiq olunur.

#^ Hələlik ancaq "index.html" faylına özəl "css" faylı əlavə etdik. Amma istəsək "blog.html" və "blog-details.html" adlı fayllara da özəl "css" faylları əlavə edə bilərik. Yəni "blog.html" adlı fayla "blog.css" adlı bir "css" faylı əlavə edə bilərik və "blog-details.html" adlı fayla da "blog-details.css" adlı bir "css" faylı əlavə edə bilərik. Hər bir səhifəyə özünə məxsus bir "css" faylı əlavə edə bilərik.


# *******************************


#& 14) Səhifəmizə "bootstrap" əlavə edək.

#? 1) Öncə "https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/css/bootstrap.min.css" ünvanında yerləşən "bootstrap.min.css" adlı faylın içərisində olan kodları kopyalayarıq.

#? 2) Ana qovluq olan "myproject" adlı qovluğun içərisində yox bu çölündə olan "static" adlı qovluğun içərisində olan "css" adlı qovluğun içərisində "bootstrap.min.css" adlı bir fayl yaradaq.  

#? 3) Sonra "bootstrap.min.css" adlı faylın içərisinə kopyaladığımız kodları yapışdırırıq.

#? 4) Sonra "https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/js/bootstrap.bundle.min.js" ünvanında yerləşən "bootstrap.bundle.min.js" adlı faylın içərisində olan kodları kopyalayarıq.  

#? 5) Sonra ana qovluq olan "myproject" adlı qovluğun içərisində yox bu çölündə olan "static" adlı qovluğun içərisində olan "bootstrap.bundle.min.js" adlı bir fayl yaradaq. 

#? 6) Sonra "bootstrap.bundle.min.js" adlı faylın içərisinə kopyaladığımız kodları yapışdırırıq.

#? 7) "myproject" adlı qovluğun içərisində "templates" adlı qovluğun içərisində olan "base.html" faylının içərisində aşağıdakı kodu yazırıq: 

# <link rel="stylesheet" href="{% static 'css/bootstrap.min.css' %}">

# <script src="{% static 'js/bootstrap.min.js' %}"></script>

#? 1) " <link rel="stylesheet" href="{% static 'css/bootstrap.min.css' %}"> " - Burda neylədik? Bu kod, HTML-də bir stil cədvəli (stylesheet) əlavə etmək üçün istifadə olunur. "rel="stylesheet"" hissəsi, bu linkin bir stil cədvəli olduğunu göstərir. "href="{% static 'css/bootstrap.min.css' %}"" hissesi ise stil cədvəlinin yerini göstərir. "{% static 'css/bootstrap.min.css' %}" kodu, Django-nun statik fayllarını idarə etmek için kullanılan "static" template tagini kullanarak, "css/bootstrap.min.css" adlı statik dosyanın URL'sini generasiya eder. Bu o deməkdir ki, Django bu kodu işlədərkən "css/bootstrap.min.css" adlı dosyanın URL'sini yaradacaq və bu URL vasitəsilə stil cədvəlini veb səhifəyə əlavə edəcəkdir. Yəni biz bu kodu əlavə etdikdən sonra veb səhifənizdə "bootstrap.min.css" adlı bir stil cədvəli əlavə edilmiş olacaqdır.

#? 2) " <script src="{% static 'js/bootstrap.min.js' %}"></script> " - Burda neylədik? Bu kod, HTML-də bir JavaScript faylını əlavə etmək üçün istifadə olunur. "src="{% static 'js/bootstrap.min.js' %}"" hissesi, bu script tagının içərisindəki JavaScript faylının yerini göstərir. "{% static 'js/bootstrap.min.js' %}" kodu, Django-nun statik fayllarını idarə etmek için kullanılan "static" template tagini kullanarak, "js/bootstrap.min.js" adlı statik dosyanın URL'sini generasiya eder. Bu o deməkdir ki, Django bu kodu işlədərkən "js/bootstrap.min.js" adlı dosyanın URL'sini yaradacaq və bu URL vasitəsilə JavaScript faylını veb səhifəyə əlavə edəcəkdir. Yəni biz bu kodu əlavə etdikdən sonra veb səhifənizdə "bootstrap.min.js" adlı bir JavaScript faylı əlavə edilmiş olacaqdır.

#! "base.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 8) Hal-hazırda bizə lazım olmasa belə "myproject" adlı qovluğun içərisində yox bu çölündə olan "static" adlı qovluğun içərisində olan "js" adlı qovluğun içərisində "base.js" adlı bir fayl yaradaq. Bu "js" faylı bütün səhifələr üçün ortaq istifadə olunacaq. 

#? 9) "base.js" adlı faylın içərisinə aşağıdakı kodu yazırıq:

# <script src="{% static 'js/base/js' %}"></script>

# {% block js_files %} {% endblock %}

#? 1) " <script src="{% static 'js/base.js' %}"></script> " - Burda neylədik? Bu kod, HTML-də bir JavaScript faylını əlavə etmək üçün istifadə olunur. "src="{% static 'js/base.js' %}"" hissesi, bu script tagının içərisindəki JavaScript faylının yerini göstərir. "{% static 'js/base.js' %}" kodu, Django-nun statik fayllarını idarə etmek için kullanılan "static" template tagini kullanarak, "js/base.js" adlı statik dosyanın URL'sini generasiya eder. Bu o deməkdir ki, Django bu kodu işlədərkən "js/base.js" adlı dosyanın URL'sini yaradacaq və bu URL vasitəsilə JavaScript faylını veb səhifəyə əlavə edəcəkdir. Yəni biz bu kodu əlavə etdikdən sonra veb səhifənizdə "base.js" adlı bir JavaScript faylı əlavə edilmiş olacaqdır.

#? 2) " {% block js_files %} {% endblock %} " - Burda neylədik? Bu kod, Django şablonlarında istifadə olunan bir blokun (block) başlanğıcını və sonunu göstərir. Yəni bu kod, "js_files" adlı bir blokun başlanğıcını və sonunu göstərir və bu o deməkdir ki, bu kodu əlavə etdikdən sonra "js_files" adlı blokun içərisindəki məzmunu doldurmuş oluruq. Yəni bu kodu əlavə etdikdən sonra "js_files" adlı blokun içərisindəki məzmunu doldurmuş oluruq və bu blokun içərisindəki məzmunu digər şablonlarda istifadə edə biləcəyik.

#! "base.js" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verər deyə, hər ehtimal bura əlavə etdim.


#? 10) "myproject" adlı əsas qovluğun içərisində "static" adlı qovluğun içərisində "files" adlı qovluğun içərisində "js" adlı bir qovluq yaradırıq.

#? 11) Sonra "js" adlı qovluğun içərisində "script.js" adlı bir fayl yaradırıq.

#? 12) Daha sonra "myproject" adlı əsas qovluğun içərisində olan "myapp" adlı qovluğun içərisində "templates" adlı bir qovluq var idi. Bu qovluğun içərisində "templates_myapp" adlı bir qovluq var idi. Bu qovluğun içərisində isə "index.html" hissəsinə bu kodu yazırıq:

# <script src="{% static 'files/js/home.js' %}"></script>

#? 1) " <script src="{% static 'files/js/home.js' %}"></script> " - Burda neylədik? Bu kod, HTML-də bir JavaScript faylını əlavə etmək üçün istifadə olunur. "src="{% static 'files/js/home.js' %}"" hissesi, bu script tagının içərisindəki JavaScript faylının yerini göstərir. "{% static 'files/js/home.js' %}" kodu, Django-nun statik fayllarını idarə etmek için kullanılan "static" template tagini kullanarak, "files/js/home.js" adlı statik dosyanın URL'sini generasiya eder. Bu o deməkdir ki, Django bu kodu işlədərkən "files/js/home.js" adlı dosyanın URL'sini yaradacaq və bu URL vasitəsilə JavaScript faylını veb səhifəyə əlavə edəcəkdir. Yəni biz bu kodu əlavə etdikdən sonra veb səhifənizdə "home.js" adlı bir JavaScript faylı əlavə edilmiş olacaqdır.

#! "home.js" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verər deyə, hər ehtimal bura əlavə etdim.

#* Bunların hamısın belə yazdıqdan sonra, 

#* "http://127.0.0.1:8000/user" və "http://127.0.0.1:8000/user/index" ünvanına daxil olduqda "index.html" adlı bir səhifə göstəriləcəkdir. Yəni bizə görünən yazı artıq "home page" deyil, "index.html"dakı "Homepage" və "base.html" adlı faylın içərisindəki "ul" və "li" elementləri ilə yaratdığımız "Homepage" və "Blogs" adlı linklər olacaqdır. Əlavə olaraq "http://127.0.0.1:8000/user" və "http://127.0.0.1:8000/user/index" ünvanına daxil olduqda səhifənin başlığında "Homepage | MyProject" yazısı olacaqdır. Bu yazı da "base.html" adlı faylın içərisindəki "title" elementinin içərisindəki "{% block title %} {%endblock%} | MyProject" kodu ilə yaradılmışdır. Yəni "index.html" adlı faylın içərisindəki "{% block title %} Homepage {% endblock %}" kodu ilə "Homepage" yazısı yaradılmışdır və bu yazı "base.html" adlı faylın içərisindəki "title" elementinin içərisindəki "{% block title %} {%endblock%} | MyProject" kodu ilə birləşdirilərək "Homepage | MyProject" yazısı yaradılmışdır. Əlavə olaraq "http://127.0.0.1:8000/user" və "http://127.0.0.1:8000/user/index" ünvanlarına daxil olduqda veb səhifənin arxa plan rəngi mavi olacaqdır. Bu da "base.html" adlı faylın içərisindəki "{% load static %}" kodu ilə yüklənmiş "style.css" adlı faylın içərisindəki "body {background-color: blue;}" kodu ilə yaradılmışdır və bu dəfə yalnız bu səhifədə yəni ana səhifə olan "index.html" adlı faylda "python_django.jpg" adlı bir şəkil görünəcəkdir və bu şəkil 500 piksel enində, 300 piksel hündürlüyündə olacaqdır. Amma bu dəfə biz qovluğu xaricdə yaratdıq və bu qovluğun içərisində "css" adlı bir qovluq yaratdıq və bu qovluğun içərisində "style.css" adlı bir fayl yaratdıq. Səhifələrin arxa fon rəngi burdan dəyişdi. Və bu dəfə biz "index.html" adlı faylın görünüşünü "home.css" adlı faylın içərisindəki kodlarla dəyişdik. Yəni "index.html" adlı faylın içərisindəki "body" elementinin içərisindəki bütün elementləri çevik qutu (flexbox) strukturuna gətirdik, həmçinin daxildəki elementləri həm üfüqi (justify-content: center), həm də şaquli (align-items: center) olaraq mərkəzə doğru ortaladıq. Yəni bu kodu əlavə etdikdən sonra veb səhifənizin əsas məzmunu tam mərkəzdə qərarlaşmış olacaqdır. Amma bu dəfə biz "bootstrap" istifadə etdik deyə yazıların şrifti "bootstrap"un içərisindəki şriftə çevrilmiş olacaqdır. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki yazıların şrifti "bootstrap"un içərisindəki şriftə çevrilmiş olacaqdır.

#* "http://127.0.0.1:8000/user/blogs" ünvanına daxil olduqda "blog.html" adlı bir səhifə göstəriləcəkdir. Yəni bizə görünən yazı artıq "Blogs" deyil, "blog.html"dakı "Blogs" olacaqdır. Yəni bizə görünən yazı artıq "Blogs" deyil, "blog.html"dakı "Blogs" və "base.html" adlı faylın içərisindəki "ul" və "li" elementləri ilə yaratdığımız "Homepage" və "Blogs" adlı linklər olacaqdır. Əlavə olaraq "http://127.0.0.1:8000/user/blogs" ünvanına daxil olduqda səhifənin başlığında "Blogs | MyProject" yazısı olacaqdır. Bu yazı da "base.html" adlı faylın içərisindəki "title" elementinin içərisindəki "{% block title %} {%endblock%} | MyProject" kodu ilə yaradılmışdır. Yəni "blog.html" adlı faylın içərisindəki "{% block title %} Blogs {% endblock %}" kodu ilə "Blogs" yazısı yaradılmışdır və bu yazı "base.html" adlı faylın içərisindəki "title" elementinin içərisindəki "{% block title %} {%endblock%} | MyProject" kodu ilə birləşdirilərək "Blogs | MyProject" yazısı yaradılmışdır. Əlavə olaraq "http://127.0.0.1:8000/user/blogs" ünvanına daxil olduqda veb səhifənin arxa plan rəngi mavi olacaqdır. Bu da "base.html" adlı faylın içərisindəki "{% load static %}" kodu ilə yüklənmiş "style.css" adlı faylın içərisindəki "body {background-color: blue;}" kodu ilə yaradılmışdır. Amma bu dəfə biz qovluğu xaricdə yaratdıq və bu qovluğun içərisində "css" adlı bir qovluq yaratdıq və bu qovluğun içərisində "style.css" adlı bir fayl yaratdıq. Səhifələrin arxa fon rəngi burdan dəyişdi. Və bu dəfə biz "blog.html" adlı faylın görünüşünü "style.css" adlı faylın içərisindəki kodlarla dəyişdik. Yəni "blog.html" adlı faylın içərisindəki "h1" elementinin rəngini ağ (white) etdik, şrift ölçüsünü 40 piksel (font-size: 40px) etdik və altına qırmızı (red) rəngdə 1 piksel qalınlığında bir xətt (border-bottom: 1px solid red) əlavə etdik. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki "h1" elementlerinin mətn rəngi ağ olacaq, şrift ölçüsü 40 piksel olacaq və altlarında qırmızı rəngdə bir xətt görünəcəkdir.

#* "http://127.0.0.1:8000/user/blogs/1" və "http://127.0.0.1:8000/user/blogs/5" və s. ünvanlarına daxil olduqda isə "blog-details.html" adlı bir səhifə göstəriləcəkdir. Yəni bizə görünən yazı artıq "blog details 1" və "blog details 5" və s. deyil, "blog-details.html"dakı "Blogs Details 1" və "Blogs Details 5" və s. Həmçinin "base.html" adlı faylın içərisindəki "ul" və "li" elementləri ilə yaratdığımız "Homepage" və "Blogs" adlı linklər olacaqdır. Əlavə olaraq "http://127.0.0.1:8000/user/blogs/1" və "http://127.0.0.1:8000/user/blogs/5" və s. ünvanlarına daxil olduqda səhifənin başlığında "Blog Details | MyProject" yazısı olacaqdır. Bu yazı da "base.html" adlı faylın içərisindəki "title" elementinin içərisindəki "{% block title %} {%endblock%} | MyProject" kodu ilə yaradılmışdır. Yəni "blog-details.html" adlı faylın içərisindəki "{% block title %} Blog Details {% endblock %}" kodu ilə "Blog Details" yazısı yaradılmışdır və bu yazı "base.html" adlı faylın içərisindəki "title" elementinin içərisindəki "{% block title %} {%endblock%} | MyProject" kodu ilə birləşdirilərək "Blog Details | MyProject" yazısı yaradılmışdır. Əlavə olaraq "http://127.0.0.1:8000/user/blogs/1" və "http://127.0.0.1:8000/user/blogs/5" və s. ünvanlarına daxil olduqda veb səhifənin arxa plan rəngi mavi olacaqdır. Bu da "base.html" adlı faylın içərisindəki "{% load static %}" kodu ilə yüklənmiş "style.css" adlı faylın içərisindəki "body {background-color: blue;}" kodu ilə yaradılmışdır. Amma bu dəfə biz qovluğu xaricdə yaratdıq və bu qovluğun içərisində "css" adlı bir qovluq yaratdıq və bu qovluğun içərisində "style.css" adlı bir fayl yaratdıq. Səhifələrin arxa fon rəngi burdan dəyişdi. Və bu dəfə biz "blog-details.html" adlı faylın görünüşünü "style.css" adlı faylın içərisindəki kodlarla dəyişdik. Yəni "blog-details.html" adlı faylın içərisindəki "h1" elementinin rəngini ağ (white) etdik, şrift ölçüsünü 40 piksel (font-size: 40px) etdik və altına qırmızı (red) rəngdə 1 piksel qalınlığında bir xətt (border-bottom: 1px solid red) əlavə etdik. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki "h1" elementlerinin mətn rəngi ağ olacaq, şrift ölçüsü 40 piksel olacaq və altlarında qırmızı rəngdə bir xətt görünəcəkdir.


#^ Hələlik ancaq "index.html" faylına özəl "bootstrap" faylı əlavə etdik. Amma istəsək "blog.html" və "blog-details.html" adlı fayllara da özəl "bootstrap" faylları əlavə edə bilərik. Yəni "blog.html" adlı fayla "blog-bootstrap.css" adlı bir "bootstrap" faylı əlavə edə bilərik və "blog-details.html" adlı fayla da "blog-details-bootstrap.css" adlı bir "bootstrap" faylı əlavə edə bilərik. Hər bir səhifəyə özünə məxsus bir "bootstrap" faylı əlavə edə bilərik.









#! https://getbootstrap.com/docs/5.3/getting-started/introduction/ - Bu linkə daxil olaraq "bootstrap" kitabxanasının nə olduğunu, necə istifadə edildiyini və hansı xüsusiyyətlərə malik olduğunu öyrənə bilərsiniz. Bu linkdə "bootstrap" kitabxanasının əsas xüsusiyyətləri, quraşdırılması, istifadə qaydaları və nümunələri haqqında məlumatlar verilmişdir. Bu linkə daxil olaraq "bootstrap" kitabxanasının nə olduğunu, necə istifadə edildiyini və hansı xüsusiyyətlərə malik olduğunu öyrənə bilərsiniz. Bu linkdə "bootstrap" kitabxanasının əsas xüsusiyyətləri, quraşdırılması, istifadə qaydaları və nümunələri haqqında məlumatlar verilmişdir.


#! https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/css/bootstrap.min.css - Bu link, "bootstrap" kitabxanasının 5.3.8 versiyasının minified (sıxılmış) CSS faylını göstərir. Bu linki istifadə edərək "bootstrap"un CSS faylını layihənizə əlavə edə bilərsiniz.


#! https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/js/bootstrap.bundle.min.js - Bu link, "bootstrap" kitabxanasının 5.3.8 versiyasının minified (sıxılmış) JavaScript faylını göstərir. Bu linki istifadə edərək "bootstrap"un JavaScript faylını layihənizə əlavə edə bilərsiniz.


# *******************************


#& 15) Bootstrap ile Dizayn verərək səhifəmizi gözəlləşdirək.

#^ 1) Bunları yazmamışdan öncə "base.html"da " <!-- & 9) Öncə yaratdığımız ana qovluq olan "myproject" adlı qovluğun içərisində "templates" adlı bir qovluq yaratmalıyıq. --> " bu hissəyə aid olanı deaktiv edirik. Amma " {% block content %} {% endblock %} " bu hissəni saxlayırıq hələki silmirik.

#^ 2) Daha sonra "index.html"da " <!--& 12) Bu dəfə ana qovluq olan "myproject" adlı qovluğun içərisində yox bu çölündə "static" adlı bir qovluq yaradaq səhifələrin arxa-fon rəngini dəyişək va ana səhifəyə yəni "index.html"a ordan bir şəkil əlavə edək. --> " və " <!--& 13) Hər bir səhifənin özünə bir "css" faylı əlavə edək. --> " bu hissəyə aid olanı deaktiv edirik.

#^ 3) Ardınca "myproject" adlı əsas qovluğun içərisində "myapp" adlı qovluğun içərisində olan "templates" adlı bir qovluq var idi. Bu qovluğun içərisində "templates_myapp" adlı bir qovluq var idi. Bu qovluğun içərisində isə "css" adlı bir qovluq var idi. Bu qovluğun içərisində "home.css" adlı bir fayl var. O faylında " /*& 13) Hər bir səhifənin özünə bir "css" faylı əlavə edək. */ " u hissəyə aid olanı deaktiv edirik. Yəni ümumi deaktiv edirik elə.

#? 1) Yuxarıdakıları etdikdən sonra "https://getbootstrap.com/docs/5.3/components/navbar/" ünvanında yerləşən "navbar" adlı komponentin içərisində olan bir "navbar" nümunəsini seçirik.

#? 2) Sonra "myproject" adlı əsas qovluğun içərisində "templates" adlı qovluğun içərisində "base.html" adlı bir fayl var idi. O faylın öncə "nav" hissəsi üçün aşağıdakı kodları yazırıq:

#  <nav class="navbar navbar-dark bg-primary navbar-expand-lg">
#         <div class="container">
#             <a class="navbar-brand" href="">Blogapp</a>
#             <ul class="navbar-nav me-auto">
#                 <li class="nav-item">
#                     <a class="nav-link" href="">Home</a>
#                 </li>
#                 <li class="nav-item">
#                     <a class="nav-link" href="">Blogs</a>
#                 </li>
#             </ul>
#         </div>
#     </nav>

#? 1) " <nav class="navbar navbar-dark bg-primary navbar-expand-lg"> " - Burda neylədik? Bu kod, HTML-də bir naviqasiya çubuğu (navbar) yaratmaq üçün istifadə olunur. "nav" elementi, naviqasiya çubuğunu təyin edir. "class="navbar navbar-dark bg-primary navbar-expand-lg"" hissəsi isə bu naviqasiya çubuğunun "bootstrap"un "navbar" komponentinin tərkib hissəsi olduğunu göstərir. "navbar-dark" sinifi, naviqasiya çubuğunun qaranlıq bir tema ilə görünməsini təmin edər. "bg-primary" sinifi, naviqasiya çubuğunun arxa plan rəngini "bootstrap"un əsas rəngi olan mavi edər. "navbar-expand-lg" sinifi isə naviqasiya çubuğunun geniş ekranlarda genişlənməsini təmin edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdə mavi arxa planlı və qaranlıq temalı bir naviqasiya çubuğu görünəcəkdir.

#? 2) " <div class="container"> " - Burda neylədik? Bu kod, HTML-də bir konteyner (container) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="container"" hissəsi isə bu bölmənin "bootstrap"un "container" sinifinə aid olduğunu göstərir. "container" sinifi, içərisindəki məzmunu mərkəzləşdirir və genişliyini müəyyən bir maksimuma qədər məhdudlaşdırır. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki məzmun mərkəzləşdirilmiş və genişliyi müəyyən bir maksimuma qədər məhdudlaşdırılmış olacaqdır.

#? 3) " <a class="navbar-brand" href="">Blogapp</a> " - Burda neylədik? Bu kod, HTML-də bir bağlantı (link) elementi yaratmaq üçün istifadə olunur. "a" elementi, bir bağlantı yaratmaq üçün istifadə olunur. "class="navbar-brand"" hissəsi isə bu bağlantının "bootstrap"un "navbar-brand" sinifinə aid olduğunu göstərir. "navbar-brand" sinifi, naviqasiya çubuğunda markanın (brand) adını göstərmək üçün istifadə olunur. "href=""" hissəsi isə bu bağlantının hara yönləndiriləcəyini müəyyən edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdə naviqasiya çubuğunda "Blogapp" adlı bir bağlantı görünəcəkdir.

#? 4) " <ul class="navbar-nav me-auto"> " - Burda neylədik? Bu kod, HTML-də bir sıralanmamış siyahı (unordered list) elementi yaratmaq üçün istifadə olunur. "ul" elementi, bir sıralanmamış siyahı yaratmaq üçün istifadə edilir. "class="navbar-nav me-auto"" hissəsi isə bu siyahının "bootstrap"un "navbar-nav" sinifinə ve "me-auto" sinifinə aid olduğunu göstərir. "navbar-nav" sinifi, naviqasiya çubuğunda bir siyahı yaratmaq üçün istifadə edilir. "me-auto" sinifi ise siyahının sağa hizalanmasını təmin edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdə naviqasiya çubuğunda sağa hizalanmış bir sıralanmamış siyahı görünəcəkdir.

#? 5) " <li class="nav-item"> " - Burda neylədik? Bu kod, HTML-də bir siyahı elementi (list item) yaratmaq üçün istifadə edilir. "li" elementi, bir siyahı elementi yaratmaq üçün istifadə edilir. "class="nav-item"" hissəsi isə bu siyahının "bootstrap"un "nav-item" sinifinə aid olduğunu göstərir. "nav-item" sinifi, naviqasiya çubuğunda bir siyahı elementi yaratmaq üçün istifadə edilir. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdə naviqasiya çubuğunda bir siyahı elementi görünəcəkdir.

#? 6) " <a class="nav-link" href="">Home</a> " - Burda neylədik? Bu kod, HTML-də bir bağlantı (link) elementi yaratmaq üçün istifadə edilir. "a" elementi, bir bağlantı yaratmaq üçün istifadə edilir. "class="nav-link"" hissəsi isə bu bağlantının "bootstrap"un "nav-link" sinifinə aid olduğunu göstərir. "nav-link" sinifi, naviqasiya çubuğunda bir bağlantı yaratmaq üçün istifadə edilir. "href=""" hissəsi isə bu bağlantının hara yönləndiriləcəyini müəyyən edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdə naviqasiya çubuğunda "Home" adlı bir bağlantı görünəcəkdir.

#? 7) " </li> " - Burda neylədik? "class"ı "nav-item" olan birinci "li" elementini bağladıq.

#? 8) " <li class="nav-item"> " - Burda neylədik? Bu kod, HTML-də bir siyahı elementi (list item) yaratmaq üçün istifadə edilir. "li" elementi, bir siyahı elementi yaratmaq üçün istifadə edilir. "class="nav-item"" hissəsi isə bu siyahının "bootstrap"un "nav-item" sinifinə aid olduğunu göstərir. "nav-item" sinifi, naviqasiya çubuğunda bir siyahı elementi yaratmaq üçün istifadə edilir. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdə naviqasiya çubuğunda bir siyahı elementi görünəcəkdir.

#? 9) " </li> " - Burda neylədik? "class"ı "nav-item" olan ikini "li" elementini bağladıq.

#? 10) " </ul> " - Burda neylədik? "class"ı "navbar-nav me-auto" olan "ul" elementini bağladıq.

#? 11) " </div> " -  Burda neylədik? "class"ı "container" olan "div" elementini bağladıq.

#? 12) " </nav> " -  Burda neylədik? "class"ı "navbar navbar-dark bg-primary navbar-expand-lg" olan "nav" elementini bağladıq.

#! "base.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 3) Sonra "https://getbootstrap.com/docs/5.3/components/card/" ünvanında yerləşən "card" adlı komponentin içərisində olan bir "card" nümunəsini seçirik.

#? 4) Sonra "myproject" adlı əsas qovluğun içərisində "templates" adlı qovluğun içərisində "base.html" adlı bir fayl var idi. O faylın öncə "container" hissəsi üçün aşağıdakı kodları yazırıq:

#  <div class="container mt-3">
#         <div class="row">
#             <div class="col-3">
#                 <div class="list-group">
#                     <a class="list-group-item list-group-item-action" href="#">Proqramlaşdırma</a>
#                     <a class="list-group-item list-group-item-action" href="#">Veb Proqramlaşdırma</a>
#                     <a class="list-group-item list-group-item-action" href="#">Mobil Proqramlaşdırma</a>
#                 </div>
#             </div>
#             <div class="col-9">
#                 <div class="card mb-3">
#                     <div class="row">
#                         <div class="col-md-3">
#                             <img src="{% static 'images/all.jpeg' %}" alt="all_web_programer" class="img-fluid">
#                         </div>
#                         <div class="col-md-9">
#                             <div class="card-body">
#                                 <h5 class="card-title">Tam Veb Proqramlaşdırma Kursu</h5>
#                                 <p class="card-text">Lorem ipsum dolor sit amet consectetur adipisicing elit. Ipsam, saepe.</p>
#                             </div>
#                         </div>
#                     </div>
#                 </div>
#                 <div class="card mb-3">
#                     <div class="row">
#                         <div class="col-md-3">
#                             <img src="{% static 'images/python.jpeg' %}" alt="python" class="img-fluid">
#                         </div>
#                         <div class="col-md-9">
#                             <div class="card-body">
#                                 <h5 class="card-title">Python</h5>
#                                 <p class="card-text">Lorem ipsum dolor sit amet consectetur adipisicing elit. Ipsam, saepe.</p>
#                             </div>
#                         </div>
#                     </div>
#                 </div>
#                 <div class="card mb-3">
#                     <div class="row">
#                         <div class="col-md-3">
#                             <img src="{% static 'images/javascript.jpeg' %}" alt="javascript" class="img-fluid">
#                         </div>
#                         <div class="col-md-9">
#                             <div class="card-body">
#                                 <h5 class="card-title">JavaScript</h5>
#                                 <p class="card-text">Lorem ipsum dolor sit amet consectetur adipisicing elit. Ipsam, saepe.</p>
#                             </div>
#                         </div>
#                     </div>
#                 </div>
#                 <div class="card mb-3">
#                     <div class="row">
#                         <div class="col-md-3">
#                             <img src="{% static 'images/react.jpeg' %}" alt="react" class="img-fluid">
#                         </div>
#                         <div class="col-md-9">
#                             <div class="card-body">
#                                 <h5 class="card-title">React</h5>
#                                 <p class="card-text">Lorem ipsum dolor sit amet consectetur adipisicing elit. Ipsam, saepe.</p>
#                             </div>
#                         </div>
#                     </div>
#                 </div>
#             </div>
#         </div>
#     </div>

#? 1) " <div class="container mt-3"> " - Burda neylədik? Bu kod, HTML-də bir konteyner (container) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="container mt-3"" hissəsi isə bu bölmənin "bootstrap"un "container" sinifinə ve "mt-3" sinifinə aid olduğunu göstərir. "container" sinifi, içərisindəki məzmunu mərkəzləşdirir və genişliyini müəyyən bir maksimuma qədər məhdudlaşdırır. "mt-3" sinifi isə bu bölmənin üstündə 3 vahid boşluq (margin-top) əlavə edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki məzmun mərkəzləşdirilmiş və genişliyi müəyyən bir maksimuma qədər məhdudlaşdırılmış olacaqdır və bu bölmənin üstündə 3 vahid boşluq olacaqdır.

#? 2) " <div class="row"> " - Burda neylədik? Bu kod, HTML-də bir sıra (row) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="row"" hissəsi isə bu bölmənin "bootstrap"un "row" sinifinə aid olduğunu göstərir. "row" sinifi, içərisindəki sütunların (columns) düzgün hizalanmasını təmin edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki sütunlar düzgün hizalanmış olacaqdır.

#? 3) " <div class="col-3"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-3"" hissəsi isə bu bölmənin "bootstrap"un "col-3" sinifinə aid olduğunu göstərir. "col-3" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sisteminde 3 sütun genişliyində olduğunu göstərir. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə genişliyi 3 sütun olacaqdır.

#? 4) " <div class="list-group"> " - Burda neylədik? Bu kod, HTML-də bir siyahı qrupu (list group) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="list-group"" hissəsi isə bu bölmənin "bootstrap"un "list-group" sinifinə aid olduğunu göstərir. "list-group" sinifi, bir siyahı qrubu yaratmaq üçün istifadə edilir və içindəki elementləri müəyyən bir stil (üslub) ilə göstərir. Yəni, bu kodu əlavə etdikdən sonra veb-səhifənizdə xüsusi bir stilə malik siyahı qrupu (list group) görünəcəkdir.

#? 5) " <a class="list-group-item list-group-item-action" href="#">Proqramlaşdırma</a> " - Burda neylədik? Bu kod, HTML-də bir bağlantı (link) elementi yaratmaq üçün istifadə olunur. "a" elementi, bir bağlantı yaratmaq üçün istifadə edilir. "class="list-group-item list-group-item-action"" hissəsi isə bu bağlantının "bootstrap"un "list-group-item" sinfinə və "list-group-item-action" sinfinə aid olduğunu göstərir. "list-group-item" sinfi siyahı elementi (list item) yaratmaq üçün istifadə olunur və xüsusi bir stil (üslub) təmin edir. "list-group-item-action" sinfi isə bu elementin kliklənə bilən (clickable) olduğunu bildirir və kursorla üzərinə gəldikdə (hover) vizual bir effekt yaradır. "href="#"" hissəsi isə bu keçidin (linkin) hara yönləndiriləcəyini təyin edir; burada "#" işarəsinin istifadə edilməsi keçidin eyni səhifədə qalmasını təmin edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə xüsusi stilə malik və kliklənə bilən bir keçid görünəcəkdir.

#? 6) " <a class="list-group-item list-group-item-action" href="#">Veb Proqramlaşdırma</a>" - Burda neylədik? Bu kod, HTML-də bir bağlantı (link) elementi yaratmaq üçün istifadə olunur. "a" elementi, bir bağlantı yaratmaq üçün istifadə edilir. "class="list-group-item list-group-item-action"" hissəsi isə bu bağlantının "bootstrap"un "list-group-item" sinfinə və "list-group-item-action" sinfinə aid olduğunu göstərir. "list-group-item" sinfi siyahı elementi (list item) yaratmaq üçün istifadə olunur və xüsusi bir stil (üslub) təmin edir. "list-group-item-action" sinfi isə bu elementin kliklənə bilən (clickable) olduğunu bildirir və kursorla üzərinə gəldikdə (hover) vizual bir effekt yaradır. "href="#"" hissəsi isə bu keçidin (linkin) hara yönləndiriləcəyini təyin edir; burada "#"" işarəsinin istifadə edilməsi keçidin eyni səhifədə qalmasını təmin edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə xüsusi stilə malik və kliklənə bilən bir keçid görünəcəkdir.

#? 7) " <a class="list-group-item list-group-item-action" href="#">Mobil Proqramlaşdırma</a>" - Burda neylədik? Bu kod, HTML-də bir bağlantı (link) elementi yaratmaq üçün istifadə olunur. "a" elementi, bir bağlantı yaratmaq üçün istifadə edilir. "class="list-group-item list-group-item-action"" hissəsi isə bu bağlantının "bootstrap"un "list-group-item" sinfinə və "list-group-item-action" sinfinə aid olduğunu göstərir. "list-group-item" sinfi siyahı elementi (list item) yaratmaq üçün istifadə olunur və xüsusi bir stil (üslub) təmin edir. "list-group-item-action" sinfi isə bu elementin kliklənə bilən (clickable) olduğunu bildirir və kursorla üzərinə gəldikdə (hover) vizual bir efekt yaradır. "href="#"" hissəsi isə bu keçidin (linkin) hara yönləndiriləcəyini təyin edir; burada "#"" işarəsinin istifadə edilməsi keçidin eyni səhifədə qalmasını təmin edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə xüsusi stilə malik və kliklənə bilən bir keçid görünəcəkdir.

#? 8) " </div> " - Burda neylədik? "class"ı "list-group" olan "div" elementini bağladıq.

#? 9) " </div> " - Burda neylədik? "class"ı "col-3" olan "div" elementini bağladıq.

#? 10) " <div class="col-9"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-9"" hissəsi isə bu bölmənin "bootstrap"un "col-9" sinifinə aid olduğunu göstərir. "col-9" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sisteminde 9 sütun genişliyində olduğunu göstərir. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə genişliyi 9 sütun olacaqdır.

#? 11) " <div class="card mb-3"> " - Burda neylədik? Bu kod, HTML-də bir kart (card) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card mb-3"" hissəsi isə bu bölmənin "bootstrap"un "card" sinifinə və "mb-3" sinfinə aid olduğunu göstərir. card sinfi bir kart komponenti yaratmaq üçün istifadə olunur və daxilindəki elementləri xüsusi bir stil (üslub) ilə göstərir. "mb-3" sinfi isə bu blokun (bölmənin) alt hissəsinə 3 vahidlik boşluq (margin-bottom) əlavə edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə xüsusi stilə malik bir kart görünəcək və bu kartın altında 3 vahidlik boşluq buraxılacaqdır.

#? 12) " <div class="row"> " - Burda neylədik? Bu kod, HTML-də bir sıra (row) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="row"" hissəsi isə bu bölmənin "bootstrap"un "row" sinifinə aid olduğunu göstərir. "row" sinifi, içərisindəki sütunların (columns) düzgün hizalanmasını təmin edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki sütunlar düzgün hizalanmış olacaqdır.

#? 13) " <div class="col-md-3"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-3"" hissəsi isə bu bölmənin "bootstrap"un "col-md-3" sinifinə aid olduğunu göstərir. "col-md-3" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 3 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 3 sütun olacaq şəkildə hizalanacaqdır.

#? 14) " <img src="{% static 'images/all.jpeg' %}" alt="all_web_programer" class="img-fluid"> " - Burda neylədik? Bu kod, HTML-də bir şəkil (image) elementi yaratmaq üçün istifadə olunur. "<img>"" elementi səhifəyə şəkil yerləşdirmək üçün istifadə edilir. "src="{% static 'images/all.jpeg' %}"" hissəsi bu şəklin mənbəyini (yerini) təyin edir və Django-nun statik faylları idarəetmə sistemindən istifadə edərək "images/all.jpeg" faylını yükləyir. "alt="all_web_programer""" hissəsi şəklin alternativ mətnini bildirir; bu mətn şəkil yüklənmədikdə və ya əlilliyi olan şəxslərin ekranoxuyucu (accessibility) proqramları tərəfindən istifadə olunur. "class="img-fluid"" hissəsi isə bu şəklin Bootstrap-ın "img-fluid" sinfinə aid olduğunu göstərir; bu sinif şəklin yerləşdiyi konteynerin (blokun) genişliyinə uyğun olaraq avtomatik ölçüləndirilməsini (responsivliyini) təmin edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə "images/all.jpeg" faylındakı şəkil görünəcək və həmin şəkil yerləşdiyi blokun genişliyinə görə avtomatik olaraq formalaşacaqdır.

#? 15) " </div> " - Burda neylədik? "class"ı "col-md-3" olan "div" elementini bağladıq.

#? 16) " <div class="col-md-9"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-9"" hissəsi isə bu bölmənin "bootstrap"un "col-md-9" sinifinə aid olduğunu göstərir. "col-md-9" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 9 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 9 sütun olacaq şəkildə hizalanacaqdır.

#? 17) " <div class="card-body"> " - Burda neylədik? Bu kod, HTML-də bir kartın (card) içərisindəki məzmunu (content) yerləşdirmək üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card-body"" hissəsi isə bu bölmənin "bootstrap"un "card-body" sinifinə aid olduğunu göstərir. "card-body" sinifi, bir kartın içərisindəki məzmunu xüsusi bir stil (üslub) ilə göstərir və kartın əsas hissəsini təşkil edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdəki bu bölmə kartın içərisindəki məzmunu xüsusi bir stil ilə göstərəcəkdir.

#? 18) " <h5 class="card-title">Tam Veb Proqramlaşdırma Kursu</h5> " - Burda neylədik? Bu kod, HTML-də bir başlıq (heading) elementi yaratmaq üçün istifadə olunur. "h5" elementi, bir başlıq yaratmaq üçün istifadə olunur və çox vaxt alt başlıqlar üçün üstünlük verilir. "class="card-title"" hissəsi isə bu başlığın Bootstrap-ın "card-title" sinfinə aid olduğunu göstərir. "card-title" sinfi kart daxilindəki başlığı xüsusi bir stil (üslub) ilə göstərmək üçün istifadə edilir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə "Tam Veb Proqramlaşdırma Kursu" mətni, kartın daxili başlığı olaraq xüsusi bir dizaynla görünəcəkdir.

#? 19) " <p class="card-text">Lorem ipsum dolor sit amet consectetur adipisicing elit. Ipsam, saepe.</p> " - Burda neylədik? Bu kod, HTML-də bir paraqraf (paragraph) elementi yaratmaq üçün istifadə olunur. "p" elementi, bir paraqraf yaratmaq üçün istifadə olunur. "class="card-text"" hissəsi isə bu paraqrafın Bootstrap-ın card-text sinfinə aid olduğunu göstərir. "card-text" sinfi kart daxilindəki mətni xüsusi bir stil (dizayn) ilə göstərmək üçün istifadə edilir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə "Lorem ipsum dolor sit amet consectetur adipisicing elit. Ipsam, saepe." mətni, kartın daxili mətni olaraq xüsusi bir tərtibatla görünəcəkdir.

#? 20) " </div> " - Burda neylədik? "class"ı "card-body" olan "div" elementini bağladıq.

#? 21) " </div> " - Burda neylədik? "class"ı "col-md-9" olan "div" elementini bağladıq.

#? 22) " </div> " - Burda neylədik? "class"ı "row" olan "div" elementini bağladıq.

#? 23) " </div> " - Burda neylədik? "class"ı "card mb-3" olan "div" elementini bağladıq.

#? 24) " <div class="card mb-3"> " - Burda neylədik? Bu kod, HTML-də bir kart (card) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card mb-3"" hissəsi isə bu bölmənin "bootstrap"un "card" sinifinə və "mb-3" sinfinə aid olduğunu göstərir. "card" sinfi bir kart komponenti yaratmaq üçün istifadə olunur və daxilindəki elementləri xüsusi bir stil (üslub) ilə göstərir. "mb-3" sinfi isə bu blokun (bölmənin) alt hissəsinə 3 vahidlik boşluq (margin-bottom) əlavə edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə xüsusi stilə malik bir kart görünəcək və bu kartın altında 3 vahidlik boşluq buraxılacaqdır.

#? 25) " <div class="row"> " - Burda neylədik? Bu kod, HTML-də bir sıra (row) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="row"" hissəsi isə bu bölmənin "bootstrap"un "row" sinifinə aid olduğunu göstərir. "row" sinifi, içərisindəki sütunların (columns) düzgün hizalanmasını təmin edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki sütunlar düzgün hizalanmış olacaqdır.

#? 26) " <div class="col-md-3">" - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-3"" hissəsi isə bu bölmənin "bootstrap"un "col-md-3" sinifinə aid olduğunu göstərir. "col-md-3" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 3 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 3 sütun olacaq şəkildə hizalanacaqdır.

#? 27) " <img src="{% static 'images/python.jpeg' %}" alt="python" class="img-fluid">" - Burda neylədik? Bu kod, HTML-də bir şəkil (image) elementi yaratmaq üçün istifadə olunur. "<img>"" elementi səhifəyə şəkil yerləşdirmək üçün istifadə edilir. "src="{% static 'images/python.jpeg' %}"" hissəsi bu şəklin mənbəyini (yerini) təyin edir və Django-nun statik faylları idarəetmə sistemindən istifadə edərək "images/python.jpeg" faylını yükləyir. "alt="python"" hissəsi şəklin alternativ mətnini bildirir; bu mətn şəkil yüklənmədikdə və ya əlilliyi olan şəxslərin ekranoxuyucu (accessibility) proqramları tərəfindən istifadə olunur. "class="img-fluid"" hissəsi isə bu şəklin Bootstrap-ın "img-fluid" sinfinə aid olduğunu göstərir; bu sinif şəklin yerləşdiyi konteynerin (blokun) genişliyinə uyğun olaraq avtomatik ölçüləndirilməsini (responsivliyini) təmin edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə "images/python.jpeg" faylındakı şəkil görünəcək və həmin şəkil yerləşdiyi blokun genişliyinə görə avtomatik olaraq formalaşacaqdır.

#? 28) " </div> " - Burda neylədik? "class"ı "col-md-3" olan "div" elementini bağladıq.

#? 29) " <div class="col-md-9"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-9"" hissəsi isə bu bölmənin "bootstrap"un "col-md-9" sinifinə aid olduğunu göstərir. "col-md-9" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 9 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 9 sütun olacaq şəkildə hizalanacaqdır.

#? 30) " <div class="card-body"> " - Burda neylədik? Bu kod, HTML-də bir kartın (card) içərisindəki məzmunu (content) yerləşdirmək üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card-body"" hissəsi isə bu bölmənin "bootstrap"un "card-body" sinifinə aid olduğunu göstərir. "card-body" sinifi, bir kartın içərisindəki məzmunu xüsusi bir stil (üslub) ilə göstərir və kartın əsas hissəsini təşkil edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdəki bu bölmə kartın içərisindəki məzmunu xüsusi bir stil ilə göstərəcəkdir.

#? 31) " <h5 class="card-title">Python</h5> " - Burda neylədik? Bu kod, HTML-də bir başlıq (heading) elementi yaratmaq üçün istifadə olunur. "h5" elementi, bir başlıq yaratmaq üçün istifadə olunur və çox vaxt alt başlıqlar üçün üstünlük verilir. "class="card-title"" hissəsi isə bu başlığın Bootstrap-ın "card-title" sinfinə aid olduğunu göstərir. "card-title" sinfi kart daxilindəki başlığı xüsusi bir stil (üslub) ilə göstərmək üçün istifadə edilir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə "Python" mətni, kartın daxili başlığı olaraq xüsusi bir dizaynla görünəcəkdir.

#? 32) " <p class="card-text">Lorem ipsum dolor sit amet consectetur adipisicing elit. Ipsam, saepe.</p> " - Burda neylədik? Bu kod, HTML-də bir paraqraf (paragraph) elementi yaratmaq üçün istifadə olunur. "p" elementi, bir paraqraf yaratmaq üçün istifadə olunur. "class="card-text"" hissəsi isə bu paraqrafın Bootstrap-ın card-text sinfinə aid olduğunu göstərir. "card-text" sinfi kart daxilindəki mətni xüsusi bir stil (dizayn) ilə göstərmək üçün istifadə edilir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə "Lorem ipsum dolor sit amet consectetur adipisicing elit. Ipsam, saepe." mətni, kartın daxili mətni olaraq xüsusi bir tərtibatla görünəcəkdir.

#? 33) " </div> " - Burda neylədik? "class"ı "card-body" olan "div" elementini bağladıq.

#? 34) " </div> " - Burda neylədik? "class"ı "col-md-9" olan "div" elementini bağladıq.

#? 35) " </div> " - Burda neylədik? "class"ı "row" olan "div" elementini bağladıq.

#? 36) " </div> " - Burda neylədik? "class"ı "card mb-3" olan "div" elementini bağladıq.

#? 37) " <div class="card mb-3"> " - Burda neylədik? Bu kod, HTML-də bir kart (card) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card mb-3"" hissəsi isə bu bölmənin "bootstrap"un "card" sinifinə və "mb-3" sinfinə aid olduğunu göstərir. "card" sinfi bir kart komponenti yaratmaq üçün istifadə olunur və daxilindəki elementləri xüsusi bir stil (üslub) ilə göstərir. "mb-3" sinfi isə bu blokun (bölmənin) alt hissəsinə 3 vahidlik boşluq (margin-bottom) əlavə edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə xüsusi stilə malik bir kart görünəcək və bu kartın altında 3 vahidlik boşluq buraxılacaqdır.

#? 38) " <div class="row"> " - Burda neylədik? Bu kod, HTML-də bir sıra (row) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="row"" hissəsi isə bu bölmənin "bootstrap"un "row" sinifinə aid olduğunu göstərir. "row" sinifi, içərisindəki sütunların (columns) düzgün hizalanmasını təmin edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki sütunlar düzgün hizalanmış olacaqdır.

#? 39) " <div class="col-md-3">" - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-3"" hissəsi isə bu bölmənin "bootstrap"un "col-md-3" sinifinə aid olduğunu göstərir. "col-md-3" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 3 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 3 sütun olacaq şəkildə hizalanacaqdır.

#? 40) " <img src="{% static 'images/javascript.jpeg' %}" alt="javascript" class="img-fluid">" - Burda neylədik? Bu kod, HTML-də bir şəkil (image) elementi yaratmaq üçün istifadə olunur. "<img>"" elementi səhifəyə şəkil yerləşdirmək üçün istifadə edilir. "src="{% static 'images/javascript.jpeg' %}"" hissəsi bu şəklin mənbəyini (yerini) təyin edir və Django-nun statik faylları idarəetmə sistemindən istifadə edərək "images/javascript.jpeg" faylını yükləyir. "alt="javascript"" hissəsi şəklin alternativ mətnini bildirir; bu mətn şəkil yüklənmədikdə və ya əlilliyi olan şəxslərin ekranoxuyucu (accessibility) proqramları tərəfindən istifadə olunur. "class="img-fluid"" hissəsi isə bu şəklin Bootstrap-ın "img-fluid" sinfinə aid olduğunu göstərir; bu sinif şəklin yerləşdiyi konteynerin (blokun) genişliyinə uyğun olaraq avtomatik ölçüləndirilməsini (responsivliyini) təmin edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə "images/javascript.jpeg" faylındakı şəkil görünəcək və həmin şəkil yerləşdiyi blokun genişliyinə görə avtomatik olaraq formalaşacaqdır.

#? 41) " </div> " - Burda neylədik? "class"ı "col-md-3" olan "div" elementini bağladıq.

#? 42) " <div class="col-md-9"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-9"" hissəsi isə bu bölmənin "bootstrap"un "col-md-9" sinifinə aid olduğunu göstərir. "col-md-9" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 9 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 9 sütun olacaq şəkildə hizalanacaqdır.

#? 43) " <div class="card-body"> " - Burda neylədik? Bu kod, HTML-də bir kartın (card) içərisindəki məzmunu (content) yerləşdirmək üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card-body"" hissəsi isə bu bölmənin "bootstrap"un "card-body" sinifinə aid olduğunu göstərir. "card-body" sinifi, bir kartın içərisindəki məzmunu xüsusi bir stil (üslub) ilə göstərir və kartın əsas hissəsini təşkil edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdəki bu bölmə kartın içərisindəki məzmunu xüsusi bir stil ilə göstərəcəkdir.

#? 44) " <h5 class="card-title">JavaScript</h5> " - Burda neylədik? Bu kod, HTML-də bir başlıq (heading) elementi yaratmaq üçün istifadə olunur. "h5" elementi, bir başlıq yaratmaq üçün istifadə olunur və çox vaxt alt başlıqlar üçün üstünlük verilir. "class="card-title"" hissəsi isə bu başlığın Bootstrap-ın "card-title" sinfinə aid olduğunu göstərir. "card-title" sinfi kart daxilindəki başlığı xüsusi bir stil (üslub) ilə göstərmək üçün istifadə edilir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə "JavaScript" mətni, kartın daxili başlığı olaraq xüsusi bir dizaynla görünəcəkdir.

#? 45) " <p class="card-text">Lorem ipsum dolor sit amet consectetur adipisicing elit. Ipsam, saepe.</p> " - Burda neylədik? Bu kod, HTML-də bir paraqraf (paragraph) elementi yaratmaq üçün istifadə olunur. "p" elementi, bir paraqraf yaratmaq üçün istifadə olunur. "class="card-text"" hissəsi isə bu paraqrafın Bootstrap-ın card-text sinfinə aid olduğunu göstərir. "card-text" sinfi kart daxilindəki mətni xüsusi bir stil (dizayn) ilə göstərmək üçün istifadə edilir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə "Lorem ipsum dolor sit amet consectetur adipisicing elit. Ipsam, saepe." mətni, kartın daxili mətni olaraq xüsusi bir tərtibatla görünəcəkdir.

#? 46) " </div> " - Burda neylədik? "class"ı "card-body" olan "div" elementini bağladıq.

#? 47) " </div> " - Burda neylədik? "class"ı "col-md-9" olan "div" elementini bağladıq.

#? 48) " </div> " - Burda neylədik? "class"ı "row" olan "div" elementini bağladıq.

#? 49) " </div> " - Burda neylədik? "class"ı "card mb-3" olan "div" elementini bağladıq.

#? 50) " <div class="card mb-3"> " - Burda neylədik? Bu kod, HTML-də bir kart (card) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card mb-3"" hissəsi isə bu bölmənin "bootstrap"un "card" sinifinə və "mb-3" sinfinə aid olduğunu göstərir. "card" sinfi bir kart komponenti yaratmaq üçün istifadə olunur və daxilindəki elementləri xüsusi bir stil (üslub) ilə göstərir. "mb-3" sinfi isə bu blokun (bölmənin) alt hissəsinə 3 vahidlik boşluq (margin-bottom) əlavə edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə xüsusi stilə malik bir kart görünəcək və bu kartın altında 3 vahidlik boşluq buraxılacaqdır.

#? 51) " <div class="row"> " - Burda neylədik? Bu kod, HTML-də bir sıra (row) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="row"" hissəsi isə bu bölmənin "bootstrap"un "row" sinifinə aid olduğunu göstərir. "row" sinifi, içərisindəki sütunların (columns) düzgün hizalanmasını təmin edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki sütunlar düzgün hizalanmış olacaqdır.

#? 52) " <div class="col-md-3">" - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-3"" hissəsi isə bu bölmənin "bootstrap"un "col-md-3" sinifinə aid olduğunu göstərir. "col-md-3" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 3 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 3 sütun olacaq şəkildə hizalanacaqdır.

#? 53) " <img src="{% static 'images/react.jpeg' %}" alt="react" class="img-fluid">" - Burda neylədik? Bu kod, HTML-də bir şəkil (image) elementi yaratmaq üçün istifadə olunur. "<img>"" elementi səhifəyə şəkil yerləşdirmək üçün istifadə edilir. "src="{% static 'images/react.jpeg' %}"" hissəsi bu şəklin mənbəyini (yerini) təyin edir və Django-nun statik faylları idarəetmə sistemindən istifadə edərək "images/react.jpeg" faylını yükləyir. "alt="react"" hissəsi şəklin alternativ mətnini bildirir; bu mətn şəkil yüklənmədikdə və ya əlilliyi olan şəxslərin ekranoxuyucu (accessibility) proqramları tərəfindən istifadə olunur. "class="img-fluid"" hissəsi isə bu şəklin Bootstrap-ın "img-fluid" sinfinə aid olduğunu göstərir; bu sinif şəklin yerləşdiyi konteynerin (blokun) genişliyinə uyğun olaraq avtomatik ölçüləndirilməsini (responsivliyini) təmin edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə "images/react.jpeg" faylındakı şəkil görünəcək və həmin şəkil yerləşdiyi blokun genişliyinə görə avtomatik olaraq formalaşacaqdır.

#? 54) " </div> " - Burda neylədik? "class"ı "col-md-3" olan "div" elementini bağladıq.

#? 55) " <div class="col-md-9"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-9"" hissəsi isə bu bölmənin "bootstrap"un "col-md-9" sinifinə aid olduğunu göstərir. "col-md-9" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 9 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 9 sütun olacaq şəkildə hizalanacaqdır.

#? 56) " <div class="card-body"> " - Burda neylədik? Bu kod, HTML-də bir kartın (card) içərisindəki məzmunu (content) yerləşdirmək üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card-body"" hissəsi isə bu bölmənin "bootstrap"un "card-body" sinifinə aid olduğunu göstərir. "card-body" sinifi, bir kartın içərisindəki məzmunu xüsusi bir stil (üslub) ilə göstərir və kartın əsas hissəsini təşkil edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdəki bu bölmə kartın içərisindəki məzmunu xüsusi bir stil ilə göstərəcəkdir.

#? 57) " <h5 class="card-title">JavaScript</h5> " - Burda neylədik? Bu kod, HTML-də bir başlıq (heading) elementi yaratmaq üçün istifadə olunur. "h5" elementi, bir başlıq yaratmaq üçün istifadə olunur və çox vaxt alt başlıqlar üçün üstünlük verilir. "class="card-title"" hissəsi isə bu başlığın Bootstrap-ın "card-title" sinfinə aid olduğunu göstərir. "card-title" sinfi kart daxilindəki başlığı xüsusi bir stil (üslub) ilə göstərmək üçün istifadə edilir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə "JavaScript" mətni, kartın daxili başlığı olaraq xüsusi bir dizaynla görünəcəkdir.

#? 58) " <p class="card-text">Lorem ipsum dolor sit amet consectetur adipisicing elit. Ipsam, saepe.</p> " - Burda neylədik? Bu kod, HTML-də bir paraqraf (paragraph) elementi yaratmaq üçün istifadə olunur. "p" elementi, bir paraqraf yaratmaq üçün istifadə olunur. "class="card-text"" hissəsi isə bu paraqrafın Bootstrap-ın card-text sinfinə aid olduğunu göstərir. "card-text" sinfi kart daxilindəki mətni xüsusi bir stil (dizayn) ilə göstərmək üçün istifadə edilir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə "Lorem ipsum dolor sit amet consectetur adipisicing elit. Ipsam, saepe." mətni, kartın daxili mətni olaraq xüsusi bir tərtibatla görünəcəkdir.

#? 59) " </div> " - Burda neylədik? "class"ı "card-body" olan "div" elementini bağladıq.

#? 60) " </div> " - Burda neylədik? "class"ı "col-md-9" olan "div" elementini bağladıq.

#? 61) " </div> " - Burda neylədik? "class"ı "row" olan "div" elementini bağladıq.

#? 62) " </div> " - Burda neylədik? "class"ı "card mb-3" olan "div" elementini bağladıq.

#? 63) " </div> " - Burda neylədik? "class"ı "col-9" olan "div" elementini bağladıq.

#? 64) " </div> " - Burda neylədik? "class"ı "row" olan "div" elementini bağladıq.

#? 65) " </div> " - Burda neylədik? "class"ı "container mt-3" olan "div" elementini bağladıq.

#! "base.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#* Bunların hamısın belə yazdıqdan sonra, 

#* "http://127.0.0.1:8000/user" və "http://127.0.0.1:8000/user/index" ünvanına daxil olduqda "index.html" adlı bir səhifə göstəriləcəkdir və "bootstrap"un "container", "row", "col-3", "col-9", "card", "card-body", "card-title" və "card-text" siniflərindən istifadə edilərək hazırlanmış bir səhifə görünəcəkdir. Həmçinin bu səhifədəki şəkillər də "static" adlı qovluğun içərisindəki "images" adlı qovluğun içərisindəki şəkillər olacaqdır. Yəni biz bu şəkilləri "static/images" adlı qovluğun içərisində yaratdıq və bu şəkilləri HTML faylında "{% static 'images/all.jpeg' %}", "{% static 'images/python.jpeg' %}", "{% static 'images/javascript.jpeg' %}" və "{% static 'images/react.jpeg' %}" kodları ilə çağırdıq.

#* "http://127.0.0.1:8000/user/blogs" ünvanına daxil olduqda "blog.html" adlı bir səhifə göstəriləcəkdir və "bootstrap"un "container", "row", "col-3", "col-9", "card", "card-body", "card-title" və "card-text" siniflərindən istifadə edilərək hazırlanmış bir səhifə görünəcəkdir. Həmçinin bu səhifədəki şəkillər də "static" adlı qovluğun içərisindəki "images" adlı qovluğun içərisindəki şəkillər olacaqdır. Yəni biz bu şəkilləri "static/images" adlı qovluğun içərisində yaratdıq və bu şəkilləri HTML faylında "{% static 'images/all.jpeg' %}", "{% static 'images/python.jpeg' %}", "{% static 'images/javascript.jpeg' %}" və "{% static 'images/react.jpeg' %}" kodları ilə çağırdıq. 

#* "http://127.0.0.1:8000/user/blogs/1" və "http://127.0.0.1:8000/user/blogs/5" və s. ünvanlarına daxil olduqda isə "blog-details.html" adlı bir səhifə göstəriləcəkdir və "bootstrap"un "container", "row", "col-3", "col-9", "card", "card-body", "card-title" və "card-text" siniflərindən istifadə edilərək hazırlanmış bir səhifə görünəcəkdir. Həmçinin bu səhifədəki şəkillər də "static" adlı qovluğun içərisindəki "images" adlı qovluğun içərisindəki şəkillər olacaqdır. Yəni biz bu şəkilləri "static/images" adlı qovluğun içərisində yaratdıq və bu şəkilləri HTML faylında "{% static 'images/all.jpeg' %}", "{% static 'images/python.jpeg' %}", "{% static 'images/javascript.jpeg' %}" və "{% static 'images/react.jpeg' %}" kodları ilə çağırdıq.









#! https://getbootstrap.com/docs/5.3/getting-started/introduction/ - Bu linkə daxil olaraq "bootstrap" kitabxanasının nə olduğunu, necə istifadə edildiyini və hansı xüsusiyyətlərə malik olduğunu öyrənə bilərsiniz. Bu linkdə "bootstrap" kitabxanasının əsas xüsusiyyətləri, quraşdırılması, istifadə qaydaları və nümunələri haqqında məlumatlar verilmişdir. Bu linkə daxil olaraq "bootstrap" kitabxanasının nə olduğunu, necə istifadə edildiyini və hansı xüsusiyyətlərə malik olduğunu öyrənə bilərsiniz. Bu linkdə "bootstrap" kitabxanasının əsas xüsusiyyətləri, quraşdırılması, istifadə qaydaları və nümunələri haqqında məlumatlar verilmişdir.


#! https://getbootstrap.com/docs/5.3/components/navbar/ - Bu linkə daxil olaraq "bootstrap" kitabxanasının "navbar" komponenti haqqında məlumat əldə edə bilərsiniz. "Navbar" komponenti, veb səhifələrində naviqasiya (navigation) menyusu yaratmaq üçün istifadə olunur. Bu linkdə "navbar" komponentinin necə yaradılacağı, hansı siniflərin istifadə ediləcəyi və nümunələrin göstərildiyi məlumatlar verilmişdir. Bu linkə daxil olaraq "bootstrap" kitabxanasının "navbar" komponenti haqqında məlumat əldə edə bilərsiniz. "Navbar" komponenti, veb səhifələrində naviqasiya (navigation) menyusu yaratmaq üçün istifadə olunur. Bu linkdə "navbar" komponentinin necə yaradılacağı, hansı siniflərin istifadə ediləcəyi və nümunələrin göstərildiyi məlumatlar verilmişdir.


#! https://getbootstrap.com/docs/5.3/components/card/ - Bu linkə daxil olaraq "bootstrap" kitabxanasının "card" komponenti haqqında məlumat əldə edə bilərsiniz. "Card" komponenti, veb səhifələrində məlumatları və ya məzmunu xüsusi bir konteyner (container) içərisində göstərmək üçün istifadə olunur. Bu linkdə "card" komponentinin necə yaradılacağı, hansı siniflərin istifadə ediləcəyi və nümunələrin göstərildiyi məlumatlar verilmişdir. Bu linkə daxil olaraq "bootstrap" kitabxanasının "card" komponenti haqqında məlumat əldə edə bilərsiniz. "Card" komponenti, veb səhifələrində məlumatları və ya məzmunu xüsusi bir konteyner (container) içərisində göstərmək üçün istifadə olunur. Bu linkdə "card" komponentinin necə yaradılacağı, hansı siniflərin istifadə ediləcəyi və nümunələrin göstərildiyi məlumatlar verilmişdir.


# *******************************


#& 16) Partial Templates ilə işləmək.

#^ 1) Bunları yazmamışdan öncə "base.html"da " <!-- & 9) Öncə yaratdığımız ana qovluq olan "myproject" adlı qovluğun içərisində "templates" adlı bir qovluq yaratmalıyıq. --> " bu hissəyə aid olanı deaktiv edirik. Amma " {% block content %} {% endblock %} " bu hissəni saxlayırıq hələki silmirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 2) Daha sonra "index.html"da " <!--& 12) Bu dəfə ana qovluq olan "myproject" adlı qovluğun içərisində yox bu çölündə "static" adlı bir qovluq yaradaq səhifələrin arxa-fon rəngini dəyişək va ana səhifəyə yəni "index.html"a ordan bir şəkil əlavə edək. --> " və " <!--& 13) Hər bir səhifənin özünə bir "css" faylı əlavə edək. --> " bu hissəyə aid olanı deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 3) Ardınca "myproject" adlı əsas qovluğun içərisində "myapp" adlı qovluğun içərisində olan "templates" adlı bir qovluq var idi. Bu qovluğun içərisində "templates_myapp" adlı bir qovluq var idi. Bu qovluğun içərisində isə "css" adlı bir qovluq var idi. Bu qovluğun içərisində "home.css" adlı bir fayl var. O faylında " /*& 13) Hər bir səhifənin özünə bir "css" faylı əlavə edək. */ " u hissəyə aid olanı deaktiv edirik. Yəni ümumi deaktiv edirik elə. (Bunları keçən dərs deaktiv etmişdik)

#^ 4) "base.html"da " <!--& 15) Bootstrap ile Dizayn verərək səhifəmizi gözəlləşdirək. --> " bu hissəyə aid olan "navbar"ı deaktiv edirik.

#? 1) Yuxarıdakıları etdikdən sonra "myproject" adlı əsas qovluğun içərisində "templates" adlı qovluğun içərisində "partials" adlı bir qovluq yaradırıq.

#? 2) "partials" adlı qovluğun içərisində "_navbar.html" adlı bir fayl yaradırıq.

#? 3) "base.html"da olan (indi deaktiv etdiyimiz) "navbar" kodlarını kəsib "_navbar.html" adlı fayla yapışdırırıq. Yəni "_navbar.html" adlı faylın içərisində "navbar"ın aşağıdakı kodları olacaqdır.

#  <nav class="navbar navbar-dark bg-primary navbar-expand-lg">
#         <div class="container">
#             <a class="navbar-brand" href="">Blogapp</a>
#             <ul class="navbar-nav me-auto">
#                 <li class="nav-item">
#                     <a class="nav-link" href="">Home</a>
#                 </li>
#                 <li class="nav-item">
#                     <a class="nav-link" href="">Blogs</a>
#                 </li>
#             </ul>
#         </div>
#     </nav>

#? 1) " <nav class="navbar navbar-dark bg-primary navbar-expand-lg"> " - Burda neylədik? Bu kod, HTML-də bir naviqasiya çubuğu (navbar) yaratmaq üçün istifadə olunur. "nav" elementi, naviqasiya çubuğunu təyin edir. "class="navbar navbar-dark bg-primary navbar-expand-lg"" hissəsi isə bu naviqasiya çubuğunun "bootstrap"un "navbar" komponentinin tərkib hissəsi olduğunu göstərir. "navbar-dark" sinifi, naviqasiya çubuğunun qaranlıq bir tema ilə görünməsini təmin edər. "bg-primary" sinifi, naviqasiya çubuğunun arxa plan rəngini "bootstrap"un əsas rəngi olan mavi edər. "navbar-expand-lg" sinifi isə naviqasiya çubuğunun geniş ekranlarda genişlənməsini təmin edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdə mavi arxa planlı və qaranlıq temalı bir naviqasiya çubuğu görünəcəkdir.

#? 2) " <div class="container"> " - Burda neylədik? Bu kod, HTML-də bir konteyner (container) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="container"" hissəsi isə bu bölmənin "bootstrap"un "container" sinifinə aid olduğunu göstərir. "container" sinifi, içərisindəki məzmunu mərkəzləşdirir və genişliyini müəyyən bir maksimuma qədər məhdudlaşdırır. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki məzmun mərkəzləşdirilmiş və genişliyi müəyyən bir maksimuma qədər məhdudlaşdırılmış olacaqdır.

#? 3) " <a class="navbar-brand" href="">Blogapp</a> " - Burda neylədik? Bu kod, HTML-də bir bağlantı (link) elementi yaratmaq üçün istifadə olunur. "a" elementi, bir bağlantı yaratmaq üçün istifadə olunur. "class="navbar-brand"" hissəsi isə bu bağlantının "bootstrap"un "navbar-brand" sinifinə aid olduğunu göstərir. "navbar-brand" sinifi, naviqasiya çubuğunda markanın (brand) adını göstərmək üçün istifadə olunur. "href=""" hissəsi isə bu bağlantının hara yönləndiriləcəyini müəyyən edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdə naviqasiya çubuğunda "Blogapp" adlı bir bağlantı görünəcəkdir.

#? 4) " <ul class="navbar-nav me-auto"> " - Burda neylədik? Bu kod, HTML-də bir sıralanmamış siyahı (unordered list) elementi yaratmaq üçün istifadə olunur. "ul" elementi, bir sıralanmamış siyahı yaratmaq üçün istifadə edilir. "class="navbar-nav me-auto"" hissəsi isə bu siyahının "bootstrap"un "navbar-nav" sinifinə ve "me-auto" sinifinə aid olduğunu göstərir. "navbar-nav" sinifi, naviqasiya çubuğunda bir siyahı yaratmaq üçün istifadə edilir. "me-auto" sinifi ise siyahının sağa hizalanmasını təmin edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdə naviqasiya çubuğunda sağa hizalanmış bir sıralanmamış siyahı görünəcəkdir.

#? 5) " <li class="nav-item"> " - Burda neylədik? Bu kod, HTML-də bir siyahı elementi (list item) yaratmaq üçün istifadə edilir. "li" elementi, bir siyahı elementi yaratmaq üçün istifadə edilir. "class="nav-item"" hissəsi isə bu siyahının "bootstrap"un "nav-item" sinifinə aid olduğunu göstərir. "nav-item" sinifi, naviqasiya çubuğunda bir siyahı elementi yaratmaq üçün istifadə edilir. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdə naviqasiya çubuğunda bir siyahı elementi görünəcəkdir.

#? 6) " <a class="nav-link" href="">Home</a> " - Burda neylədik? Bu kod, HTML-də bir bağlantı (link) elementi yaratmaq üçün istifadə edilir. "a" elementi, bir bağlantı yaratmaq üçün istifadə edilir. "class="nav-link"" hissəsi isə bu bağlantının "bootstrap"un "nav-link" sinifinə aid olduğunu göstərir. "nav-link" sinifi, naviqasiya çubuğunda bir bağlantı yaratmaq üçün istifadə edilir. "href=""" hissəsi isə bu bağlantının hara yönləndiriləcəyini müəyyən edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdə naviqasiya çubuğunda "Home" adlı bir bağlantı görünəcəkdir.

#? 7) " </li> " - Burda neylədik? "class"ı "nav-item" olan birinci "li" elementini bağladıq.

#? 8) " <li class="nav-item"> " - Burda neylədik? Bu kod, HTML-də bir siyahı elementi (list item) yaratmaq üçün istifadə edilir. "li" elementi, bir siyahı elementi yaratmaq üçün istifadə edilir. "class="nav-item"" hissəsi isə bu siyahının "bootstrap"un "nav-item" sinifinə aid olduğunu göstərir. "nav-item" sinifi, naviqasiya çubuğunda bir siyahı elementi yaratmaq üçün istifadə edilir. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdə naviqasiya çubuğunda bir siyahı elementi görünəcəkdir.

#? 9) " <a class="nav-link" href="">Blogs</a> " - Burda neylədik? Bu kod, HTML-də bir bağlantı (link) elementi yaratmaq üçün istifadə edilir. "a" elementi, bir bağlantı yaratmaq üçün istifadə edilir. "class="nav-link"" hissəsi isə bu bağlantının "bootstrap"un "nav-link" sinifinə aid olduğunu göstərir. "nav-link" sinifi, naviqasiya çubuğunda bir bağlantı yaratmaq üçün istifadə edilir. "href=""" hissəsi isə bu bağlantının hara yönləndiriləcəyini müəyyən edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdə naviqasiya çubuğunda "Blogs" adlı bir bağlantı görünəcəkdir.

#? 10) " </li> " - Burda neylədik? "class"ı "nav-item" olan ikini "li" elementini bağladıq.

#? 11) " </ul> " - Burda neylədik? "class"ı "navbar-nav me-auto" olan "ul" elementini bağladıq.

#? 12) " </div> " -  Burda neylədik? "class"ı "container" olan "div" elementini bağladıq.

#? 13) " </nav> " -  Burda neylədik? "class"ı "navbar navbar-dark bg-primary navbar-expand-lg" olan "nav" elementini bağladıq.

#! "_navbar.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 4) Sonra "base.html"da aşağıdakı kodu yazırıq. 

# {% include 'partials/_navbar.html' %} 

#? 1) " {% include 'partials/_navbar.html' %} " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir şablonu daxil etmək (include) üçün istifadə olunur. "{% include 'partials/_navbar.html' %}" hissəsi, "partials" adlı qovluğun içərisindəki "_navbar.html" adlı şablonu cari şablona daxil edər. Yəni bu kodu əlavə etdikdən sonra "base.html" adlı şablonda "partials/_navbar.html" adlı şablonun içərisindəki kodlar işlənəcək və nəticədə "base.html" adlı şablonda "partials/_navbar.html" adlı şablonun içərisindəki kodlar görünəcəkdir.

#! "base.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#^ 5) "base.html"da " <!--& 15) Bootstrap ile Dizayn verərək səhifəmizi gözəlləşdirək. --> " bu hissəyə aid olan "list-group"u deaktiv edirik.

#? 6) "partials" adlı qovluğun içərisində "_categories.html" adlı bir fayl yaradırıq.

#? 7) "base.html"da olan (indi deaktiv etdiyimiz) "list-group" kodlarını kəsib "_categories.html" adlı fayla yapışdırırıq. Yəni "_categories.html" adlı faylın içərisində "list-group"un aşağıdakı kodları olacaqdır.

# <div class="list-group">
#     <a class="list-group-item list-group-item-action" href="#">Proqramlaşdırma</a>
#     <a class="list-group-item list-group-item-action" href="#">Veb Proqramlaşdırma</a>
#     <a class="list-group-item list-group-item-action" href="#">Mobil Proqramlaşdırma</a>
# </div>

#? 1) " <div class="list-group"> " - Burda neylədik? Bu kod, HTML-də bir siyahı qrupu (list group) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="list-group"" hissəsi isə bu bölmənin "bootstrap"un "list-group" sinifinə aid olduğunu göstərir. "list-group" sinifi, bir siyahı qrubu yaratmaq üçün istifadə edilir və içindəki elementləri müəyyən bir stil (üslub) ilə göstərir. Yəni, bu kodu əlavə etdikdən sonra veb-səhifənizdə xüsusi bir stilə malik siyahı qrupu (list group) görünəcəkdir.

#? 2) " <a class="list-group-item list-group-item-action" href="#">Proqramlaşdırma</a> " - Burda neylədik? Bu kod, HTML-də bir bağlantı (link) elementi yaratmaq üçün istifadə olunur. "a" elementi, bir bağlantı yaratmaq üçün istifadə edilir. "class="list-group-item list-group-item-action"" hissəsi isə bu bağlantının "bootstrap"un "list-group-item" sinfinə və "list-group-item-action" sinfinə aid olduğunu göstərir. "list-group-item" sinfi siyahı elementi (list item) yaratmaq üçün istifadə olunur və xüsusi bir stil (üslub) təmin edir. "list-group-item-action" sinfi isə bu elementin kliklənə bilən (clickable) olduğunu bildirir və kursorla üzərinə gəldikdə (hover) vizual bir effekt yaradır. "href="#"" hissəsi isə bu keçidin (linkin) hara yönləndiriləcəyini təyin edir; burada "#" işarəsinin istifadə edilməsi keçidin eyni səhifədə qalmasını təmin edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə xüsusi stilə malik və kliklənə bilən bir keçid görünəcəkdir.

#? 3) " <a class="list-group-item list-group-item-action" href="#">Veb Proqramlaşdırma</a>" - Burda neylədik? Bu kod, HTML-də bir bağlantı (link) elementi yaratmaq üçün istifadə olunur. "a" elementi, bir bağlantı yaratmaq üçün istifadə edilir. "class="list-group-item list-group-item-action"" hissəsi isə bu bağlantının "bootstrap"un "list-group-item" sinfinə və "list-group-item-action" sinfinə aid olduğunu göstərir. "list-group-item" sinfi siyahı elementi (list item) yaratmaq üçün istifadə olunur və xüsusi bir stil (üslub) təmin edir. "list-group-item-action" sinfi isə bu elementin kliklənə bilən (clickable) olduğunu bildirir və kursorla üzərinə gəldikdə (hover) vizual bir effekt yaradır. "href="#"" hissəsi isə bu keçidin (linkin) hara yönləndiriləcəyini təyin edir; burada "#"" işarəsinin istifadə edilməsi keçidin eyni səhifədə qalmasını təmin edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə xüsusi stilə malik və kliklənə bilən bir keçid görünəcəkdir.

#? 4) " <a class="list-group-item list-group-item-action" href="#">Mobil Proqramlaşdırma</a>" - Burda neylədik? Bu kod, HTML-də bir bağlantı (link) elementi yaratmaq üçün istifadə olunur. "a" elementi, bir bağlantı yaratmaq üçün istifadə edilir. "class="list-group-item list-group-item-action"" hissəsi isə bu bağlantının "bootstrap"un "list-group-item" sinfinə və "list-group-item-action" sinfinə aid olduğunu göstərir. "list-group-item" sinfi siyahı elementi (list item) yaratmaq üçün istifadə olunur və xüsusi bir stil (üslub) təmin edir. "list-group-item-action" sinfi isə bu elementin kliklənə bilən (clickable) olduğunu bildirir və kursorla üzərinə gəldikdə (hover) vizual bir efekt yaradır. "href="#"" hissəsi isə bu keçidin (linkin) hara yönləndiriləcəyini təyin edir; burada "#"" işarəsinin istifadə edilməsi keçidin eyni səhifədə qalmasını təmin edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə xüsusi stilə malik və kliklənə bilən bir keçid görünəcəkdir.

#? 5) " </div> " - Burda neylədik? "class"ı "list-group" olan "div" elementini bağladıq.

#! "_categories.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 8) Sonra "base.html"da aşağıdakı kodu yazırıq. 

# {% include 'partials/_categories.html' %}

#? 1) " {% include 'partials/_categories.html' %} " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir şablonu daxil etmək (include) üçün istifadə olunur. "{% include 'partials/_categories.html' %}" hissəsi, "partials" adlı qovluğun içərisindəki "_categories.html" adlı şablonu cari şablona daxil edər. Yəni bu kodu əlavə etdikdən sonra "base.html" adlı şablonda "partials/_categories.html" adlı şablonun içərisindəki kodlar işlənəcək və nəticədə "base.html" adlı şablonda "partials/_categories.html" adlı şablonun içərisindəki kodlar görünəcəkdir.

#! "base.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 9) Sonra "myapp" adlı qovluğun içərisində olan "templates" adlı qovluğun içərisində olan "templates_myapp" qovluğunun içərisində "partials" adlı qovluq yaradırıq.

#? 10) "partials" adlı qovluğun içərisində "_blog.html" adlı bir fayl yaradırıq.

#^ 6) "base.html"da " <!--& 15) Bootstrap ile Dizayn verərək səhifəmizi gözəlləşdirək. --> " bu hissəyə aid olan "card mb-3"lərin hamısın deaktiv edirik. Yalnız bir "card mb-3"ü kopyalayırıq.

#? 11) "base.html"da olan (indi deaktiv etdiyimiz) bir "card mb-3" kodlarını kəsib "_blog.html" adlı fayla yapışdırırıq. Yəni "_blog.html" adlı faylın içərisində "list-group"un aşağıdakı kodları olacaqdır.

# {% load static %}

# <div class="card mb-3">
#     <div class="row">
#         <div class="col-md-3">
#             <img src="{% static 'images/all.jpeg' %}" alt="all_web_programer" class="img-fluid">
#         </div>
#         <div class="col-md-9">
#             <div class="card-body">
#                 <h5 class="card-title">Tam Veb Proqramlaşdırma Kursu</h5>
#                 <p class="card-text">Lorem ipsum dolor sit amet consectetur adipisicing elit. Ipsam, saepe.</p>
#             </div>
#         </div>
#     </div>
# </div>

#? 1) " {% load static %} " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində statik faylları (static files) istifadə etmək üçün tələb olunan bir direktivdir. "{% load static %}" hissəsi, Django-nun statik faylları idarəetmə sistemini şablonda istifadə etməyə imkan verir. Bu direktiv, şablonda "{% static 'path/to/file' %}" kimi ifadələrdən istifadə edərək statik fayllara (məsələn, şəkillər, CSS faylları, JavaScript faylları) müraciət etməyə imkan verir. Yəni bu kodu əlavə etdikdən sonra veb-səhifənizdəki statik fayllara düzgün şəkildə müraciət edə biləcəksiniz.

#? 2) " <div class="card mb-3"> " - Burda neylədik? Bu kod, HTML-də bir kart (card) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card mb-3"" hissəsi isə bu bölmənin "bootstrap"un "card" sinifinə və "mb-3" sinfinə aid olduğunu göstərir. "card" sinfi bir kart komponenti yaratmaq üçün istifadə olunur və daxilindəki elementləri xüsusi bir stil (üslub) ilə göstərir. "mb-3" sinfi isə bu blokun (bölmənin) alt hissəsinə 3 vahidlik boşluq (margin-bottom) əlavə edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə xüsusi stilə malik bir kart görünəcək və bu kartın altında 3 vahidlik boşluq buraxılacaqdır.

#? 3) " <div class="row"> " - Burda neylədik? Bu kod, HTML-də bir sıra (row) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="row"" hissəsi isə bu bölmənin "bootstrap"un "row" sinifinə aid olduğunu göstərir. "row" sinifi, içərisindəki sütunların (columns) düzgün hizalanmasını təmin edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki sütunlar düzgün hizalanmış olacaqdır.

#? 4) " <div class="col-md-3">" - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-3"" hissəsi isə bu bölmənin "bootstrap"un "col-md-3" sinifinə aid olduğunu göstərir. "col-md-3" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 3 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 3 sütun olacaq şəkildə hizalanacaqdır.

#? 5) " <img src="{% static 'images/react.jpeg' %}" alt="react" class="img-fluid">" - Burda neylədik? Bu kod, HTML-də bir şəkil (image) elementi yaratmaq üçün istifadə olunur. "<img>"" elementi səhifəyə şəkil yerləşdirmək üçün istifadə edilir. "src="{% static 'images/react.jpeg' %}"" hissəsi bu şəklin mənbəyini (yerini) təyin edir və Django-nun statik faylları idarəetmə sistemindən istifadə edərək "images/react.jpeg" faylını yükləyir. "alt="react"" hissəsi şəklin alternativ mətnini bildirir; bu mətn şəkil yüklənmədikdə və ya əlilliyi olan şəxslərin ekranoxuyucu (accessibility) proqramları tərəfindən istifadə olunur. "class="img-fluid"" hissəsi isə bu şəklin Bootstrap-ın "img-fluid" sinfinə aid olduğunu göstərir; bu sinif şəklin yerləşdiyi konteynerin (blokun) genişliyinə uyğun olaraq avtomatik ölçüləndirilməsini (responsivliyini) təmin edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə "images/react.jpeg" faylındakı şəkil görünəcək və həmin şəkil yerləşdiyi blokun genişliyinə görə avtomatik olaraq formalaşacaqdır.

#? 6) " </div> " - Burda neylədik? "class"ı "col-md-3" olan "div" elementini bağladıq.

#? 7) " <div class="col-md-9"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-9"" hissəsi isə bu bölmənin "bootstrap"un "col-md-9" sinifinə aid olduğunu göstərir. "col-md-9" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 9 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 9 sütun olacaq şəkildə hizalanacaqdır.

#? 8) " <div class="card-body"> " - Burda neylədik? Bu kod, HTML-də bir kartın (card) içərisindəki məzmunu (content) yerləşdirmək üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card-body"" hissəsi isə bu bölmənin "bootstrap"un "card-body" sinifinə aid olduğunu göstərir. "card-body" sinifi, bir kartın içərisindəki məzmunu xüsusi bir stil (üslub) ilə göstərir və kartın əsas hissəsini təşkil edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdəki bu bölmə kartın içərisindəki məzmunu xüsusi bir stil ilə göstərəcəkdir.

#? 9) " <h5 class="card-title">JavaScript</h5> " - Burda neylədik? Bu kod, HTML-də bir başlıq (heading) elementi yaratmaq üçün istifadə olunur. "h5" elementi, bir başlıq yaratmaq üçün istifadə olunur və çox vaxt alt başlıqlar üçün üstünlük verilir. "class="card-title"" hissəsi isə bu başlığın Bootstrap-ın "card-title" sinfinə aid olduğunu göstərir. "card-title" sinfi kart daxilindəki başlığı xüsusi bir stil (üslub) ilə göstərmək üçün istifadə edilir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə "JavaScript" mətni, kartın daxili başlığı olaraq xüsusi bir dizaynla görünəcəkdir.

#? 10) " <p class="card-text">Lorem ipsum dolor sit amet consectetur adipisicing elit. Ipsam, saepe.</p> " - Burda neylədik? Bu kod, HTML-də bir paraqraf (paragraph) elementi yaratmaq üçün istifadə olunur. "p" elementi, bir paraqraf yaratmaq üçün istifadə olunur. "class="card-text"" hissəsi isə bu paraqrafın Bootstrap-ın card-text sinfinə aid olduğunu göstərir. "card-text" sinfi kart daxilindəki mətni xüsusi bir stil (dizayn) ilə göstərmək üçün istifadə edilir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə "Lorem ipsum dolor sit amet consectetur adipisicing elit. Ipsam, saepe." mətni, kartın daxili mətni olaraq xüsusi bir tərtibatla görünəcəkdir.

#? 11) " </div> " - Burda neylədik? "class"ı "card-body" olan "div" elementini bağladıq.

#? 12) " </div> " - Burda neylədik? "class"ı "col-md-9" olan "div" elementini bağladıq.

#? 13) " </div> " - Burda neylədik? "class"ı "row" olan "div" elementini bağladıq.

#? 14) " </div> " - Burda neylədik? "class"ı "card mb-3" olan "div" elementini bağladıq.

#! "_blog.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 12) Sonra "base.html"da aşağıdakı kodu yazırıq. 

# {% include 'templates_myapp/partials/_blog.html' %}
# {% include 'templates_myapp/partials/_blog.html' %}
# {% include 'templates_myapp/partials/_blog.html' %}
# {% include 'templates_myapp/partials/_blog.html' %}

#? 1) " {% include 'templates_myapp/partials/_blog.html' %} " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir şablonu daxil etmək (include) üçün istifadə olunur. "{% include 'templates_myapp/partials/_blog.html' %}" hissəsi, "templates_myapp" adlı qovluğun içərisindəki "partials" adlı qovluğun içərisindəki "_blog.html" adlı şablonu cari şablona daxil edər. Yəni bu kodu əlavə etdikdən sonra "base.html" adlı şablonda "templates_myapp/partials/_blog.html" adlı şablonun içərisindəki kodlar işlənəcək və nəticədə "base.html" adlı şablonda "templates_myapp/partials/_blog.html" adlı şablonun içərisindəki kodlar görünəcəkdir və bu kodu 4 dəfə yazdığımız üçün "base.html" adlı şablonda "templates_myapp/partials/_blog.html" adlı şablonun içərisindəki kodlar 4 dəfə işlənəcək və nəticədə "base.html" adlı şablonda "templates_myapp/partials/_blog.html" adlı şablonun içərisindəki kodlar 4 dəfə görünəcəkdir.

#! "base.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#* Bunların hamısın belə yazdıqdan sonra, 

#* "http://127.0.0.1:8000/user" və "http://127.0.0.1:8000/user/index" ünvanına daxil olduqda "index.html" adlı bir səhifə göstəriləcəkdir və bu dəfə bu ünavnlarda "card"ların hamısı eyni olacaqdır. Çünki biz "base.html" adlı faylın içərisindəki "card mb-3"lərin hamısını deaktiv etmişdik və yalnız bir "card mb-3"ü kopyalayaraq "templates_myapp/partials/_blog.html" adlı fayla yapışdırmışdıq. Daha sonra isə "base.html" adlı faylın içərisində aşağıdakı kodu yazmışdıq.

#* "http://127.0.0.1:8000/user/blogs" ünvanına daxil olduqda "blog.html" adlı bir səhifə göstəriləcəkdir və bu dəfə bu ünavnlarda "card"ların hamısı eyni olacaqdır. Çünki biz "base.html" adlı faylın içərisindəki "card mb-3"lərin hamısını deaktiv etmişdik və yalnız bir "card mb-3"ü kopyalayaraq "templates_myapp/partials/_blog.html" adlı fayla yapışdırmışdıq. Daha sonra isə "base.html" adlı faylın içərisində aşağıdakı kodu yazmışdıq. 

#* "http://127.0.0.1:8000/user/blogs/1" və "http://127.0.0.1:8000/user/blogs/5" və s. ünvanlarına daxil olduqda isə "blog-details.html" adlı bir səhifə göstəriləcəkdir və bu dəfə bu ünavnlarda "card"ların hamısı eyni olacaqdır. Çünki biz "base.html" adlı faylın içərisindəki "card mb-3"lərin hamısını deaktiv etmişdik və yalnız bir "card mb-3"ü kopyalayaraq "templates_myapp/partials/_blog.html" adlı fayla yapışdırmışdıq. Daha sonra isə "base.html" adlı faylın içərisində aşağıdakı kodu yazmışdıq.




#& 17) Bu dəfə hər səhifəyə özəl olsun. Yəni biraz daha dinamik hala gətirək.

#^ 1) Bunları yazmamışdan öncə "base.html"da " <!-- & 9) Öncə yaratdığımız ana qovluq olan "myproject" adlı qovluğun içərisində "templates" adlı bir qovluq yaratmalıyıq. --> " bu hissəyə aid olanı deaktiv edirik. Amma " {% block content %} {% endblock %} " bu hissəni saxlayırıq hələki silmirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 2) Daha sonra "index.html"da " <!--& 12) Bu dəfə ana qovluq olan "myproject" adlı qovluğun içərisində yox bu çölündə "static" adlı bir qovluq yaradaq səhifələrin arxa-fon rəngini dəyişək va ana səhifəyə yəni "index.html"a ordan bir şəkil əlavə edək. --> " və " <!--& 13) Hər bir səhifənin özünə bir "css" faylı əlavə edək. --> " bu hissəyə aid olanı deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 3) Ardınca "myproject" adlı əsas qovluğun içərisində "myapp" adlı qovluğun içərisində olan "templates" adlı bir qovluq var idi. Bu qovluğun içərisində "templates_myapp" adlı bir qovluq var idi. Bu qovluğun içərisində isə "css" adlı bir qovluq var idi. Bu qovluğun içərisində "home.css" adlı bir fayl var. O faylında " /*& 13) Hər bir səhifənin özünə bir "css" faylı əlavə edək. */ " u hissəyə aid olanı deaktiv edirik. Yəni ümumi deaktiv edirik elə. (Bunları keçən dərs deaktiv etmişdik)

#^ 4) "base.html"da " <!--& 15) Bootstrap ile Dizayn verərək səhifəmizi gözəlləşdirək. --> " bu hissəyə aid olan "navbar"ı deaktiv edirik.

#^ 5) "base.html"da " <!--& 15) Bootstrap ile Dizayn verərək səhifəmizi gözəlləşdirək. --> " bu hissəyə aid olan "list-group"u deaktiv edirik.

#^ 6) "base.html"da " <!--& 15) Bootstrap ile Dizayn verərək səhifəmizi gözəlləşdirək. --> " bu hissəyə aid olan "card mb-3"lərin hamısın deaktiv edirik. Yalnız bir "card mb-3"ü kopyalayırıq.

#^ 7) "base.html"da " <!--& 16) Partial Templates ilə işləmək. --> " bu hissəyə aid olan "includ"u deaktiv edirik. Yəni " {% include 'partials/_navbar.html' %} " bu kodu deaktiv edirik.

#^ 8) "base.html"da "class"ı "container" olana aid hərşeyi deaktiv edirik. Yəni " <div class="container"> "in içində olan hərşeyi deaktiv edirik.

#^ 9) "base.html"da olan bütün " {% block content %} {% endblock %} " bunları silirik. Yəni "base.html"da " {% block content %} {% endblock %} " bu kodu silirik. Deaktiv etdikdə belə problem yaradır.

#^ 10) "base.html"da "  <!--& 16) Partial Templates ilə işləmək. --> " bu hissəyə aid olan "{% include 'templates_myapp/partials/_blog.html' %}" bunların hamısın sildik. Yəni "base.html"da "{% include 'templates_myapp/partials/_blog.html' %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır.

#^ 11) "index.html"da "{% block content %}" və ondan bir qədər aşağıda olan "{% endblock %}" silirik. Yəni "index.html"da "{% block content %}" və "{% endblock %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır.

#^ 12) "blog.html"da "{% block content %}" və "{% endblock %}" silirik. Yəni "index.html"da "{% block content %}" və "{% endblock %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır.

#^ 13) "blog.html"da "{% block content %} <h1>Blogs Details {{ id }}</h1> {% endblock %}" silirik. Yəni "index.html"da "{% block content %} <h1>Blogs Details {{ id }}</h1> {% endblock %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır.

#? 13) Sonra "base.html"da " & 16) "da yazdığımız "{% include 'partials/_navbar.html' %}" bu koddan sonra aşağıdakı kodu yazırıq.

# {% block content %} {% endblock %}

#? 1) " {% block content %} {% endblock %} " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir blok (block) yaratmaq üçün istifadə olunur. "{% block content %}" hissəsi, "content" adlı bir blokun başlanğıcını göstərir. "{% endblock %}" hissəsi isə bu blokun sonunu göstərir. Bloklar, şablonların müəyyən hissələrini təyin etmək və bu hissələri alt şablonlarda doldurmaq üçün istifadə olunur. Yəni bu kodu əlavə etdikdən sonra "base.html" adlı şablonda "content" adlı bir blok yaradılmış olacaqdır və alt şablonlarda bu bloku dolduraraq fərqli məzmunlar göstərə biləcəksiniz.

#! "base.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 14) Daha sonra "myproject" adlı əsas qovluğun içərisində olan "myapp" adlı qovluğun içərisində "templates" adlı bir qovluq var idi. Bu qovluğun içərisində "templates_myapp" adlı bir qovluq var idi. Bu qovluğun içərisində isə "index.html" faylına aşağıdakı kodu yazırıq.

# {% block content %}

# <div class="container mt-3">
#     <div class="row">
#         <div class="col-3">

#             {% include 'partials/_categories.html' %}

#         </div>

#         <div class="col-9">
#             <h1>Homepage</h1>
#             <hr>
#             {% include 'templates_myapp/partials/_blog.html' %}
#             {% include 'templates_myapp/partials/_blog.html' %}
#             {% include 'templates_myapp/partials/_blog.html' %}
#             {% include 'templates_myapp/partials/_blog.html' %}
#         </div>
#     </div>
# </div>

#? 1) " {% block content %} " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir blokun (block) başlanğıcını göstərir. "content" adlı bir blok yaratırıq. Bu blok, alt şablonlarda doldurulacaq və fərqli məzmunlar göstərəcəkdir. Yəni bu kodu əlavə etdikdən sonra "index.html" adlı şablonda "content" adlı bir blokun başlanğıcını göstərmiş oluruq.

#? 2) " <div class="container mt-3"> " - Burda neylədik? Bu kod, HTML-də bir konteyner (container) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="container mt-3"" hissəsi isə bu bölmənin "bootstrap"un "container" sinifinə ve "mt-3" sinifinə aid olduğunu göstərir. "container" sinifi, içərisindəki məzmunu mərkəzləşdirir və genişliyini müəyyən bir maksimuma qədər məhdudlaşdırır. "mt-3" sinifi isə bu bölmənin üstündə 3 vahid boşluq (margin-top) əlavə edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki məzmun mərkəzləşdirilmiş və genişliyi müəyyən bir maksimuma qədər məhdudlaşdırılmış olacaqdır və bu bölmənin üstündə 3 vahid boşluq olacaqdır.

#? 3) " <div class="row"> " - Burda neylədik? Bu kod, HTML-də bir sıra (row) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="row"" hissəsi isə bu bölmənin "bootstrap"un "row" sinifinə aid olduğunu göstərir. "row" sinifi, içərisindəki sütunların (columns) düzgün hizalanmasını təmin edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki sütunlar düzgün hizalanmış olacaqdır.

#? 4) " <div class="col-3"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-3"" hissəsi isə bu bölmənin "bootstrap"un "col-3" sinifinə aid olduğunu göstərir. "col-3" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sisteminde 3 sütun genişliyində olduğunu göstərir. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə genişliyi 3 sütun olacaqdır.

#? 5) " {% include 'partials/_categories.html' %} " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir şablonu daxil etmək (include) üçün istifadə olunur. "{% include 'partials/_categories.html' %}" hissəsi, "partials" adlı qovluğun içərisindəki "_categories.html" adlı şablonu cari şablona daxil edər. Yəni bu kodu əlavə etdikdən sonra "base.html" adlı şablonda "partials/_categories.html" adlı şablonun içərisindəki kodlar işlənəcək və nəticədə "base.html" adlı şablonda "partials/_categories.html" adlı şablonun içərisindəki kodlar görünəcəkdir.

#? 6) " </div> " - Burda neylədik? "class"ı "col-3" olan "div" elementini bağladıq.

#? 7) " <div class="col-9"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-9"" hissəsi isə bu bölmənin "bootstrap"un "col-9" sinifinə aid olduğunu göstərir. "col-9" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sisteminde 9 sütun genişliyində olduğunu göstərir. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə genişliyi 9 sütun olacaqdır.

#? 8) " <h1>Homepage</h1> " - Burda neylədik? Bu kod, HTML-də bir başlıq (heading) elementi yaratmaq üçün istifadə olunur. "h1" elementi, bir başlıq yaratmaq üçün istifadə olunur və çox vaxt ən əsas (ən mühüm) başlıq olaraq qəbul edilir. "Homepage" mətni isə bu başlığın məzmununu təşkil edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə böyük və diqqətçəkən şəkildə "Homepage" yazısı görünəcəkdir.

#? 9) " <hr> " - Burda neylədik? Bu kod, HTML-də bir üfüqi xətt (horizontal rule) elementi yaratmaq üçün istifadə olunur. "hr" elementi, məzmunu vizual olaraq bölmək və ya ayırmaq üçün istifadə olunur. Yəni bu kodu əlavə etdikdən sonra veb-səhifənizdə "Homepage" başlığının altında bir üfüqi xətt görünəcəkdir.

#? 10) " {% include 'templates_myapp/partials/_blog.html' %} " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir şablonu daxil etmək (include) üçün istifadə olunur. "{% include 'templates_myapp/partials/_blog.html' %}" hissəsi, "templates_myapp" adlı qovluğun içərisindəki "partials" adlı qovluğun içərisindəki "_blog.html" adlı şablonu cari şablona daxil edər. Yəni bu kodu əlavə etdikdən sonra "base.html" adlı şablonda "templates_myapp/partials/_blog.html" adlı şablonun içərisindəki kodlar işlənəcək və nəticədə "base.html" adlı şablonda "templates_myapp/partials/_blog.html" adlı şablonun içərisindəki kodlar görünəcəkdir və bu kodu 4 dəfə yazdığımız üçün "base.html" adlı şablonda "templates_myapp/partials/_blog.html" adlı şablonun içərisindəki kodlar 4 dəfə işlənəcək və nəticədə "base.html" adlı şablonda "templates_myapp/partials/_blog.html" adlı şablonun içərisindəki kodlar 4 dəfə görünəcəkdir.

#? 11) " </div> " - Burda neylədik? "class"ı "col-9" olan "div" elementini bağladıq.

#? 12) " </div> " - Burda neylədik? "class"ı "row" olan "div" elementini bağladıq.

#? 13) " </div> " - Burda neylədik? "class"ı "container mt-3" olan "div" elementini bağladıq.

#? 14) " {% endblock %} " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir blokun (block) sonunu göstərir. "content" adlı blokun sonunu göstərmiş oluruq. Yəni bu kodu əlavə etdikdən sonra "index.html" adlı şablonda "content" adlı blokun sonunu göstərmiş oluruq.

#! "index.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 15) Daha sonra "myproject" adlı əsas qovluğun içərisində olan "myapp" adlı qovluğun içərisində "templates" adlı bir qovluq var idi. Bu qovluğun içərisində "templates_myapp" adlı bir qovluq var idi. Bu qovluğun içərisində isə "blog.html" faylına aşağıdakı kodu yazırıq.

# <div class="container mt-3">
#     <div class="row">
#         <div class="col-3">

#             {% include 'partials/_categories.html' %}

#         </div>

#         <div class="col-9">
#             <h1>Blogs</h1>
#             <hr>
#             {% include 'templates_myapp/partials/_blog.html' %}
#             {% include 'templates_myapp/partials/_blog.html' %}
#             {% include 'templates_myapp/partials/_blog.html' %}
#             {% include 'templates_myapp/partials/_blog.html' %}
#         </div>
#     </div>
# </div>

#? 1) " {% block content %} " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir blokun (block) başlanğıcını göstərir. "content" adlı bir blok yaratırıq. Bu blok, alt şablonlarda doldurulacaq və fərqli məzmunlar göstərəcəkdir. Yəni bu kodu əlavə etdikdən sonra "index.html" adlı şablonda "content" adlı bir blokun başlanğıcını göstərmiş oluruq.

#? 2) " <div class="container mt-3"> " - Burda neylədik? Bu kod, HTML-də bir konteyner (container) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="container mt-3"" hissəsi isə bu bölmənin "bootstrap"un "container" sinifinə ve "mt-3" sinifinə aid olduğunu göstərir. "container" sinifi, içərisindəki məzmunu mərkəzləşdirir və genişliyini müəyyən bir maksimuma qədər məhdudlaşdırır. "mt-3" sinifi isə bu bölmənin üstündə 3 vahid boşluq (margin-top) əlavə edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki məzmun mərkəzləşdirilmiş və genişliyi müəyyən bir maksimuma qədər məhdudlaşdırılmış olacaqdır və bu bölmənin üstündə 3 vahid boşluq olacaqdır.

#? 3) " <div class="row"> " - Burda neylədik? Bu kod, HTML-də bir sıra (row) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="row"" hissəsi isə bu bölmənin "bootstrap"un "row" sinifinə aid olduğunu göstərir. "row" sinifi, içərisindəki sütunların (columns) düzgün hizalanmasını təmin edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki sütunlar düzgün hizalanmış olacaqdır.

#? 4) " <div class="col-3"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-3"" hissəsi isə bu bölmənin "bootstrap"un "col-3" sinifinə aid olduğunu göstərir. "col-3" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sisteminde 3 sütun genişliyində olduğunu göstərir. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə genişliyi 3 sütun olacaqdır.

#? 5) " {% include 'partials/_categories.html' %} " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir şablonu daxil etmək (include) üçün istifadə olunur. "{% include 'partials/_categories.html' %}" hissəsi, "partials" adlı qovluğun içərisindəki "_categories.html" adlı şablonu cari şablona daxil edər. Yəni bu kodu əlavə etdikdən sonra "base.html" adlı şablonda "partials/_categories.html" adlı şablonun içərisindəki kodlar işlənəcək və nəticədə "base.html" adlı şablonda "partials/_categories.html" adlı şablonun içərisindəki kodlar görünəcəkdir.

#? 6) " </div> " - Burda neylədik? "class"ı "col-3" olan "div" elementini bağladıq.

#? 7) " <div class="col-9"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-9"" hissəsi isə bu bölmənin "bootstrap"un "col-9" sinifinə aid olduğunu göstərir. "col-9" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sisteminde 9 sütun genişliyində olduğunu göstərir. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə genişliyi 9 sütun olacaqdır.

#? 8) " <h1>Blogs</h1> " - Burda neylədik? Bu kod, HTML-də bir başlıq (heading) elementi yaratmaq üçün istifadə olunur. "h1" elementi, bir başlıq yaratmaq üçün istifadə olunur və çox vaxt ən əsas (ən mühüm) başlıq olaraq qəbul edilir. "Blogs" mətni isə bu başlığın məzmununu təşkil edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə böyük və diqqətçəkən şəkildə "Blogs" yazısı görünəcəkdir.

#? 9) " <hr> " - Burda neylədik? Bu kod, HTML-də bir üfüqi xətt (horizontal rule) elementi yaratmaq üçün istifadə olunur. "hr" elementi, məzmunu vizual olaraq bölmək və ya ayırmaq üçün istifadə olunur. Yəni bu kodu əlavə etdikdən sonra veb-səhifənizdə "Blogs" başlığının altında bir üfüqi xətt görünəcəkdir.

#? 10) " {% include 'templates_myapp/partials/_blog.html' %} " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir şablonu daxil etmək (include) üçün istifadə olunur. "{% include 'templates_myapp/partials/_blog.html' %}" hissəsi, "templates_myapp" adlı qovluğun içərisindəki "partials" adlı qovluğun içərisindəki "_blog.html" adlı şablonu cari şablona daxil edər. Yəni bu kodu əlavə etdikdən sonra "base.html" adlı şablonda "templates_myapp/partials/_blog.html" adlı şablonun içərisindəki kodlar işlənəcək və nəticədə "base.html" adlı şablonda "templates_myapp/partials/_blog.html" adlı şablonun içərisindəki kodlar görünəcəkdir və bu kodu 4 dəfə yazdığımız üçün "base.html" adlı şablonda "templates_myapp/partials/_blog.html" adlı şablonun içərisindəki kodlar 4 dəfə işlənəcək və nəticədə "base.html" adlı şablonda "templates_myapp/partials/_blog.html" adlı şablonun içərisindəki kodlar 4 dəfə görünəcəkdir.

#? 11) " </div> " - Burda neylədik? "class"ı "col-9" olan "div" elementini bağladıq.

#? 12) " </div> " - Burda neylədik? "class"ı "row" olan "div" elementini bağladıq.

#? 13) " </div> " - Burda neylədik? "class"ı "container mt-3" olan "div" elementini bağladıq.

#? 14) " {% endblock %} " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir blokun (block) sonunu göstərir. "content" adlı blokun sonunu göstərmiş oluruq. Yəni bu kodu əlavə etdikdən sonra "index.html" adlı şablonda "content" adlı blokun sonunu göstərmiş oluruq.

#! "blog.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 16) Daha sonra "myproject" adlı əsas qovluğun içərisində "myapp" adlı qovluğun içərisində olan "templates" adlı bir qovluq var idi. Bu qovluğun içərisində "templates_myapp" adlı bir qovluq var idi. Bu qovluğun içərisində isə "blog-details.html" adlı bir fayl var idi. O fayla aşağıdakı kodu yazırıq:

# {% block content %}

# <div class="container mt-3">
#     <div class="row">
#         <div class="col-3">

#             {% include 'partials/_categories.html' %}

#         </div>

#         <div class="col-9">
#             <h1>Blogs Details {{ id }}</h1>
#             <hr>
#         </div>
#     </div>
# </div>

# {% endblock %}

#? 1) " {% block content %} " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir blokun (block) başlanğıcını göstərir. "content" adlı bir blok yaratırıq. Bu blok, alt şablonlarda doldurulacaq və fərqli məzmunlar göstərəcəkdir. Yəni bu kodu əlavə etdikdən sonra "index.html" adlı şablonda "content" adlı bir blokun başlanğıcını göstərmiş oluruq.

#? 2) " <div class="container mt-3"> " - Burda neylədik? Bu kod, HTML-də bir konteyner (container) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="container mt-3"" hissəsi isə bu bölmənin "bootstrap"un "container" sinifinə ve "mt-3" sinifinə aid olduğunu göstərir. "container" sinifi, içərisindəki məzmunu mərkəzləşdirir və genişliyini müəyyən bir maksimuma qədər məhdudlaşdırır. "mt-3" sinifi isə bu bölmənin üstündə 3 vahid boşluq (margin-top) əlavə edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki məzmun mərkəzləşdirilmiş və genişliyi müəyyən bir maksimuma qədər məhdudlaşdırılmış olacaqdır və bu bölmənin üstündə 3 vahid boşluq olacaqdır.

#? 3) " <div class="row"> " - Burda neylədik? Bu kod, HTML-də bir sıra (row) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="row"" hissəsi isə bu bölmənin "bootstrap"un "row" sinifinə aid olduğunu göstərir. "row" sinifi, içərisindəki sütunların (columns) düzgün hizalanmasını təmin edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki sütunlar düzgün hizalanmış olacaqdır.

#? 4) " <div class="col-3"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-3"" hissəsi isə bu bölmənin "bootstrap"un "col-3" sinifinə aid olduğunu göstərir. "col-3" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sisteminde 3 sütun genişliyində olduğunu göstərir. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə genişliyi 3 sütun olacaqdır.

#? 5) " {% include 'partials/_categories.html' %} " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir şablonu daxil etmək (include) üçün istifadə olunur. "{% include 'partials/_categories.html' %}" hissəsi, "partials" adlı qovluğun içərisindəki "_categories.html" adlı şablonu cari şablona daxil edər. Yəni bu kodu əlavə etdikdən sonra "base.html" adlı şablonda "partials/_categories.html" adlı şablonun içərisindəki kodlar işlənəcək və nəticədə "base.html" adlı şablonda "partials/_categories.html" adlı şablonun içərisindəki kodlar görünəcəkdir.

#? 6) " </div> " - Burda neylədik? "class"ı "col-3" olan "div" elementini bağladıq.

#? 7) " <div class="col-9"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-9"" hissəsi isə bu bölmənin "bootstrap"un "col-9" sinifinə aid olduğunu göstərir. "col-9" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sisteminde 9 sütun genişliyində olduğunu göstərir. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə genişliyi 9 sütun olacaqdır.

#? 8) " <h1>Blogs Details {{ id }}</h1> " - Burda neylədik? Bu kod, HTML-də bir başlıq (heading) elementi yaratmaq üçün istifadə olunur. "h1" elementi, bir başlıq yaratmaq üçün istifadə olunur və çox vaxt ən əsas (ən mühüm) başlıq olaraq qəbul edilir. "Blogs Details {{ id }}" mətni isə bu başlığın məzmununu təşkil edir. "{{ id }}" hissəsi isə Django-nun şablon dilində bir dəyişən (variable) yer tutucusudur. Bu yer tutucu, şablon işlənərkən "id" adlı dəyişənin dəyəri ilə əvəz olunacaqdır. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə böyük və diqqətçəkən şəkildə "Blogs Details" yazısı görünəcəkdir və bu yazının yanında "id" adlı dəyişənin dəyəri də görünəcəkdir.

#? 9) " <hr> " - Burda neylədik? Bu kod, HTML-də bir üfüqi xətt (horizontal rule) elementi yaratmaq üçün istifadə olunur. "hr" elementi, məzmunu vizual olaraq bölmək və ya ayırmaq üçün istifadə olunur. Yəni bu kodu əlavə etdikdən sonra veb-səhifənizdə "Blogs" başlığının altında bir üfüqi xətt görünəcəkdir.

#? 10) " </div> " - Burda neylədik? "class"ı "col-9" olan "div" elementini bağladıq.

#? 11) " </div> " - Burda neylədik? "class"ı "row" olan "div" elementini bağladıq.

#? 12) " </div> " - Burda neylədik? "class"ı "container mt-3" olan "div" elementini bağladıq.

#? 13) " {% endblock %} " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir blokun (block) sonunu göstərir. "content" adlı blokun sonunu göstərmiş oluruq. Yəni bu kodu əlavə etdikdən sonra "index.html" adlı şablonda "content" adlı blokun sonunu göstərmiş oluruq.

#! "blog-details.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#* Bunların hamısın belə yazdıqdan sonra, 

#* "http://127.0.0.1:8000/user" və "http://127.0.0.1:8000/user/index" ünvanına daxil olduqda "index.html" adlı bir səhifə göstəriləcəkdir və bu dəfə bu ünavnlarda "card"ların hamısı eyni olacaqdır. Çünki biz "base.html" adlı faylın içərisindəki "card mb-3"lərin hamısını deaktiv etmişdik və yalnız bir "card mb-3"ü kopyalayaraq "templates_myapp/partials/_blog.html" adlı fayla yapışdırmışdıq. Daha sonra isə "base.html" adlı faylın içərisində aşağıdakı kodu yazmışdıq. Amma bu dəfə biz dinamik hala gətirmiş olduq. Yəni birdən çox səhifə yaratdıq və "navbar"ı ayrı "card"ları ayrı yerdən inteqrasiya etmiş olduq.

#* "http://127.0.0.1:8000/user/blogs" ünvanına daxil olduqda "blog.html" adlı bir səhifə göstəriləcəkdir və bu dəfə bu ünavnlarda "card"ların hamısı eyni olacaqdır. Çünki biz "base.html" adlı faylın içərisindəki "card mb-3"lərin hamısını deaktiv etmişdik və yalnız bir "card mb-3"ü kopyalayaraq "templates_myapp/partials/_blog.html" adlı fayla yapışdırmışdıq. Daha sonra isə "base.html" adlı faylın içərisində aşağıdakı kodu yazmışdıq. Amma bu dəfə biz dinamik hala gətirmiş olduq. Yəni birdən çox səhifə yaratdıq və "navbar"ı ayrı "card"ları ayrı yerdən inteqrasiya etmiş olduq.

#* "http://127.0.0.1:8000/user/blogs/1" və "http://127.0.0.1:8000/user/blogs/5" və s. ünvanlarına daxil olduqda isə "blog-details.html" adlı bir səhifə göstəriləcəkdir və bu dəfə bu ünavnlarda "card"ların hamısı eyni olacaqdır. Çünki biz "base.html" adlı faylın içərisindəki "card mb-3"lərin hamısını deaktiv etmişdik və yalnız bir "card mb-3"ü kopyalayaraq "templates_myapp/partials/_blog.html" adlı fayla yapışdırmışdıq. Daha sonra isə "base.html" adlı faylın içərisində aşağıdakı kodu yazmışdıq. Amma bu dəfə biz dinamik hala gətirmiş olduq. Yəni birdən çox səhifə yaratdıq və "navbar"ı ayrı "card"ları ayrı yerdən inteqrasiya etmiş olduq. "blog-details" səhifəsində isə "card"lar olmayacaqdır. Çünki onları əlavə etmədik.


# *******************************


#& 18) Page Links

#^ 1) Bunları yazmamışdan öncə "base.html"da " <!-- & 9) Öncə yaratdığımız ana qovluq olan "myproject" adlı qovluğun içərisində "templates" adlı bir qovluq yaratmalıyıq. --> " bu hissəyə aid olanı deaktiv edirik. Amma " {% block content %} {% endblock %} " bu hissəni saxlayırıq hələki silmirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 2) Daha sonra "index.html"da " <!--& 12) Bu dəfə ana qovluq olan "myproject" adlı qovluğun içərisində yox bu çölündə "static" adlı bir qovluq yaradaq səhifələrin arxa-fon rəngini dəyişək va ana səhifəyə yəni "index.html"a ordan bir şəkil əlavə edək. --> " və " <!--& 13) Hər bir səhifənin özünə bir "css" faylı əlavə edək. --> " bu hissəyə aid olanı deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 3) Ardınca "myproject" adlı əsas qovluğun içərisində "myapp" adlı qovluğun içərisində olan "templates" adlı bir qovluq var idi. Bu qovluğun içərisində "templates_myapp" adlı bir qovluq var idi. Bu qovluğun içərisində isə "css" adlı bir qovluq var idi. Bu qovluğun içərisində "home.css" adlı bir fayl var. O faylında " /*& 13) Hər bir səhifənin özünə bir "css" faylı əlavə edək. */ " u hissəyə aid olanı deaktiv edirik. Yəni ümumi deaktiv edirik elə. (Bunları keçən dərs deaktiv etmişdik)

#^ 4) "base.html"da " <!--& 15) Bootstrap ile Dizayn verərək səhifəmizi gözəlləşdirək. --> " bu hissəyə aid olan "navbar"ı deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 5) "base.html"da " <!--& 15) Bootstrap ile Dizayn verərək səhifəmizi gözəlləşdirək. --> " bu hissəyə aid olan "list-group"u deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 6) "base.html"da " <!--& 15) Bootstrap ile Dizayn verərək səhifəmizi gözəlləşdirək. --> " bu hissəyə aid olan "card mb-3"lərin hamısın deaktiv edirik. Yalnız bir "card mb-3"ü kopyalayırıq. (Bunları keçən dərs deaktiv etmişdik)

#^ 7) "base.html"da " <!--& 16) Partial Templates ilə işləmək. --> " bu hissəyə aid olan "includ"u deaktiv edirik. Yəni " {% include 'partials/_navbar.html' %} " bu kodu deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 8) "base.html"da "class"ı "container" olana aid hərşeyi deaktiv edirik. Yəni " <div class="container"> "in içində olan hərşeyi deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 9) "base.html"da olan bütün " {% block content %} {% endblock %} " bunları silirik. Yəni "base.html"da " {% block content %} {% endblock %} " bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 10) "base.html"da "  <!--& 16) Partial Templates ilə işləmək. --> " bu hissəyə aid olan "{% include 'templates_myapp/partials/_blog.html' %}" bunların hamısın sildik. Yəni "base.html"da "{% include 'templates_myapp/partials/_blog.html' %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 11) "index.html"da "{% block content %}" və ondan bir qədər aşağıda olan "{% endblock %}" silirik. Yəni "index.html"da "{% block content %}" və "{% endblock %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs silmişdik)

#^ 12) "blog.html"da "{% block content %}" və "{% endblock %}" silirik. Yəni "index.html"da "{% block content %}" və "{% endblock %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs silmişdik)

#^ 13) "blog.html"da "{% block content %} <h1>Blogs Details {{ id }}</h1> {% endblock %}" silirik. Yəni "index.html"da "{% block content %} <h1>Blogs Details {{ id }}</h1> {% endblock %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır.  (Bunları keçən dərs silmişdik)

#^ 14) "index.html" faylının içində <!--& 17) Bu dəfə hər səhifəyə özəl olsun. Yəni biraz daha dinamik hala gətirək. -->" bu hissəyə aid olan "{% include 'templates_myapp/partials/_blog.html' %}" bunların hamısın sildik. Yəni "index.html"da "{% include 'templates_myapp/partials/_blog.html' %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 15) "blog.html" faylının içində <!--& 17) Bu dəfə hər səhifəyə özəl olsun. Yəni biraz daha dinamik hala gətirək. -->" bu hissəyə aid olan "{% include 'templates_myapp/partials/_blog.html' %}" bunların hamısın sildik. Yəni "blog.html"da "{% include 'templates_myapp/partials/_blog.html' %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#? 1) "urls.py" adlı faylın içərisində aşağıdakı kodu yazırıq:

# from django.urls import path

# from . import views

# # http://127.0.0.1:8000/blogs => blogs

# urlpatterns = [
#     path('', views.index, name='home page'),
#     path('index', views.index, name='home page'),
#     path('blogs', views.blogs, name='blogs'),
#     path('blogs/<int:id>', views.blog_details, name='blog details'),
# ]

#? 1) " from django.urls import path " - Burda neylədik? "path" adlı bir funksiyanı "django.urls" modulundan idxal etdik. Bu funksiya, URL-ləri müəyyən etmək və onlara uyğun görünüşləri (views) təyin etmək üçün istifadə olunur. "path" funksiyası, URL nümunələrini və onlara uyğun görünüşləri təyin etmək üçün istifadə olunur. Bu, Django proyektinizin URL-lərini idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir.

#? 2) " from . import views " - Burda neylədik? "views" adlı bir modulu cari qovluqdan (yəni "myapp" adlı tətbiqin içərisindən) idxal etdik. Bu modul, URL-lərə uyğun görünüşləri (views) təyin etmək üçün istifadə olunur. "views" modulu, Django proyektinizin görünüşlərini (views) ehtiva edir və bu görünüşlər, URL-lərə uyğun olaraq istifadəçilərə göstəriləcək səhifələri təyin edir. Bu, Django proyektinizin URL-lərini idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir.

#? 3) " urlpatterns = [path('', views.index, name='home page'),]" - Burda neylədik? "urlpatterns" adlı bir siyahı yaratdıq və bu siyahıya "path" funksiyasını istifadə edərək bir URL nümunəsi əlavə etdik. Bu nümunə, boş URL (yəni "http://127.0.0.1:8000/") üçün "views.index" adlı bir görünüşü təyin edir və bu görünüşə "home page" adını verir. Bu, Django proyektinizin URL-lərini idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. Bu nümunə, istifadəçilərin "http://127.0.0.1:8000/" URL-ə daxil olduqda "views.index" adlı görünüşün göstəriləcəyini təyin edir. "name='home page'" hissəsi isə bu URL nümunəsinə "home page" adını verir, bu da URL-ləri daha asan idarə etməyə və onlara istinad etməyə kömək edir.

#? 4) " path('index', views.index, name='home page')," - Burda neylədik? "path" funksiyasını istifadə edərək bir URL nümunəsi əlavə etdik. Bu nümunə, "index" URL-i (yəni "http://127.0.0.1:8000/index") üçün "views.index" adlı bir görünüşü təyin edir və bu görünüşə "home page" adını verir. Bu, Django proyektinizin URL-lərini idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. Bu nümunə, istifadəçilərin "http://127.0.0.1:8000/index" URL-ə daxil olduqda "views.index" adlı görünüşün göstəriləcəyini təyin edir. "name='home page'" hissəsi isə bu URL nümunəsinə "home page" adını verir, bu da URL-ləri daha asan idarə etməyə və onlara istinad etməyə kömək edir. Bu nümunə, istifadəçilərin həm "http://127.0.0.1:8000/" həm də "http://127.0.0.1:8000/index" URL-lərinə daxil olduqda eyni görünüşün göstəriləcəyini təmin edir.

#? 5) " path('blogs', views.blogs, name='blogs'), " - Burda neylədik? "path" funksiyasını istifadə edərək bir URL nümunəsi əlavə etdik. Bu nümunə, "blogs" URL-i (yəni "http://127.0.0.1:8000/blogs") üçün "views.blogs" adlı bir görünüşü təyin edir və bu görünüşə "blogs" adını verir. Bu, Django proyektinizin URL-lərini idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. Bu nümunə, istifadəçilərin "http://127.0.0.1:8000/blogs" URL-ə daxil olduqda "views.blogs" adlı görünüşün göstəriləcəyini təyin edir. "name='blogs'" hissəsi isə bu URL nümunəsinə "blogs" adını verir, bu da URL-ləri daha asan idarə etməyə və onlara istinad etməyə kömək edir.

#? 6) " path('blogs/<int:id>', views.blog_details, name='blog details'), " - Burda neylədik? "path" funksiyasını istifadə edərək bir URL nümunəsi əlavə etdik. Bu nümunə, "blogs/<int:id>" URL-i (yəni "http://127.0.0.1:8000/blogs/1", "http://127.0.0.1:8000/blogs/5" və s.) üçün "views.blog_details" adlı bir görünüşü təyin edir. Bu nümunədə "<int:id>" hissəsi, URL-də bir tam ədəd (integer) parametrini qəbul edir və bu parametr "id" adlandırılır. Bu, Django proyektinizin URL-lərini idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. Bu nümunə, istifadəçilərin "http://127.0.0.1:8000/blogs/1", "http://127.0.0.1:8000/blogs/5" və s. URL-lərinə daxil olduqda "views.blog_details" adlı görünüşün göstəriləcəyini təyin edir. Bu nümunə, istifadəçilərin "blogs/1", "blogs/5" və s. kimi URL-lərə daxil olduqda eyni görünüşün göstəriləcəyini təmin edir, lakin bu görünüşdə "id" parametrinin dəyəri fərqli olacaqdır. Bu, dinamik URL-lər yaratmağa və onlara uyğun görünüşləri təyin etməyə imkan verir. "name='blog details'" hissəsi isə bu URL nümunəsinə "blog details" adını verir, bu da URL-ləri daha asan idarə etməyə və onlara istinad etməyə kömək edir.

#! "urls.py" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 2) "_navbar.html" faylına aşağıdakı kodları yazırıq.

# <nav class="navbar navbar-dark bg-primary navbar-expand-lg">
#     <div class="container">
#         <a class="navbar-brand" href="{% url 'home' %}">Blogapp</a>
#         <ul class="navbar-nav me-auto">
#             <li class="nav-item">
#                 <a class="nav-link" href="{% url 'home' %}">Home</a>
#             </li>
#             <li class="nav-item">
#                 <a class="nav-link" href="{% url 'blogs' %}">Blogs</a>
#             </li>
#         </ul>
#     </div>
# </nav>

#? 1) " <nav class="navbar navbar-dark bg-primary navbar-expand-lg"> " - Burda neylədik? Bu kod, HTML-də bir naviqasiya çubuğu (navbar) yaratmaq üçün istifadə olunur. "nav" elementi, naviqasiya çubuğunu təyin edir. "class="navbar navbar-dark bg-primary navbar-expand-lg"" hissəsi isə bu naviqasiya çubuğunun "bootstrap"un "navbar" komponentinin tərkib hissəsi olduğunu göstərir. "navbar-dark" sinifi, naviqasiya çubuğunun qaranlıq bir tema ilə görünməsini təmin edər. "bg-primary" sinifi, naviqasiya çubuğunun arxa plan rəngini "bootstrap"un əsas rəngi olan mavi edər. "navbar-expand-lg" sinifi isə naviqasiya çubuğunun geniş ekranlarda genişlənməsini təmin edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdə mavi arxa planlı və qaranlıq temalı bir naviqasiya çubuğu görünəcəkdir.

#? 2) " <div class="container"> " - Burda neylədik? Bu kod, HTML-də bir konteyner (container) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="container"" hissəsi isə bu bölmənin "bootstrap"un "container" sinifinə aid olduğunu göstərir. "container" sinifi, içərisindəki məzmunu mərkəzləşdirir və genişliyini müəyyən bir maksimuma qədər məhdudlaşdırır. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki məzmun mərkəzləşdirilmiş və genişliyi müəyyən bir maksimuma qədər məhdudlaşdırılmış olacaqdır.

#? 3) " <a class="navbar-brand" href="{% url 'home' %}">Blogapp</a> " - Burda neylədik? Bu kod, HTML-də bir bağlantı (link) elementi yaratmaq üçün istifadə olunur. "a" elementi, bir bağlantı yaratmaq üçün istifadə edilir. "class="navbar-brand"" hissəsi isə bu bağlantının "bootstrap"un "navbar-brand" sinifinə aid olduğunu göstərir. "navbar-brand" sinifi, naviqasiya çubuğunda bir marka (brand) və ya logo yaratmaq üçün istifadə edilir. "href="{% url 'home' %}"" hissəsi isə bu bağlantının hara yönləndiriləcəyini müəyyən edər. "{% url 'home' %}" hissəsi, Django-nun şablon dilində bir URL yer tutucusudur və bu yer tutucu, "home" adlı URL nümunəsinin URL-ə çevrilməsini təmin edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdə naviqasiya çubuğunda "Blogapp" adlı bir bağlantı görünəcəkdir və bu bağlantıya kliklədikdə istifadəçi "home" adlı URL-ə yönləndiriləcəkdir.

#? 4) " <ul class="navbar-nav me-auto"> " - Burda neylədik? Bu kod, HTML-də bir sıralanmamış siyahı (unordered list) elementi yaratmaq üçün istifadə olunur. "ul" elementi, bir sıralanmamış siyahı yaratmaq üçün istifadə edilir. "class="navbar-nav me-auto"" hissəsi isə bu siyahının "bootstrap"un "navbar-nav" sinifinə ve "me-auto" sinifinə aid olduğunu göstərir. "navbar-nav" sinifi, naviqasiya çubuğunda bir siyahı yaratmaq üçün istifadə edilir. "me-auto" sinifi ise siyahının sağa hizalanmasını təmin edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdə naviqasiya çubuğunda sağa hizalanmış bir sıralanmamış siyahı görünəcəkdir.

#? 5) " <li class="nav-item"> " - Burda neylədik? Bu kod, HTML-də bir siyahı elementi (list item) yaratmaq üçün istifadə edilir. "li" elementi, bir siyahı elementi yaratmaq üçün istifadə edilir. "class="nav-item"" hissəsi isə bu siyahının "bootstrap"un "nav-item" sinifinə aid olduğunu göstərir. "nav-item" sinifi, naviqasiya çubuğunda bir siyahı elementi yaratmaq üçün istifadə edilir. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdə naviqasiya çubuğunda bir siyahı elementi görünəcəkdir.

#? 6) " a class="nav-link" href="{% url 'home' %}">Home</a> " - Burda neylədik? Bu kod, HTML-də bir bağlantı (link) elementi yaratmaq üçün istifadə olunur. "a" elementi, bir bağlantı yaratmaq üçün istifadə edilir. "class="nav-link"" hissəsi isə bu bağlantının "bootstrap"un "nav-link" sinifinə aid olduğunu göstərir. "nav-link" sinifi, naviqasiya çubuğunda bir bağlantı yaratmak üçün istifadə edilir. "href="{% url 'home' %}"" hissesi ise bu bağlantının hara yönləndiriləcəyini müəyyən edər. "{% url 'home' %}" hissesi, Django-nun şablon dilində bir URL yer tutucusudur ve bu yer tutucu, "home" adlı URL nümunəsinin URL-ə çevrilməsini təmin edər. Yəni bu kodu əlavə etdikten sonra veb səhifənizdə naviqasiya çubuğunda "Home" adlı bir bağlantı görünəcəkdir ve bu bağlantıya kliklədikdə istifadəçi "home" adlı URL-ə yönləndiriləcəkdir.

#? 7) " </li> " - Burda neylədik? "class"ı "nav-item" olan birinci "li" elementini bağladıq.

#? 8) " <li class="nav-item"> " - Burda neylədik? Bu kod, HTML-də bir siyahı elementi (list item) yaratmaq üçün istifadə edilir. "li" elementi, bir siyahı elementi yaratmaq üçün istifadə edilir. "class="nav-item"" hissəsi isə bu siyahının "bootstrap"un "nav-item" sinifinə aid olduğunu göstərir. "nav-item" sinifi, naviqasiya çubuğunda bir siyahı elementi yaratmaq üçün istifadə edilir. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdə naviqasiya çubuğunda bir siyahı elementi görünəcəkdir.

#? 9) " <a class="nav-link" href="{% url 'blogs' %}">Blogs</a> " - Burda neylədik?  kod, HTML-də bir bağlantı (link) elementi yaratmaq üçün istifadə olunur. "a" elementi, bir bağlantı yaratmaq üçün istifadə edilir. "class="nav-link"" hissəsi isə bu bağlantının "bootstrap"un "nav-link" sinifinə aid olduğunu göstərir. "nav-link" sinifi, naviqasiya çubuğunda bir bağlantı yaratmak üçün istifadə edilir. "href="{% url 'blogs' %}"" hissesi ise bu bağlantının hara yönləndiriləcəyini müəyyən edər. "{% url 'blogs' %}" hissesi, Django-nun şablon dilində bir URL yer tutucusudur ve bu yer tutucu, "blogs" adlı URL nümunəsinin URL-ə çevrilməsini təmin edər. Yəni bu kodu əlavə etdikten sonra veb səhifənizdə naviqasiya çubuğunda "Blogs" adlı bir bağlantı görünəcəkdir ve bu bağlantıya kliklədikdə istifadəçi "blogs" adlı URL-ə yönləndiriləcəkdir.

#? 10) " </li> " - Burda neylədik? "class"ı "nav-item" olan ikini "li" elementini bağladıq.

#? 11) " </ul> " - Burda neylədik? "class"ı "navbar-nav me-auto" olan "ul" elementini bağladıq.

#? 12) " </div> " -  Burda neylədik? "class"ı "container" olan "div" elementini bağladıq.

#? 13) " </nav> " -  Burda neylədik? "class"ı "navbar navbar-dark bg-primary navbar-expand-lg" olan "nav" elementini bağladıq.

#! "_navbar.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 3) "_blog.html" faylına aşağıdakı kodları yazırıq.

# {% load static %}

# <div class="card mb-3">
#     <div class="row">
#         <div class="col-md-3">
#             <img src="{% static 'images/all.jpeg' %}" alt="all_web_programer" class="img-fluid">
#         </div>
#         <div class="col-md-9">
#             <div class="card-body">
#                 <a href="{% url 'blog-details' 1 %}">
#                Tam Veb Proqramlaşdırma Kursu</h5></a>
#                 <p class="card-text">Lorem ipsum dolor sit amet consectetur adipisicing elit. Ipsam, saepe.</p>
#             </div>
#         </div>
#     </div>
# </div>

#? 1) " {% load static %} " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində statik faylları (static files) istifadə etmək üçün tələb olunan bir direktivdir. "{% load static %}" hissəsi, Django-nun statik faylları idarəetmə sistemini şablonda istifadə etməyə imkan verir. Bu direktiv, şablonda "{% static 'path/to/file' %}" kimi ifadələrdən istifadə edərək statik fayllara (məsələn, şəkillər, CSS faylları, JavaScript faylları) müraciət etməyə imkan verir. Yəni bu kodu əlavə etdikdən sonra veb-səhifənizdəki statik fayllara düzgün şəkildə müraciət edə biləcəksiniz.

#? 2) " <div class="card mb-3"> " - Burda neylədik? Bu kod, HTML-də bir kart (card) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card mb-3"" hissəsi isə bu bölmənin "bootstrap"un "card" sinifinə və "mb-3" sinfinə aid olduğunu göstərir. "card" sinfi bir kart komponenti yaratmaq üçün istifadə olunur və daxilindəki elementləri xüsusi bir stil (üslub) ilə göstərir. "mb-3" sinfi isə bu blokun (bölmənin) alt hissəsinə 3 vahidlik boşluq (margin-bottom) əlavə edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə xüsusi stilə malik bir kart görünəcək və bu kartın altında 3 vahidlik boşluq buraxılacaqdır.

#? 3) " <div class="row"> " - Burda neylədik? Bu kod, HTML-də bir sıra (row) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="row"" hissəsi isə bu bölmənin "bootstrap"un "row" sinifinə aid olduğunu göstərir. "row" sinifi, içərisindəki sütunların (columns) düzgün hizalanmasını təmin edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki sütunlar düzgün hizalanmış olacaqdır.

#? 4) " <div class="col-md-3">" - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-3"" hissəsi isə bu bölmənin "bootstrap"un "col-md-3" sinifinə aid olduğunu göstərir. "col-md-3" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 3 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 3 sütun olacaq şəkildə hizalanacaqdır.

#? 5) " <img src="{% static 'images/react.jpeg' %}" alt="react" class="img-fluid">" - Burda neylədik? Bu kod, HTML-də bir şəkil (image) elementi yaratmaq üçün istifadə olunur. "<img>"" elementi səhifəyə şəkil yerləşdirmək üçün istifadə edilir. "src="{% static 'images/react.jpeg' %}"" hissəsi bu şəklin mənbəyini (yerini) təyin edir və Django-nun statik faylları idarəetmə sistemindən istifadə edərək "images/react.jpeg" faylını yükləyir. "alt="react"" hissəsi şəklin alternativ mətnini bildirir; bu mətn şəkil yüklənmədikdə və ya əlilliyi olan şəxslərin ekranoxuyucu (accessibility) proqramları tərəfindən istifadə olunur. "class="img-fluid"" hissəsi isə bu şəklin Bootstrap-ın "img-fluid" sinfinə aid olduğunu göstərir; bu sinif şəklin yerləşdiyi konteynerin (blokun) genişliyinə uyğun olaraq avtomatik ölçüləndirilməsini (responsivliyini) təmin edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə "images/react.jpeg" faylındakı şəkil görünəcək və həmin şəkil yerləşdiyi blokun genişliyinə görə avtomatik olaraq formalaşacaqdır.

#? 6) " </div> " - Burda neylədik? "class"ı "col-md-3" olan "div" elementini bağladıq.

#? 7) " <div class="col-md-9"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-9"" hissəsi isə bu bölmənin "bootstrap"un "col-md-9" sinifinə aid olduğunu göstərir. "col-md-9" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 9 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 9 sütun olacaq şəkildə hizalanacaqdır.

#? 8) " <div class="card-body"> " - Burda neylədik? Bu kod, HTML-də bir kartın (card) içərisindəki məzmunu (content) yerləşdirmək üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card-body"" hissəsi isə bu bölmənin "bootstrap"un "card-body" sinifinə aid olduğunu göstərir. "card-body" sinifi, bir kartın içərisindəki məzmunu xüsusi bir stil (üslub) ilə göstərir və kartın əsas hissəsini təşkil edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdəki bu bölmə kartın içərisindəki məzmunu xüsusi bir stil ilə göstərəcəkdir.

#? 9) " <a href="{% url 'blog-details' 1 %}">Tam Veb Proqramlaşdırma Kursu</a> " - Burda neylədik? Bu kod, HTML-də bir bağlantı (link) elementi yaratmaq üçün istifadə olunur. "a" elementi, bir bağlantı yaratmaq üçün istifadə olunur. href="{% url 'blog-details' 1 %}" hissəsi isə bu linkin hara yönləndiriləcəyini təyin edir. {% url 'blog-details' 1 %} ifadəsi Django-nun şablon dilində (template language) bir URL yer tutucusudur (placeholder) və bu yer tutucu, blog-details adlı URL strukturunun real URL-ə çevrilməsini təmin edir. Bu nümunədə blog-details adlı URL strukturu bir tam ədəd (integer) parametri qəbul edir və bu parametr 1 olaraq qeyd edilmişdir. Yəni, bu kodu əlavə etdikdən sonra veb-səhifənizdə "Tam Veb Proqramlaşdırma Kursu" adlı bir link görünəcək və bu linkə tıklandıqda istifadəçi blog-details adlı URL-ə yönləndiriləcək və həmin URL-də 1 parametri istifadə olunacaqdır.

#? 10) " <p class="card-text">Lorem ipsum dolor sit amet consectetur adipisicing elit. Ipsam, saepe.</p> " - Burda neylədik? Bu kod, HTML-də bir paraqraf (paragraph) elementi yaratmaq üçün istifadə olunur. "p" elementi, bir paraqraf yaratmaq üçün istifadə olunur. "class="card-text"" hissəsi isə bu paraqrafın Bootstrap-ın card-text sinfinə aid olduğunu göstərir. "card-text" sinfi kart daxilindəki mətni xüsusi bir stil (dizayn) ilə göstərmək üçün istifadə edilir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə "Lorem ipsum dolor sit amet consectetur adipisicing elit. Ipsam, saepe." mətni, kartın daxili mətni olaraq xüsusi bir tərtibatla görünəcəkdir.

#? 11) " </div> " - Burda neylədik? "class"ı "card-body" olan "div" elementini bağladıq.

#? 12) " </div> " - Burda neylədik? "class"ı "col-md-9" olan "div" elementini bağladıq.

#? 13) " </div> " - Burda neylədik? "class"ı "row" olan "div" elementini bağladıq.

#? 14) " </div> " - Burda neylədik? "class"ı "card mb-3" olan "div" elementini bağladıq.

#! "_blog.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 4) "index.html" adlı faylın içərisində aşağıdakı kodu yazırıq.

# {% for i in "xxxx" %}
#   {% include 'templates_myapp/partials/_blog.html' %}
# {% endfor %}

#? 1) "{% for i in "xxxx" %} " - Burda neylədik? Bu kod, Django-nun şablon dilində (template language) bir döngü (loop) başlatır. "for" teqi, bir siyahı (list) və ya digər təkrarlana bilən (iterable) obyekt üzərində döngü qurmaq üçün istifadə olunur. "i in "xxxx"" hissəsi, "xxxx" adlı bir stringin içərisindəki hər bir xarakteri "i" adlı bir dəyişənə təyin edir və döngünün hər iterasiyasında bu dəyişənə yeni bir xarakter təyin edilir. Yəni, bu kodu əlavə etdikdən sonra veb-səhifənizdə "xxxx" adlı stringin içərisindəki hər bir xarakter üçün döngü qurulacaq və hər iterasiyada "i" adlı dəyişənə yeni bir xarakter təyin ediləcəkdir.

#? 2) " {% include 'templates_myapp/partials/_blog.html' %} " - Burda neylədik? Bu kod, Django-nun şablon dilində (template language) bir şablon daxil etmə (include) teqidir. "{% include 'templates_myapp/partials/_blog.html' %}" ifadesi, "templates_myapp/partials/_blog.html" adlı bir şablonu cari şablona daxil eder. Bu, kodunuzu daha modul və yenidən istifadə edilə bilən vəziyyətə gətirməyinizə imkan yaradır. Yəni, bu kodu əlavə etdikdən sonra veb-səhifənizdə templates_myapp/partials/_blog.html adlı şablonun kontenti (içindəkilər) hər iterasiyada (dövrdə) dövr tərəfindən çağırılacaq və ekranda göstəriləcəkdir.

#? 3) " {% endfor %} " - Burda neylədik? Bu kod, Django-nun şablon dilində (template language) bir döngünün (loop) sonunu təyin edir. "{% endfor %}" ifadəsi, daha əvvəl başladılan for dövrünün (döngüsünün) sonunu göstərir. Yəni, bu kodu əlavə etdikdən sonra veb-səhifənizdəki for dövrü burada sona çatacaq və dövrün içindəki kod bloku hər iterasiyada işləyəcək şəkildə tamamlanacaqdır.

#! "index.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 5) "blog.html" adlı faylın içərisində aşağıdakı kodu yazırıq.

# {% for i in "xxxx" %}
#   {% include 'templates_myapp/partials/_blog.html' %}
# {% endfor %}

#? 1) "{% for i in "xxxx" %} " - Burda neylədik? Bu kod, Django-nun şablon dilində (template language) bir döngü (loop) başlatır. "for" teqi, bir siyahı (list) və ya digər təkrarlana bilən (iterable) obyekt üzərində döngü qurmaq üçün istifadə olunur. "i in "xxxx"" hissəsi, "xxxx" adlı bir stringin içərisindəki hər bir xarakteri "i" adlı bir dəyişənə təyin edir və döngünün hər iterasiyasında bu dəyişənə yeni bir xarakter təyin edilir. Yəni, bu kodu əlavə etdikdən sonra veb-səhifənizdə "xxxx" adlı stringin içərisindəki hər bir xarakter üçün döngü qurulacaq və hər iterasiyada "i" adlı dəyişənə yeni bir xarakter təyin ediləcəkdir.

#? 2) " {% include 'templates_myapp/partials/_blog.html' %} " - Burda neylədik? Bu kod, Django-nun şablon dilində (template language) bir şablon daxil etmə (include) teqidir. "{% include 'templates_myapp/partials/_blog.html' %}" ifadesi, "templates_myapp/partials/_blog.html" adlı bir şablonu cari şablona daxil eder. Bu, kodunuzu daha modul və yenidən istifadə edilə bilən vəziyyətə gətirməyinizə imkan yaradır. Yəni, bu kodu əlavə etdikdən sonra veb-səhifənizdə templates_myapp/partials/_blog.html adlı şablonun kontenti (içindəkilər) hər iterasiyada (dövrdə) dövr tərəfindən çağırılacaq və ekranda göstəriləcəkdir.

#? 3) " {% endfor %} " - Burda neylədik? Bu kod, Django-nun şablon dilində (template language) bir döngünün (loop) sonunu təyin edir. "{% endfor %}" ifadəsi, daha əvvəl başladılan for dövrünün (döngüsünün) sonunu göstərir. Yəni, bu kodu əlavə etdikdən sonra veb-səhifənizdəki for dövrü burada sona çatacaq və dövrün içindəki kod bloku hər iterasiyada işləyəcək şəkildə tamamlanacaqdır.

#! "blog.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#* Bunların hamısın belə yazdıqdan sonra, 

#* "http://127.0.0.1:8000/user" və "http://127.0.0.1:8000/user/index" ünvanına daxil olduqda "index.html" adlı bir səhifə göstəriləcəkdir və bu dəfə bu ünavnlarda "card"ların hamısı eyni olacaqdır. Çünki biz "base.html" adlı faylın içərisindəki "card mb-3"lərin hamısını deaktiv etmişdik və yalnız bir "card mb-3"ü kopyalayaraq "templates_myapp/partials/_blog.html" adlı fayla yapışdırmışdıq. Daha sonra isə "base.html" adlı faylın içərisində aşağıdakı kodu yazmışdıq. Amma bu dəfə biz dinamik hala gətirmiş olduq. Yəni birdən çox səhifə yaratdıq və "navbar"ı ayrı "card"ları ayrı yerdən inteqrasiya etmiş olduq. Əlavə olaraq biz bu dəfə "link"ləri dinamik hala gətirdik. Yəni yuxarıdakı "link"lərə kliklədikdə "index.html" və "blog.html" səhifələrinə yönləndiriləcəkdir. Əvvəlki dərslərdə isə bu "link"lər statik idi. Yəni kliklədikdə heç bir səhifəyə yönləndirmirdi.

#* "http://127.0.0.1:8000/user/blogs" ünvanına daxil olduqda "blog.html" adlı bir səhifə göstəriləcəkdir və bu dəfə bu ünavnlarda "card"ların hamısı eyni olacaqdır. Çünki biz "base.html" adlı faylın içərisindəki "card mb-3"lərin hamısını deaktiv etmişdik və yalnız bir "card mb-3"ü kopyalayaraq "templates_myapp/partials/_blog.html" adlı fayla yapışdırmışdıq. Daha sonra isə "base.html" adlı faylın içərisində aşağıdakı kodu yazmışdıq. Amma bu dəfə biz dinamik hala gətirmiş olduq. Yəni birdən çox səhifə yaratdıq və "navbar"ı ayrı "card"ları ayrı yerdən inteqrasiya etmiş olduq. Əlavə olaraq biz bu dəfə "link"ləri dinamik hala gətirdik. Yəni yuxarıdakı "link"lərə kliklədikdə "index.html" və "blog.html" səhifələrinə yönləndiriləcəkdir. Əvvəlki dərslərdə isə bu "link"lər statik idi. Yəni kliklədikdə heç bir səhifəyə yönləndirmirdi.

#* "http://127.0.0.1:8000/user/blogs/1" və "http://127.0.0.1:8000/user/blogs/5" və s. ünvanlarına daxil olduqda isə "blog-details.html" adlı bir səhifə göstəriləcəkdir və bu dəfə bu ünavnlarda "card"ların hamısı eyni olacaqdır. Çünki biz "base.html" adlı faylın içərisindəki "card mb-3"lərin hamısını deaktiv etmişdik və yalnız bir "card mb-3"ü kopyalayaraq "templates_myapp/partials/_blog.html" adlı fayla yapışdırmışdıq. Daha sonra isə "base.html" adlı faylın içərisində aşağıdakı kodu yazmışdıq. Amma bu dəfə biz dinamik hala gətirmiş olduq. Yəni birdən çox səhifə yaratdıq və "navbar"ı ayrı "card"ları ayrı yerdən inteqrasiya etmiş olduq. "blog-details" səhifəsində isə "card"lar olmayacaqdır. Çünki onları əlavə etmədik.Əlavə olaraq biz bu dəfə "link"ləri dinamik hala gətirdik. Yəni yuxarıdakı "link"lərə kliklədikdə "index.html" və "blog.html" səhifələrinə yönləndiriləcəkdir. Əvvəlki dərslərdə isə bu "link"lər statik idi. Yəni kliklədikdə heç bir səhifəyə yönləndirmirdi. Amma biz "blog-details" səhifəsinə heç bir "link" əlavə etmədik. Yəni bu səhifədə heç bir "link" olmayacaqdır. Çünki biz onu əlavə etmədik. Yəni bu səhifəyə yalnız "http://127.0.0.1:8000/user/blogs/1" və "http://127.0.0.1:8000/user/blogs/5" və s. ünvanlarına daxil olduqda daxil ola biləcəksiniz. 


# *******************************


#& 19) Dinamik Məlumatla Çalışma.

#^ 1) Bunları yazmamışdan öncə "base.html"da " <!-- & 9) Öncə yaratdığımız ana qovluq olan "myproject" adlı qovluğun içərisində "templates" adlı bir qovluq yaratmalıyıq. --> " bu hissəyə aid olanı deaktiv edirik. Amma " {% block content %} {% endblock %} " bu hissəni saxlayırıq hələki silmirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 2) Daha sonra "index.html"da " <!--& 12) Bu dəfə ana qovluq olan "myproject" adlı qovluğun içərisində yox bu çölündə "static" adlı bir qovluq yaradaq səhifələrin arxa-fon rəngini dəyişək va ana səhifəyə yəni "index.html"a ordan bir şəkil əlavə edək. --> " və " <!--& 13) Hər bir səhifənin özünə bir "css" faylı əlavə edək. --> " bu hissəyə aid olanı deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 3) Ardınca "myproject" adlı əsas qovluğun içərisində "myapp" adlı qovluğun içərisində olan "templates" adlı bir qovluq var idi. Bu qovluğun içərisində "templates_myapp" adlı bir qovluq var idi. Bu qovluğun içərisində isə "css" adlı bir qovluq var idi. Bu qovluğun içərisində "home.css" adlı bir fayl var. O faylında " /*& 13) Hər bir səhifənin özünə bir "css" faylı əlavə edək. */ " u hissəyə aid olanı deaktiv edirik. Yəni ümumi deaktiv edirik elə. (Bunları keçən dərs deaktiv etmişdik)

#^ 4) "base.html"da " <!--& 15) Bootstrap ile Dizayn verərək səhifəmizi gözəlləşdirək. --> " bu hissəyə aid olan "navbar"ı deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 5) "base.html"da " <!--& 15) Bootstrap ile Dizayn verərək səhifəmizi gözəlləşdirək. --> " bu hissəyə aid olan "list-group"u deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 6) "base.html"da " <!--& 15) Bootstrap ile Dizayn verərək səhifəmizi gözəlləşdirək. --> " bu hissəyə aid olan "card mb-3"lərin hamısın deaktiv edirik. Yalnız bir "card mb-3"ü kopyalayırıq. (Bunları keçən dərs deaktiv etmişdik)

#^ 7) "base.html"da " <!--& 16) Partial Templates ilə işləmək. --> " bu hissəyə aid olan "includ"u deaktiv edirik. Yəni " {% include 'partials/_navbar.html' %} " bu kodu deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 8) "base.html"da "class"ı "container" olana aid hərşeyi deaktiv edirik. Yəni " <div class="container"> "in içində olan hərşeyi deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 9) "base.html"da olan bütün " {% block content %} {% endblock %} " bunları silirik. Yəni "base.html"da " {% block content %} {% endblock %} " bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 10) "base.html"da "  <!--& 16) Partial Templates ilə işləmək. --> " bu hissəyə aid olan "{% include 'templates_myapp/partials/_blog.html' %}" bunların hamısın sildik. Yəni "base.html"da "{% include 'templates_myapp/partials/_blog.html' %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 11) "index.html"da "{% block content %}" və ondan bir qədər aşağıda olan "{% endblock %}" silirik. Yəni "index.html"da "{% block content %}" və "{% endblock %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs silmişdik)

#^ 12) "blog.html"da "{% block content %}" və "{% endblock %}" silirik. Yəni "index.html"da "{% block content %}" və "{% endblock %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs silmişdik)

#^ 13) "blog.html"da "{% block content %} <h1>Blogs Details {{ id }}</h1> {% endblock %}" silirik. Yəni "index.html"da "{% block content %} <h1>Blogs Details {{ id }}</h1> {% endblock %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır.  (Bunları keçən dərs silmişdik)

#^ 14) "index.html" faylının içində <!--& 17) Bu dəfə hər səhifəyə özəl olsun. Yəni biraz daha dinamik hala gətirək. -->" bu hissəyə aid olan "{% include 'templates_myapp/partials/_blog.html' %}" bunların hamısın sildik. Yəni "index.html"da "{% include 'templates_myapp/partials/_blog.html' %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 15) "blog.html" faylının içində <!--& 17) Bu dəfə hər səhifəyə özəl olsun. Yəni biraz daha dinamik hala gətirək. -->" bu hissəyə aid olan "{% include 'templates_myapp/partials/_blog.html' %}" bunların hamısın sildik. Yəni "blog.html"da "{% include 'templates_myapp/partials/_blog.html' %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 16) "views.py" adlı faylın içindəki " #& 8) " bu hissəyə aid olan bütün kodları silirik. Yəni "views.py"da " #& 8) " bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır.

#^ 17) "index.html" faylınını içində "<!--& 18) Page Links -->" bu hissəyə aid olan "{% for i in "xxxx" %} {% include 'templates_myapp/partials/_blog.html' %} {% endfor %}" bu kodu silirik. Yəni "index.html"da "{% for i in "xxxx" %} {% include 'templates_myapp/partials/_blog.html' %} {% endfor %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır.

#^ 18) "blog.html" faylınını içində "<!--& 18) Page Links -->" bu hissəyə aid olan "{% for i in "xxxx" %} {% include 'templates_myapp/partials/_blog.html' %} {% endfor %}" bu kodu silirik. Yəni "blog.html"da "{% for i in "xxxx" %} {% include 'templates_myapp/partials/_blog.html' %} {% endfor %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 19) "_blog.html" faylının içindəki "<!--& 18) Page Links -->" bu hissəyə aid olan bütün kodları silirik. Yəni "_blog.html"da "<!--& 18) Page Links -->" bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır. 


#? 1) "views.py" adlı faylın içərisində aşağıdakı kodları yazırıq.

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

#? 1) " from django.http.response import HttpResponse " - Burda neylədik? Bu kod, Django-nun "HTTP" cavablarını (HTTP responses) idarə etmək üçün istifadə olunan "HttpResponse" sinifini import edir. "HttpResponse" sinifi, bir "HTTP" cavabı yaratmaq və göndərmək üçün istifadə olunur. Bu sinifi import edərək, Django tətbiqinizdə "HTTP" cavabları yaratmaq və göndərmək üçün bu sinifi istifadə edə bilərsiniz. Yəni, bu kodu əlavə etdikdən sonra Django tətbiqinizdə "HTTP" cavabları yaratmaq və göndərmək üçün "HttpResponse" sinifini istifadə edə biləcəksiniz.

#? 2) " from django.shortcuts import render " - Burda neylədik? Bu kod, Django-nun şablonları (templates) "render" etmək üçün istifadə olunan "render" funksiyasını import edir. "render" funksiyası, bir "HTTP" cavabı yaratmaq və göndərmək üçün istifadə olunur və çox vaxt bir şablonu (template) "render" etmək üçün istifadə edilir. Bu funksiyanı import edərək, Django tətbiqinizdə şablonları "render" etmək və "HTTP" cavabları (responses) yaratmaq üçün ondan istifadə edə bilərsiniz. Yəni, bu kodu əlavə etdikdən sonra Django tətbiqinizdə şablonları "render" etmək və "HTTP" cavabları formalaşdırmaq üçün "render" funksiyasından istifadə edə biləcəksiniz.

#? 3) " data = { " - Burda neylədik? Bu kod, Python dilində bir dəyişən (variable) olan "data" adlı bir lüğət (dictionary) yaradır. Bu lüğət, "blogs" adlı bir açar (key) və ona aid olan bir siyahı (list) dəyəri (value) ehtiva edir. Bu siyahı, hər biri bir blogu təmsil edən bir neçə lüğətdən ibarətdir. Hər blog lüğəti, "id", "title", "image", "is_active", "is_home" və "description" kimi açarlara və onlara aid olan dəyərlərə malikdir. Yəni, bu kodu əlavə etdikdən sonra "data" adlı bir dəyişən yaranacaq və bu dəyişən içərisində bloglara aid məlumatları saxlayan bir lüğət olacaqdır.

#? 4) " {"id": 1, "title": "Tam Veb Proqramlaşdırma Kursu", "image": "images/all.jpeg", "is_active": True, "is_home": False,"description": "Çox gözəl bir kurs"}," - Burda neylədik? Bu kod, Python dilində bir lüğət (dictionary) yaradır. Bu lüğət, bir blogu təmsil edir və aşağıdakı açar-dəyər cütlərini ehtiva edir: "id": 1 - Bu açar, blogun unikal identifikatorunu (ID) təyin edir və dəyəri 1-dir. "title": "Tam Veb Proqramlaşdırma Kursu" - Bu açar, blogun başlığını (title) təyin edir və dəyəri "Tam Veb Proqramlaşdırma Kursu"dur. "image": "images/all.jpeg" - Bu açar, bloga aid olan şəkil yolunu (image path) təyin edir və dəyəri "images/all.jpeg"dir. "is_active": True - Bu açar, blogun aktiv olub olmadığını təyin edir və dəyəri True (doğru) olaraq təyin edilmişdir. "is_home": False - Bu açar, blogun ana səhifədə (home page) göstərilib göstərilməyəcəyini təyin edir və dəyəri False (yanlış) olaraq təyin edilmişdir. "description": "Çox gözəl bir kurs" - Bu açar, blog haqqında bir təsvir (description) təyin edir və dəyəri "Çox gözəl bir kurs"dur. Yəni, bu kodu əlavə etdikdən sonra bir blogu təmsil edən bir lüğət yaranacaq və bu lüğət içərisində blogun ID-si, başlığı, şəkil yolu, aktivlik vəziyyəti, ana səhifədə göstərilmə vəziyyəti və təsviri kimi məlumatlar saxlanacaqdır.

#? 5) " {"id": 2, "title": "Python kursu", "image": "images/python.jpeg", "is_active": True, "is_home": True, "description": "Çox gözəl bir kurs"}," - Burda neylədik? Bu kod, Python dilində bir lüğət (dictionary) yaradır. Bu lüğət, bir blogu təmsil edir və aşağıdakı açar-dəyər cütlərini ehtiva edir: "id": 2 - Bu açar, blogun unikal identifikatorunu (ID) təyin edir və dəyəri 1-dir. "title": "Python kursu" - Bu açar, blogun başlığını (title) təyin edir və dəyəri "Python kursu"dur. "image": "iimages/python.jpeg" - Bu açar, bloga aid olan şəkil yolunu (image path) təyin edir və dəyəri "images/python.jpeg"dir. "is_active": True - Bu açar, blogun aktiv olub olmadığını təyin edir və dəyəri True (doğru) olaraq təyin edilmişdir. "is_home": True - Bu açar, blogun ana səhifədə (home page) göstərilib göstərilməyəcəyini təyin edir və dəyəri True (doğru) olaraq təyin edilmişdir. "description": "Çox gözəl bir kurs" - Bu açar, blog haqqında bir təsvir (description) təyin edir və dəyəri "Çox gözəl bir kurs"dur. Yəni, bu kodu əlavə etdikdən sonra bir blogu təmsil edən bir lüğət yaranacaq və bu lüğət içərisində blogun ID-si, başlığı, şəkil yolu, aktivlik vəziyyəti, ana səhifədə göstərilmə vəziyyəti və təsviri kimi məlumatlar saxlanacaqdır.

#? 6) " {"id": 3, "title": "JavaScript kursu", "image": "images/javascript.jpeg", "is_active": False, "is_home": True,"description": "Çox gözəl bir kurs"} - Burda neylədik? Bu kod, Python dilində bir lüğət (dictionary) yaradır. Bu lüğət, bir blogu təmsil edir və aşağıdakı açar-dəyər cütlərini ehtiva edir: "id": 3 - Bu açar, blogun unikal identifikatorunu (ID) təyin edir və dəyəri 1-dir. "title": "JavaScript Kursu" - Bu açar, blogun başlığını (title) təyin edir və dəyəri "JavaScript Kursu"dur. "image": "images/javascript.jpeg" - Bu açar, bloga aid olan şəkil yolunu (image path) təyin edir və dəyəri "images/javascript.jpeg"dir. "is_active": False - Bu açar, blogun aktiv olub olmadığını təyin edir və dəyəri False (yanlış) olaraq təyin edilmişdir. "is_home": True - Bu açar, blogun ana səhifədə (home page) göstərilib göstərilməyəcəyini təyin edir və dəyəri True (doğru) olaraq təyin edilmişdir. "description": "Çox gözəl bir kurs" - Bu açar, blog haqqında bir təsvir (description) təyin edir və dəyəri "Çox gözəl bir kurs"dur. Yəni, bu kodu əlavə etdikdən sonra bir blogu təmsil edən bir lüğət yaranacaq və bu lüğət içərisində blogun ID-si, başlığı, şəkil yolu, aktivlik vəziyyəti, ana səhifədə göstərilmə vəziyyəti və təsviri kimi məlumatlar saxlanacaqdır.

#? 7) " ] " - Burda neylədik? Bu kod, Python dilində bir siyahının (list) sonunu təyin edir. Bu siyahı, "blogs" adlı bir açara aid olan dəyərdir və bu siyahının içərisində bir neçə lüğət (dictionary) var. Hər lüğət bir blogu təmsil edir və blogun ID-si, başlığı, şəkil yolu, aktivlik vəziyyəti, ana səhifədə göstərilmə vəziyyəti və təsviri kimi məlumatları ehtiva edir. Yəni, bu kodu əlavə etdikdən sonra "blogs" adlı açara aid olan siyahının sonu təyin edilmiş olacaqdır.

#? 8) " } " - Burda neylədik? Bu kod, Python dilində bir lüğətin (dictionary) sonunu təyin edir. Bu lüğət, "data" adlı bir dəyişənə təyin edilmişdir və bu lüğətin içərisində "blogs" adlı bir açar və ona aid olan bir siyahı dəyəri var. Bu siyahı, hər biri bir blogu təmsil edən bir neçə lüğətdən ibarətdir. Hər blog lüğəti, "id", "title", "image", "is_active", "is_home" və "description" kimi açarlara və onlara aid olan dəyərlərə malikdir. Yəni, bu kodu əlavə etdikdən sonra "data" adlı bir dəyişən yaranacaq və bu dəyişən içərisində bloglara aid məlumatları saxlayan bir lüğət olacaqdır.

#? 9) " def index(request): " - Burda neylədik? Bu kod, Python dilində bir funksiya (function) tanımlar. Bu funksiya, Django tətbiqinizdə bir görünüm (view) funksiyası olaraq istifadə ediləcəkdir. "def" açar sözü, bir funksiyanı təyin etmək (yaratmaq) üçün istifadə olunur. index isə bu funksiyanın adıdır və çox vaxt ana səhifə və ya başlanğıc səhifəsi üçün istifadə edilir. (request) hissəsi isə bu funksiyanın bir parametr qəbul etdiyini göstərir və bu parametr Django-nun HTTP sorğusunu (request) təmsil edir. Yəni, bu kodu əlavə etdikdən sonra index adlı bir funksiya təyin olunmuş olacaq və bu funksiya Django tətbiqinizdə bir view (görünüş) funksiyası kimi istifadə ediləcəkdir.

#? 10) " context = {"blogs": data["blogs"]} " - Burda neylədik? Bu kod, Python dilində bir dəyişən (variable) olan "context" adlı bir lüğət (dictionary) yaradır. Bu lüğət, "blogs" adlı bir açar və ona aid olan bir dəyər ehtiva edir. Bu dəyər, "data" adlı bir dəyişənin içərisindəki "blogs" adlı açara aid olan siyahıdır. Yəni, bu kodu əlavə etdikdən sonra "context" adlı bir dəyişən yaranacaq və bu dəyişən içərisində "blogs" adlı açara aid olan blog məlumatlarını saxlayan bir lüğət olacaqdır.

#? 11) " return render(request, "templates_myapp/index.html", context) " - Burda neylədik? Bu kod, Django-nun "render" funksiyasını istifadə edərək bir HTTP cavabı (response) yaratır və göndərir. "render" funksiyası üç parametr qəbul edir: request - Bu parametr, Django-nun HTTP sorğusunu (request) təmsil edir. "templates_myapp/index.html" - Bu parametr, "render" ediləcək şablonun (template) yolunu göstərir. Bu nümunədə, "templates_myapp" adlı bir qovluğun içərisindəki "index.html" adlı bir şablon "render" ediləcəkdir. context - Bu parametr, "render" ediləcək şablona göndəriləcək məlumatları ehtiva edən bir lüğətdir (dictionary). Bu nümunədə, "context" adlı bir dəyişən içərisində "blog" məlumatlarını saxlayan bir lüğət var və bu lüğət "render" ediləcək şablona göndəriləcəkdir. Yəni, bu kodu əlavə etdikdən sonra "index" funksiyası çağırıldığında, "templates_myapp/index.html" adlı şablon "render" ediləcək və bu şablona "context" adlı lüğətdəki "blog" məlumatları göndəriləcəkdir. Nəticə olaraq, istifadəçiyə bu məlumatlarla doldurulmuş bir veb səhifəsi göstəriləcəkdir.

#? 12) " def blogs(request): " - Burda neylədik? Bu kod, Python dilində bir funksiya (function) tanımlar. Bu funksiya, Django tətbiqinizdə bir görünüm (view) funksiyası olaraq istifadə ediləcəkdir. "def" açar sözü, bir funksiyanı təyin etmək (yaratmaq) üçün istifadə olunur. blogs isə bu funksiyanın adıdır və çox vaxt ana səhifə və ya başlanğıc səhifəsi üçün istifadə edilir. (request) hissəsi isə bu funksiyanın bir parametr qəbul etdiyini göstərir və bu parametr Django-nun HTTP sorğusunu (request) təmsil edir. Yəni, bu kodu əlavə etdikdən sonra blogs adlı bir funksiya təyin olunmuş olacaq və bu funksiya Django tətbiqinizdə bir view (görünüş) funksiyası kimi istifadə ediləcəkdir.

#? 13) " context = {"blogs": data["blogs"]} " - Burda neylədik? Bu kod, Python dilində bir dəyişən (variable) olan "context" adlı bir lüğət (dictionary) yaradır. Bu lüğət, "blogs" adlı bir açar və ona aid olan bir dəyər ehtiva edir. Bu dəyər, "data" adlı bir dəyişənin içərisindəki "blogs" adlı açara aid olan siyahıdır. Yəni, bu kodu əlavə etdikdən sonra "context" adlı bir dəyişən yaranacaq və bu dəyişən içərisində "blogs" adlı açara aid olan blog məlumatlarını saxlayan bir lüğət olacaqdır.

#? 14) " return render(request, "templates_myapp/blog.html", context) " - Burda neylədik? Bu kod, Django-nun "render" funksiyasını istifadə edərək bir HTTP cavabı (response) yaratır və göndərir. "render" funksiyası üç parametr qəbul edir: request - Bu parametr, Django-nun HTTP sorğusunu (request) təmsil edir. "templates_myapp/blog.html" - Bu parametr, "render" ediləcək şablonun (template) yolunu göstərir. Bu nümunədə, "templates_myapp" adlı bir qovluğun içərisindəki "blog.html" adlı bir şablon "render" ediləcəkdir. context - Bu parametr, "render" ediləcək şablona göndəriləcək məlumatları ehtiva edən bir lüğətdir (dictionary). Bu nümunədə, "context" adlı bir dəyişən içərisində "blog" məlumatlarını saxlayan bir lüğət var və bu lüğət "render" ediləcək şablona göndəriləcəkdir. Yəni, bu kodu əlavə etdikdən sonra "blog" funksiyası çağırıldığında, "templates_myapp/blog.html" adlı şablon "render" ediləcək və bu şablona "context" adlı lüğətdəki "blog" məlumatları göndəriləcəkdir. Nəticə olaraq, istifadəçiyə bu məlumatlarla doldurulmuş bir veb səhifəsi göstəriləcəkdir.

#? 14) " def blog_details(request, id): " - Burda neylədik? Bu kod, Python dilində bir funksiya (function) tanımlar. Bu funksiya, Django tətbiqinizdə bir görünüm (view) funksiyası olaraq istifadə ediləcəkdir. "def" açar sözü, bir funksiyanı təyin etmək (yaratmaq) üçün istifadə olunur. blog_details isə bu funksiyanın adıdır və çox vaxt bir blogun detalları səhifəsi üçün istifadə edilir. (request) hissəsi isə bu funksiyanın bir parametr qəbul etdiyini göstərir və bu parametr Django-nun HTTP sorğusunu (request) təmsil edir. id hissəsi isə bu funksiyanın ikinci bir parametr qəbul etdiyini göstərir və bu parametr URL-dəki dinamik bir hissəni təmsil edir. Yəni, bu kodu əlavə etdikdən sonra blog_details adlı bir funksiya təyin olunmuş olacaq və bu funksiya Django tətbiqinizdə bir view (görünüş) funksiyası kimi istifadə ediləcəkdir. Bu funksiya, URL-dəki dinamik id hissəsini qəbul edəcək və bu id-yə uyğun olan blogun detalları səhifəsini "render" edəcəkdir.

#? 15) " return render(request, "templates_myapp/blog-details.html", {"id": id}) " - Burda neylədik? Bu kod, Django-nun "render" funksiyasını istifadə edərək bir HTTP cavabı (response) yaratır və göndərir. "render" funksiyası üç parametr qəbul edir: request - Bu parametr, Django-nun HTTP sorğusunu (request) təmsil edir. "templates_myapp/blog-details.html" - Bu parametr, "render" ediləcək şablonun (template) yolunu göstərir. Bu nümunədə, "templates_myapp" adlı bir qovluğun içərisindəki "blog-details.html" adlı bir şablon "render" ediləcəkdir. {"id": id} - Bu parametr, "render" ediləcək şablona göndəriləcək məlumatları ehtiva edən bir lüğətdir (dictionary). Bu nümunədə, bir lüğət yaradılır və bu lüğətdə "id" adlı bir açar və ona aid olan dəyər id adlı dəyişənin dəyəri təyin edilir. Yəni, bu kodu əlavə etdikdən sonra "blog_details" funksiyası çağırıldığında, "templates_myapp/blog-details.html" adlı şablon "render" ediləcək və bu şablona {"id": id} adlı lüğətdəki məlumatlar göndəriləcəkdir. Nəticə olaraq, istifadəçiyə bu məlumatlarla doldurulmuş bir veb səhifəsi göstəriləcəkdir.

#! "views.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 2) "index.html"da aşağıdakı kodları yazırıq.

# {% for blog in blogs %}
#    {% if blog.is_active %}
#        {% include 'templates_myapp/partials/_blog.html' %}
#     {% endif %}   
# {% endfor %}

#? 1) " {% for blog in blogs %} " - Burda neylədik? Bu kod, Django-nun şablon dilində (template language) bir döngü (loop) başlatır. "for" teqi, bir siyahı (list) və ya digər təkrarlana bilən (iterable) obyekt üzərində döngü qurmaq üçün istifadə olunur. "blog in blogs" hissəsi, "blogs" adlı bir siyahının içərisindəki hər bir elementi "blog" adlı bir dəyişənə təyin edir və döngünün hər iterasiyasında bu dəyişənə yeni bir element təyin edilir. Yəni, bu kodu əlavə etdikdən sonra veb-səhifənizdə "blogs" adlı siyahının içərisindəki hər bir element üçün döngü qurulacaq və hər iterasiyada "blog" adlı dəyişənə yeni bir element təyin ediləcəkdir.

#? 2) " {% if blog.is_home and blog.is_active %} " - Burda neylədik? Bu kod, Django-nun şablon dilində (template language) bir şərt (condition) ifadəsi başlatır. "if" teqi, bir şərti yoxlamaq və bu şərt doğru (true) olduqda müəyyən bir kod bloğunu işlətmək üçün istifadə olunur. "blog.is_home and blog.is_active" hissəsi, "blog" adlı bir dəyişənin "is_home" və "is_active" adlı iki atributunu yoxlayır. Bu şərt, "blog"un həm ana səhifədə (home page) göstərilməli olduğunu ("is_home") həm də aktiv olduğunu ("is_active") yoxlayır. Yəni, bu kodu əlavə etdikdən sonra veb-səhifənizdə hər bir "blog" elementi üçün bu şərt yoxlanacaq və yalnız bu şərt doğru olduqda aşağıdakı kod bloğu işlədiləcəkdir.

#? 3) " {% include 'templates_myapp/partials/_blog.html' %} " - Burda neylədik? Bu kod, Django-nun şablon dilində (template language) bir şablonu (template) daxil etmək (include) üçün istifadə olunur. "include" teqi, başqa bir şablonu cari şablona daxil etmək üçün istifadə edilir. "templates_myapp/partials/_blog.html" hissesi, daxil ediləcək şablonun yolunu göstərir. Bu nümunədə, "templates_myapp" adlı bir qovluğun içərisindəki "partials" adlı bir alt qovluğun içərisindəki "_blog.html" adlı bir şablon daxil ediləcəkdir. Yəni, bu kodu əlavə etdikdən sonra veb-səhifənizdə "templates_myapp/partials/_blog.html" adlı şablonun məzmunu cari şablona daxil ediləcəkdir. Bu, kodunuzu daha modular və təkrar istifadə edilə bilən hala gətirir.

#? 4) " {% endif %} " - Burda neylədik? Bu kod, Django-nun şablon dilində (template language) bir şərt (condition) ifadəsinin sonunu təyin edir. "endif" teqi, bir "if" şərtinin bitdiyini göstərir. Yəni, bu kodu əlavə etdikdən sonra veb-səhifənizdəki "if" şərti burada sona çatır və bundan sonra gələn kod bloğu artıq bu şərtin içərisində olmayacaqdır.

#? 5) " {% endfor %} " - Burda neylədik? Bu kod, Django-nun şablon dilində (template language) bir döngü (loop) ifadəsinin sonunu təyin edir. "endfor" teqi, bir "for" döngüsünün bitdiyini göstərir. Yəni, bu kodu əlavə etdikdən sonra veb-səhifənizdəki "for" döngüsü burada sona çatır və bundan sonra gələn kod bloğu artıq bu döngünün içərisində olmayacaqdır.

#! "index.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 3) "blog.html"da aşağıdakı kodları yazırıq.

# {% for blog in blogs %}
#    {% if blog.is_active %}
#       {% include 'templates_myapp/partials/_blog.html' %}
#    {% endif %}   
# {% endfor %}

#? 1) " {% for blog in blogs %} " - Burda neylədik? Bu kod, Django-nun şablon dilində (template language) bir döngü (loop) başlatır. "for" teqi, bir siyahı (list) və ya digər təkrarlana bilən (iterable) obyekt üzərində döngü qurmaq üçün istifadə olunur. "blog in blogs" hissəsi, "blogs" adlı bir siyahının içərisindəki hər bir elementi "blog" adlı bir dəyişənə təyin edir və döngünün hər iterasiyasında bu dəyişənə yeni bir element təyin edilir. Yəni, bu kodu əlavə etdikdən sonra veb-səhifənizdə "blogs" adlı siyahının içərisindəki hər bir element üçün döngü qurulacaq və hər iterasiyada "blog" adlı dəyişənə yeni bir element təyin ediləcəkdir.

#? 2) " {% if blog.is_active %} " - Burda neylədik? Bu kod, Django-nun şablon dilində (template language) bir şərt (condition) ifadəsi başlatır. "if" teqi, bir şərti yoxlamaq və bu şərt doğru (true) olduqda müəyyən bir kod bloğunu işlətmək üçün istifadə olunur. "blog.is_active" hissesi, "blog" adlı bir dəyişənin "is_active" adlı bir atributunu yoxlayır. Bu şərt, "blog"un aktiv olduğunu ("is_active") yoxlayır. Yəni, bu kodu əlavə etdikdən sonra veb-səhifənizdə hər bir "blog" elementi üçün bu şərt yoxlanacak ve yalnız bu şərt doğru olduğunda aşağıdaki kod bloğu işlədiləcəkdir.

#? 3) " {% include 'templates_myapp/partials/_blog.html' %} " - Burda neylədik? Bu kod, Django-nun şablon dilində (template language) bir şablonu (template) daxil etmək (include) üçün istifadə olunur. "include" teqi, başqa bir şablonu cari şablona daxil etmək üçün istifadə edilir. "templates_myapp/partials/_blog.html" hissesi, daxil ediləcək şablonun yolunu göstərir. Bu nümunədə, "templates_myapp" adlı bir qovluğun içərisindəki "partials" adlı bir alt qovluğun içərisindəki "_blog.html" adlı bir şablon daxil ediləcəkdir. Yəni, bu kodu əlavə etdikdən sonra veb-səhifənizdə "templates_myapp/partials/_blog.html" adlı şablonun məzmunu cari şablona daxil ediləcəkdir. Bu, kodunuzu daha modular və təkrar istifadə edilə bilən hala gətirir.

#? 4) " {% endif %} " - Burda neylədik? Bu kod, Django-nun şablon dilində (template language) bir şərt (condition) ifadəsinin sonunu təyin edir. "endif" teqi, bir "if" şərtinin bitdiyini göstərir. Yəni, bu kodu əlavə etdikdən sonra veb-səhifənizdəki "if" şərti burada sona çatır və bundan sonra gələn kod bloğu artıq bu şərtin içərisində olmayacaqdır.

#? 5) " {% endfor %} " - Burda neylədik? Bu kod, Django-nun şablon dilində (template language) bir döngü (loop) ifadəsinin sonunu təyin edir. "endfor" teqi, bir "for" döngüsünün bitdiyini göstərir. Yəni, bu kodu əlavə etdikdən sonra veb-səhifənizdəki "for" döngüsü burada sona çatır və bundan sonra gələn kod bloğu artıq bu döngünün içərisində olmayacaqdır.

#! "blog.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 4) "_blog.html" adlı faylın içərisində aşağıdakı kodları yazırıq.

# {% load static %}

# <div class="card mb-3">
#     <div class="row">
#         <div class="col-md-3">
#             <img src="{% static blog.image %}" alt="{{ blog.title}} " class="img-fluid">
#         </div>
#         <div class="col-md-9">
#             <div class="card-body">
#                 <a href="{% url 'blog details' blog.id %}">
#                 {{ blog.title }}
#                 </a>
#                 <p class="card-text">{{ blog.description }}</p>
#             </div>
#         </div>
#     </div>
# </div>

#? 1) " {% load static %} " - Burda neylədik? Bu kod, Django-nun statik fayllarını (static files) idarə etmək üçün istifadə olunan "static" adlı bir template tag kitabxanasını yükləyir. Bu, şablonunuzda statik faylları (məsələn, CSS, JavaScript, şəkillər) istifadə etmək üçün lazım olan bir addımdır.

#? 2) " <div class="card mb-3"> " - Burda neylədik? Bu kod, HTML-də bir kart (card) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card mb-3"" hissəsi isə bu bölmənin "bootstrap"un "card" sinifinə və "mb-3" sinfinə aid olduğunu göstərir. card sinfi bir kart komponenti yaratmaq üçün istifadə olunur və daxilindəki elementləri xüsusi bir stil (üslub) ilə göstərir. "mb-3" sinfi isə bu blokun (bölmənin) alt hissəsinə 3 vahidlik boşluq (margin-bottom) əlavə edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə xüsusi stilə malik bir kart görünəcək və bu kartın altında 3 vahidlik boşluq buraxılacaqdır.

#? 3) " <div class="row"> " - Burda neylədik? Bu kod, HTML-də bir sıra (row) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="row"" hissəsi isə bu bölmənin "bootstrap"un "row" sinifinə aid olduğunu göstərir. "row" sinifi, içərisindəki sütunların (columns) düzgün hizalanmasını təmin edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki sütunlar düzgün hizalanmış olacaqdır.

#? 4) " <div class="col-md-3"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-3"" hissəsi isə bu bölmənin "bootstrap"un "col-md-3" sinifinə aid olduğunu göstərir. "col-md-3" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 3 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 3 sütun olacaq şəkildə hizalanacaqdır.

#? 5) " <img src="{% static blog.image %}" alt="{{ blog.title}} " class="img-fluid"> " - Burda neylədik? Bu kod, HTML-də bir şəkil (image) elementi yaratmaq üçün istifadə olunur. <img> teqi bir şəkli göstərmək üçün istifadə edilir. src atributu şəklin qaynağını (mənbəyini) bildirir və burada Django-nun static şablon teqindən (template tag) istifadə edilərək blog.image dəyişənindəki şəkil yolu qeyd olunur. alt atributu şəkil yüklənmədikdə və ya tapılmadıqda göstəriləcək alternativ mətni bildirir və burada blog.title dəyişənindəki başlıqdan istifadə edilir. class="img-fluid" hissəsi isə bu şəklin Bootstrap-ın img-fluid klasına aid olduğunu göstərir, bu da şəklin yerləşdiyi konteynerin genişliyinə uyğun olaraq avtomatik ölçüləndirilməsini təmin edir. Yəni, bu kodu əlavə etdikdən sonra veb səhifənizdə blog.image dəyişənindəki şəkil göstəriləcək və şəkil yüklənmədikdə blog.title dəyişənindəki başlıq alternativ mətn kimi görünəcəkdir. Bundan əlavə, şəkil yerləşdiyi konteynerin genişliyinə görə avtomatik olaraq ölçüləndiriləcəkdir.

#? 5) " </div> " - Burda neylədik? "class"ı "col-md-3" olan "div" elementini bağladıq.

#? 6) " <div class="col-md-9"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-9"" hissəsi isə bu bölmənin "bootstrap"un "col-md-9" sinifinə aid olduğunu göstərir. "col-md-9" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 9 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 9 sütun olacaq şəkildə hizalanacaqdır.

#? 7) " <div class="card-body"> " - Burda neylədik? Bu kod, HTML-də bir kartın (card) içərisindəki məzmunu (content) yerləşdirmək üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card-body"" hissəsi isə bu bölmənin "bootstrap"un "card-body" sinifinə aid olduğunu göstərir. "card-body" sinifi, bir kartın içərisindəki məzmunu xüsusi bir stil (üslub) ilə göstərir və kartın əsas hissəsini təşkil edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdəki bu bölmə kartın içərisindəki məzmunu xüsusi bir stil ilə göstərəcəkdir.

#? 8) " <a href="{% url 'blog details' blog.id %}">{{ blog.title }}</a> " - Burda neylədik? Bu kod, HTML-də bir keçid (link) elementi yaratmaq üçün istifadə olunur. <a> teqi bir keçid yaratmaq üçün istifadə edilir. href atributu, keçidin hara yönləndiriləcəyini göstərir və burada Django-nun url şablon teqindən (template tag) istifadə edilərək 'blog details' adlı bir URL patterninə "blog.id" dəyişənini göndərir. {{ blog.title }} hissəsi isə keçidin görünən mətnini təyin edir və burada "blog.title" dəyişənindəki başlıq göstərilir. Yəni, bu kodu əlavə etdikdən sonra veb səhifənizdə "blog.title" dəyişənindəki başlığı göstərən bir keçid olacaq və bu keçid klikləndiyində "blog details" adlı URL patternine "blog.id" dəyişəni göndərilərək yönləndirmə ediləcəkdir.

#? 9) " <p class="card-text">{{ blog.description }}</p> " - Burda neylədik? Bu kod, HTML-də bir paragraf (paragraph) elementi  yaratmaq üçün istifadə olunur. "<p>"" teqi bir paraqraf yaratmaq üçün istifadə edilir. "class="card-text""" hissəsi isə bu paraqrafın Bootstrap-ın "card-text" klasına aid olduğunu göstərir, bu da paraqrafa kart daxilindəki mətn üçün xüsusi bir stil tətbiq edir. "{{ blog.description }}" hissəsi isə paraqrafın görünən mətnini təyin edir və burada "blog.description" dəyişənindəki açıqlama (təsvir) göstərilir. Yəni, bu kodu əlavə etdikdən sonra veb səhifənizdə "blog.description" dəyişənindəki açıqlamanı göstərən bir paraqraf olacaq və bu paraqraf "card-text" klasına aid olduğu üçün kart daxilindəki mətnə xüsusi bir stil tətbiq ediləcəkdir.

#? 10) " </div> " - Burda neylədik? "class"ı "card-body" olan "div" elementini bağladıq.

#? 11) " </div> " - Burda neylədik? "class"ı "col-md-9" olan "div" elementini bağladıq.

#? 12) " </div> " - Burda neylədik? "class"ı "row" olan "div" elementini bağladıq.

#? 13) " </div> " - Burda neylədik? "class"ı "card mb-3" olan "div" elementini bağladıq.

#! "_blog.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#* Bunların hamısın belə yazdıqdan sonra, 

#* "http://127.0.0.1:8000/user" və "http://127.0.0.1:8000/user/index" ünvanına daxil olduqda "index.html" adlı bir səhifə göstəriləcəkdir və bu dəfə bu ünavnlarda "card"ların hamısı eyni olacaqdır. Çünki biz "base.html" adlı faylın içərisindəki "card mb-3"lərin hamısını deaktiv etmişdik və yalnız bir "card mb-3"ü kopyalayaraq "templates_myapp/partials/_blog.html" adlı fayla yapışdırmışdıq. Daha sonra isə "base.html" adlı faylın içərisində aşağıdakı kodu yazmışdıq. Amma bu dəfə biz dinamik hala gətirmiş olduq. Yəni birdən çox səhifə yaratdıq və "navbar"ı ayrı "card"ları ayrı yerdən inteqrasiya etmiş olduq. Əlavə olaraq biz bu dəfə "link"ləri dinamik hala gətirdik. Yəni yuxarıdakı "link"lərə kliklədikdə "index.html" və "blog.html" səhifələrinə yönləndiriləcəkdir. Əvvəlki dərslərdə isə bu "link"lər statik idi. Yəni kliklədikdə heç bir səhifəyə yönləndirmirdi. Əlavə olaraq biz bu dəfə bura daxil olduqda bizə bir "card" məlumatı göstəriləcəkdir. Çünki "index" funksiyası çağırıldığında, "templates_myapp/index.html" adlı şablon "render" ediləcək və bu şablona "context" adlı lüğətdəki "blog" məlumatları göndəriləcəkdir. Nəticə olaraq, istifadəçiyə bu məlumatlarla doldurulmuş bir veb səhifəsi göstəriləcəkdir.

#* "http://127.0.0.1:8000/user/blogs" ünvanına daxil olduqda "blog.html" adlı bir səhifə göstəriləcəkdir və bu dəfə bu ünavnlarda "card"ların hamısı eyni olacaqdır. Çünki biz "base.html" adlı faylın içərisindəki "card mb-3"lərin hamısını deaktiv etmişdik və yalnız bir "card mb-3"ü kopyalayaraq "templates_myapp/partials/_blog.html" adlı fayla yapışdırmışdıq. Daha sonra isə "base.html" adlı faylın içərisində aşağıdakı kodu yazmışdıq. Amma bu dəfə biz dinamik hala gətirmiş olduq. Yəni birdən çox səhifə yaratdıq və "navbar"ı ayrı "card"ları ayrı yerdən inteqrasiya etmiş olduq. Əlavə olaraq biz bu dəfə "link"ləri dinamik hala gətirdik. Yəni yuxarıdakı "link"lərə kliklədikdə "index.html" və "blog.html" səhifələrinə yönləndiriləcəkdir. Əvvəlki dərslərdə isə bu "link"lər statik idi. Yəni kliklədikdə heç bir səhifəyə yönləndirmirdi. Əlavə olaraq biz bu dəfə bura daxil olduqda bizə iki "card" məlumatı göstəriləcəkdir. Çünki "blogs" funksiyası çağırıldığında, "templates_myapp/blog.html" adlı şablon "render" ediləcək və bu şablona "context" adlı lüğətdəki "blog" məlumatları göndəriləcəkdir. Nəticə olaraq, istifadəçiyə bu məlumatlarla doldurulmuş bir veb səhifəsi göstəriləcəkdir.

#* "http://127.0.0.1:8000/user/blogs/1" və "http://127.0.0.1:8000/user/blogs/5" və s. ünvanlarına daxil olduqda isə "blog-details.html" adlı bir səhifə göstəriləcəkdir və bu dəfə bu ünavnlarda "card"ların hamısı eyni olacaqdır. Çünki biz "base.html" adlı faylın içərisindəki "card mb-3"lərin hamısını deaktiv etmişdik və yalnız bir "card mb-3"ü kopyalayaraq "templates_myapp/partials/_blog.html" adlı fayla yapışdırmışdıq. Daha sonra isə "base.html" adlı faylın içərisində aşağıdakı kodu yazmışdıq. Amma bu dəfə biz dinamik hala gətirmiş olduq. Yəni birdən çox səhifə yaratdıq və "navbar"ı ayrı "card"ları ayrı yerdən inteqrasiya etmiş olduq. "blog-details" səhifəsində isə "card"lar olmayacaqdır. Çünki onları əlavə etmədik.Əlavə olaraq biz bu dəfə "link"ləri dinamik hala gətirdik. Yəni yuxarıdakı "link"lərə kliklədikdə "index.html" və "blog.html" səhifələrinə yönləndiriləcəkdir. Əvvəlki dərslərdə isə bu "link"lər statik idi. Yəni kliklədikdə heç bir səhifəyə yönləndirmirdi. Amma biz "blog-details" səhifəsinə heç bir "link" əlavə etmədik. Yəni bu səhifədə heç bir "link" olmayacaqdır. Çünki biz onu əlavə etmədik. Yəni bu səhifəyə yalnız "http://127.0.0.1:8000/user/blogs/1" və "http://127.0.0.1:8000/user/blogs/5" və s. ünvanlarına daxil olduqda daxil ola biləcəksiniz. Amma bu səhifədə biz heç bir "card" məlumatı görməyəcəyik. Çünki biz onu əlavə etmədik. Yəni bu səhifədə yalnız "id" məlumatı görsənəcəkdir. Çünki biz "blog_details" funksiyasında "render" ediləcək şablona {"id": id} adlı lüğətdəki məlumatları göndərmişdik. Nəticə olaraq, istifadəçiyə bu məlumatlarla doldurulmuş bir veb səhifəsi göstəriləcəkdir.









#! Django extensionu yoxdursa əgər yükləyək.


# *******************************


#& 20) Blog Detalının Göstərilməsi.

#^ 1) Bunları yazmamışdan öncə "base.html"da " <!-- & 9) Öncə yaratdığımız ana qovluq olan "myproject" adlı qovluğun içərisində "templates" adlı bir qovluq yaratmalıyıq. --> " bu hissəyə aid olanı deaktiv edirik. Amma " {% block content %} {% endblock %} " bu hissəni saxlayırıq hələki silmirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 2) Daha sonra "index.html"da " <!--& 12) Bu dəfə ana qovluq olan "myproject" adlı qovluğun içərisində yox bu çölündə "static" adlı bir qovluq yaradaq səhifələrin arxa-fon rəngini dəyişək va ana səhifəyə yəni "index.html"a ordan bir şəkil əlavə edək. --> " və " <!--& 13) Hər bir səhifənin özünə bir "css" faylı əlavə edək. --> " bu hissəyə aid olanı deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 3) Ardınca "myproject" adlı əsas qovluğun içərisində "myapp" adlı qovluğun içərisində olan "templates" adlı bir qovluq var idi. Bu qovluğun içərisində "templates_myapp" adlı bir qovluq var idi. Bu qovluğun içərisində isə "css" adlı bir qovluq var idi. Bu qovluğun içərisində "home.css" adlı bir fayl var. O faylında " /*& 13) Hər bir səhifənin özünə bir "css" faylı əlavə edək. */ " u hissəyə aid olanı deaktiv edirik. Yəni ümumi deaktiv edirik elə. (Bunları keçən dərs deaktiv etmişdik)

#^ 4) "base.html"da " <!--& 15) Bootstrap ile Dizayn verərək səhifəmizi gözəlləşdirək. --> " bu hissəyə aid olan "navbar"ı deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 5) "base.html"da " <!--& 15) Bootstrap ile Dizayn verərək səhifəmizi gözəlləşdirək. --> " bu hissəyə aid olan "list-group"u deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 6) "base.html"da " <!--& 15) Bootstrap ile Dizayn verərək səhifəmizi gözəlləşdirək. --> " bu hissəyə aid olan "card mb-3"lərin hamısın deaktiv edirik. Yalnız bir "card mb-3"ü kopyalayırıq. (Bunları keçən dərs deaktiv etmişdik)

#^ 7) "base.html"da " <!--& 16) Partial Templates ilə işləmək. --> " bu hissəyə aid olan "includ"u deaktiv edirik. Yəni " {% include 'partials/_navbar.html' %} " bu kodu deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 8) "base.html"da "class"ı "container" olana aid hərşeyi deaktiv edirik. Yəni " <div class="container"> "in içində olan hərşeyi deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 9) "base.html"da olan bütün " {% block content %} {% endblock %} " bunları silirik. Yəni "base.html"da " {% block content %} {% endblock %} " bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 10) "base.html"da "  <!--& 16) Partial Templates ilə işləmək. --> " bu hissəyə aid olan "{% include 'templates_myapp/partials/_blog.html' %}" bunların hamısın sildik. Yəni "base.html"da "{% include 'templates_myapp/partials/_blog.html' %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 11) "index.html"da "{% block content %}" və ondan bir qədər aşağıda olan "{% endblock %}" silirik. Yəni "index.html"da "{% block content %}" və "{% endblock %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs silmişdik)

#^ 12) "blog.html"da "{% block content %}" və "{% endblock %}" silirik. Yəni "index.html"da "{% block content %}" və "{% endblock %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs silmişdik)

#^ 13) "blog.html"da "{% block content %} <h1>Blogs Details {{ id }}</h1> {% endblock %}" silirik. Yəni "index.html"da "{% block content %} <h1>Blogs Details {{ id }}</h1> {% endblock %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır.  (Bunları keçən dərs silmişdik)

#^ 14) "index.html" faylının içində <!--& 17) Bu dəfə hər səhifəyə özəl olsun. Yəni biraz daha dinamik hala gətirək. -->" bu hissəyə aid olan "{% include 'templates_myapp/partials/_blog.html' %}" bunların hamısın sildik. Yəni "index.html"da "{% include 'templates_myapp/partials/_blog.html' %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 15) "blog.html" faylının içində <!--& 17) Bu dəfə hər səhifəyə özəl olsun. Yəni biraz daha dinamik hala gətirək. -->" bu hissəyə aid olan "{% include 'templates_myapp/partials/_blog.html' %}" bunların hamısın sildik. Yəni "blog.html"da "{% include 'templates_myapp/partials/_blog.html' %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 16) "views.py" adlı faylın içindəki " #& 8) " bu hissəyə aid olan bütün kodları silirik. Yəni "views.py"da " #& 8) " bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır.

#^ 17) "index.html" faylınını içində "<!--& 18) Page Links -->" bu hissəyə aid olan "{% for i in "xxxx" %} {% include 'templates_myapp/partials/_blog.html' %} {% endfor %}" bu kodu silirik. Yəni "index.html"da "{% for i in "xxxx" %} {% include 'templates_myapp/partials/_blog.html' %} {% endfor %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır.

#^ 18) "blog.html" faylınını içində "<!--& 18) Page Links -->" bu hissəyə aid olan "{% for i in "xxxx" %} {% include 'templates_myapp/partials/_blog.html' %} {% endfor %}" bu kodu silirik. Yəni "blog.html"da "{% for i in "xxxx" %} {% include 'templates_myapp/partials/_blog.html' %} {% endfor %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 19) "_blog.html" faylının içindəki "<!--& 18) Page Links -->" bu hissəyə aid olan bütün kodları silirik. Yəni "_blog.html"da "<!--& 18) Page Links -->" bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır. 

#^ 20) "views.py" adlı faylın içindəki " #& 19) " bu hissəyə aid olan bütün kodları silirik. Yəni "views.py"da " #& 8) " bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır.

#^ 21) "blog-details.html" adlı faylın içindəki " <!--& 17) Bu dəfə hər səhifəyə özəl olsun. Yəni biraz daha dinamik hala gətirək. --> " bu hissəyə aid olan bütün kodları silirik. Yəni "blog-details.html"da " <!--& 17) Bu dəfə hər səhifəyə özəl olsun. Yəni biraz daha dinamik hala gətirək. --> " bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır.

#^ 22) "blog-details.html" adlı faylın içindəki " {% extends "base.html" %} " bunu ən başa aldıq.

#? 1) "views.py" adlı faylın içərisində aşağıdakı kodları yazırıq.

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
#         "blog": selectedBlog[0]                
#     })

#? 1) " from django.http.response import HttpResponse " - Burda neylədik? Bu kod, Django-nun "HTTP" cavablarını (HTTP responses) idarə etmək üçün istifadə olunan "HttpResponse" sinifini import edir. "HttpResponse" sinifi, bir "HTTP" cavabı yaratmaq və göndərmək üçün istifadə olunur. Bu sinifi import edərək, Django tətbiqinizdə "HTTP" cavabları yaratmaq və göndərmək üçün bu sinifi istifadə edə bilərsiniz. Yəni, bu kodu əlavə etdikdən sonra Django tətbiqinizdə "HTTP" cavabları yaratmaq və göndərmək üçün "HttpResponse" sinifini istifadə edə biləcəksiniz.

#? 2) " from django.shortcuts import render " - Burda neylədik? Bu kod, Django-nun şablonları (templates) "render" etmək üçün istifadə olunan "render" funksiyasını import edir. "render" funksiyası, bir "HTTP" cavabı yaratmaq və göndərmək üçün istifadə olunur və çox vaxt bir şablonu (template) "render" etmək üçün istifadə edilir. Bu funksiyanı import edərək, Django tətbiqinizdə şablonları "render" etmək və "HTTP" cavabları (responses) yaratmaq üçün ondan istifadə edə bilərsiniz. Yəni, bu kodu əlavə etdikdən sonra Django tətbiqinizdə şablonları "render" etmək və "HTTP" cavabları formalaşdırmaq üçün "render" funksiyasından istifadə edə biləcəksiniz.

#? 3) " data = { " - Burda neylədik? Bu kod, Python dilində bir dəyişən (variable) olan "data" adlı bir lüğət (dictionary) yaradır. Bu lüğət, "blogs" adlı bir açar (key) və ona aid olan bir siyahı (list) dəyəri (value) ehtiva edir. Bu siyahı, hər biri bir blogu təmsil edən bir neçə lüğətdən ibarətdir. Hər blog lüğəti, "id", "title", "image", "is_active", "is_home" və "description" kimi açarlara və onlara aid olan dəyərlərə malikdir. Yəni, bu kodu əlavə etdikdən sonra "data" adlı bir dəyişən yaranacaq və bu dəyişən içərisində bloglara aid məlumatları saxlayan bir lüğət olacaqdır.

#? 4) " {"id": 1, "title": "Tam Veb Proqramlaşdırma Kursu", "image": "images/all.jpeg", "is_active": True, "is_home": False,"description": "Çox gözəl bir kurs"}," - Burda neylədik? Bu kod, Python dilində bir lüğət (dictionary) yaradır. Bu lüğət, bir blogu təmsil edir və aşağıdakı açar-dəyər cütlərini ehtiva edir: "id": 1 - Bu açar, blogun unikal identifikatorunu (ID) təyin edir və dəyəri 1-dir. "title": "Tam Veb Proqramlaşdırma Kursu" - Bu açar, blogun başlığını (title) təyin edir və dəyəri "Tam Veb Proqramlaşdırma Kursu"dur. "image": "images/all.jpeg" - Bu açar, bloga aid olan şəkil yolunu (image path) təyin edir və dəyəri "images/all.jpeg"dir. "is_active": True - Bu açar, blogun aktiv olub olmadığını təyin edir və dəyəri True (doğru) olaraq təyin edilmişdir. "is_home": False - Bu açar, blogun ana səhifədə (home page) göstərilib göstərilməyəcəyini təyin edir və dəyəri False (yanlış) olaraq təyin edilmişdir. "description": "Çox gözəl bir kurs" - Bu açar, blog haqqında bir təsvir (description) təyin edir və dəyəri "Çox gözəl bir kurs"dur. Yəni, bu kodu əlavə etdikdən sonra bir blogu təmsil edən bir lüğət yaranacaq və bu lüğət içərisində blogun ID-si, başlığı, şəkil yolu, aktivlik vəziyyəti, ana səhifədə göstərilmə vəziyyəti və təsviri kimi məlumatlar saxlanacaqdır.

#? 5) " {"id": 2, "title": "Python kursu", "image": "images/python.jpeg", "is_active": True, "is_home": True, "description": "Çox gözəl bir kurs"}," - Burda neylədik? Bu kod, Python dilində bir lüğət (dictionary) yaradır. Bu lüğət, bir blogu təmsil edir və aşağıdakı açar-dəyər cütlərini ehtiva edir: "id": 2 - Bu açar, blogun unikal identifikatorunu (ID) təyin edir və dəyəri 1-dir. "title": "Python kursu" - Bu açar, blogun başlığını (title) təyin edir və dəyəri "Python kursu"dur. "image": "iimages/python.jpeg" - Bu açar, bloga aid olan şəkil yolunu (image path) təyin edir və dəyəri "images/python.jpeg"dir. "is_active": True - Bu açar, blogun aktiv olub olmadığını təyin edir və dəyəri True (doğru) olaraq təyin edilmişdir. "is_home": True - Bu açar, blogun ana səhifədə (home page) göstərilib göstərilməyəcəyini təyin edir və dəyəri True (doğru) olaraq təyin edilmişdir. "description": "Çox gözəl bir kurs" - Bu açar, blog haqqında bir təsvir (description) təyin edir və dəyəri "Çox gözəl bir kurs"dur. Yəni, bu kodu əlavə etdikdən sonra bir blogu təmsil edən bir lüğət yaranacaq və bu lüğət içərisində blogun ID-si, başlığı, şəkil yolu, aktivlik vəziyyəti, ana səhifədə göstərilmə vəziyyəti və təsviri kimi məlumatlar saxlanacaqdır.

#? 6) " {"id": 3, "title": "JavaScript kursu", "image": "images/javascript.jpeg", "is_active": False, "is_home": True,"description": "Çox gözəl bir kurs"} - Burda neylədik? Bu kod, Python dilində bir lüğət (dictionary) yaradır. Bu lüğət, bir blogu təmsil edir və aşağıdakı açar-dəyər cütlərini ehtiva edir: "id": 3 - Bu açar, blogun unikal identifikatorunu (ID) təyin edir və dəyəri 1-dir. "title": "JavaScript Kursu" - Bu açar, blogun başlığını (title) təyin edir və dəyəri "JavaScript Kursu"dur. "image": "images/javascript.jpeg" - Bu açar, bloga aid olan şəkil yolunu (image path) təyin edir və dəyəri "images/javascript.jpeg"dir. "is_active": False - Bu açar, blogun aktiv olub olmadığını təyin edir və dəyəri False (yanlış) olaraq təyin edilmişdir. "is_home": True - Bu açar, blogun ana səhifədə (home page) göstərilib göstərilməyəcəyini təyin edir və dəyəri True (doğru) olaraq təyin edilmişdir. "description": "Çox gözəl bir kurs" - Bu açar, blog haqqında bir təsvir (description) təyin edir və dəyəri "Çox gözəl bir kurs"dur. Yəni, bu kodu əlavə etdikdən sonra bir blogu təmsil edən bir lüğət yaranacaq və bu lüğət içərisində blogun ID-si, başlığı, şəkil yolu, aktivlik vəziyyəti, ana səhifədə göstərilmə vəziyyəti və təsviri kimi məlumatlar saxlanacaqdır.

#? 7) " ] " - Burda neylədik? Bu kod, Python dilində bir siyahının (list) sonunu təyin edir. Bu siyahı, "blogs" adlı bir açara aid olan dəyərdir və bu siyahının içərisində bir neçə lüğət (dictionary) var. Hər lüğət bir blogu təmsil edir və blogun ID-si, başlığı, şəkil yolu, aktivlik vəziyyəti, ana səhifədə göstərilmə vəziyyəti və təsviri kimi məlumatları ehtiva edir. Yəni, bu kodu əlavə etdikdən sonra "blogs" adlı açara aid olan siyahının sonu təyin edilmiş olacaqdır.

#? 8) " } " - Burda neylədik? Bu kod, Python dilində bir lüğətin (dictionary) sonunu təyin edir. Bu lüğət, "data" adlı bir dəyişənə təyin edilmişdir və bu lüğətin içərisində "blogs" adlı bir açar və ona aid olan bir siyahı dəyəri var. Bu siyahı, hər biri bir blogu təmsil edən bir neçə lüğətdən ibarətdir. Hər blog lüğəti, "id", "title", "image", "is_active", "is_home" və "description" kimi açarlara və onlara aid olan dəyərlərə malikdir. Yəni, bu kodu əlavə etdikdən sonra "data" adlı bir dəyişən yaranacaq və bu dəyişən içərisində bloglara aid məlumatları saxlayan bir lüğət olacaqdır.

#? 9) " def index(request): " - Burda neylədik? Bu kod, Python dilində bir funksiya (function) tanımlar. Bu funksiya, Django tətbiqinizdə bir görünüm (view) funksiyası olaraq istifadə ediləcəkdir. "def" açar sözü, bir funksiyanı təyin etmək (yaratmaq) üçün istifadə olunur. index isə bu funksiyanın adıdır və çox vaxt ana səhifə və ya başlanğıc səhifəsi üçün istifadə edilir. (request) hissəsi isə bu funksiyanın bir parametr qəbul etdiyini göstərir və bu parametr Django-nun HTTP sorğusunu (request) təmsil edir. Yəni, bu kodu əlavə etdikdən sonra index adlı bir funksiya təyin olunmuş olacaq və bu funksiya Django tətbiqinizdə bir view (görünüş) funksiyası kimi istifadə ediləcəkdir.

#? 10) " context = {"blogs": data["blogs"]} " - Burda neylədik? Bu kod, Python dilində bir dəyişən (variable) olan "context" adlı bir lüğət (dictionary) yaradır. Bu lüğət, "blogs" adlı bir açar və ona aid olan bir dəyər ehtiva edir. Bu dəyər, "data" adlı bir dəyişənin içərisindəki "blogs" adlı açara aid olan siyahıdır. Yəni, bu kodu əlavə etdikdən sonra "context" adlı bir dəyişən yaranacaq və bu dəyişən içərisində "blogs" adlı açara aid olan blog məlumatlarını saxlayan bir lüğət olacaqdır.

#? 11) " return render(request, "templates_myapp/index.html", context) " - Burda neylədik? Bu kod, Django-nun "render" funksiyasını istifadə edərək bir HTTP cavabı (response) yaratır və göndərir. "render" funksiyası üç parametr qəbul edir: request - Bu parametr, Django-nun HTTP sorğusunu (request) təmsil edir. "templates_myapp/index.html" - Bu parametr, "render" ediləcək şablonun (template) yolunu göstərir. Bu nümunədə, "templates_myapp" adlı bir qovluğun içərisindəki "index.html" adlı bir şablon "render" ediləcəkdir. context - Bu parametr, "render" ediləcək şablona göndəriləcək məlumatları ehtiva edən bir lüğətdir (dictionary). Bu nümunədə, "context" adlı bir dəyişən içərisində "blog" məlumatlarını saxlayan bir lüğət var və bu lüğət "render" ediləcək şablona göndəriləcəkdir. Yəni, bu kodu əlavə etdikdən sonra "index" funksiyası çağırıldığında, "templates_myapp/index.html" adlı şablon "render" ediləcək və bu şablona "context" adlı lüğətdəki "blog" məlumatları göndəriləcəkdir. Nəticə olaraq, istifadəçiyə bu məlumatlarla doldurulmuş bir veb səhifəsi göstəriləcəkdir.

#? 12) " def blogs(request): " - Burda neylədik? Bu kod, Python dilində bir funksiya (function) tanımlar. Bu funksiya, Django tətbiqinizdə bir görünüm (view) funksiyası olaraq istifadə ediləcəkdir. "def" açar sözü, bir funksiyanı təyin etmək (yaratmaq) üçün istifadə olunur. blogs isə bu funksiyanın adıdır və çox vaxt ana səhifə və ya başlanğıc səhifəsi üçün istifadə edilir. (request) hissəsi isə bu funksiyanın bir parametr qəbul etdiyini göstərir və bu parametr Django-nun HTTP sorğusunu (request) təmsil edir. Yəni, bu kodu əlavə etdikdən sonra blogs adlı bir funksiya təyin olunmuş olacaq və bu funksiya Django tətbiqinizdə bir view (görünüş) funksiyası kimi istifadə ediləcəkdir.

#? 13) " context = {"blogs": data["blogs"]} " - Burda neylədik? Bu kod, Python dilində bir dəyişən (variable) olan "context" adlı bir lüğət (dictionary) yaradır. Bu lüğət, "blogs" adlı bir açar və ona aid olan bir dəyər ehtiva edir. Bu dəyər, "data" adlı bir dəyişənin içərisindəki "blogs" adlı açara aid olan siyahıdır. Yəni, bu kodu əlavə etdikdən sonra "context" adlı bir dəyişən yaranacaq və bu dəyişən içərisində "blogs" adlı açara aid olan blog məlumatlarını saxlayan bir lüğət olacaqdır.

#? 14) " return render(request, "templates_myapp/blog.html", context) " - Burda neylədik? Bu kod, Django-nun "render" funksiyasını istifadə edərək bir HTTP cavabı (response) yaratır və göndərir. "render" funksiyası üç parametr qəbul edir: request - Bu parametr, Django-nun HTTP sorğusunu (request) təmsil edir. "templates_myapp/blog.html" - Bu parametr, "render" ediləcək şablonun (template) yolunu göstərir. Bu nümunədə, "templates_myapp" adlı bir qovluğun içərisindəki "blog.html" adlı bir şablon "render" ediləcəkdir. context - Bu parametr, "render" ediləcək şablona göndəriləcək məlumatları ehtiva edən bir lüğətdir (dictionary). Bu nümunədə, "context" adlı bir dəyişən içərisində "blog" məlumatlarını saxlayan bir lüğət var və bu lüğət "render" ediləcək şablona göndəriləcəkdir. Yəni, bu kodu əlavə etdikdən sonra "blog" funksiyası çağırıldığında, "templates_myapp/blog.html" adlı şablon "render" ediləcək və bu şablona "context" adlı lüğətdəki "blog" məlumatları göndəriləcəkdir. Nəticə olaraq, istifadəçiyə bu məlumatlarla doldurulmuş bir veb səhifəsi göstəriləcəkdir.

#? 14) " def blog_details(request, id): " - Burda neylədik? Bu kod, Python dilində bir funksiya (function) tanımlar. Bu funksiya, Django tətbiqinizdə bir görünüm (view) funksiyası olaraq istifadə ediləcəkdir. "def" açar sözü, bir funksiyanı təyin etmək (yaratmaq) üçün istifadə olunur. blog_details isə bu funksiyanın adıdır və çox vaxt bir blogun detalları səhifəsi üçün istifadə edilir. (request) hissəsi isə bu funksiyanın bir parametr qəbul etdiyini göstərir və bu parametr Django-nun HTTP sorğusunu (request) təmsil edir. id hissəsi isə bu funksiyanın ikinci bir parametr qəbul etdiyini göstərir və bu parametr URL-dəki dinamik bir hissəni təmsil edir. Yəni, bu kodu əlavə etdikdən sonra blog_details adlı bir funksiya təyin olunmuş olacaq və bu funksiya Django tətbiqinizdə bir view (görünüş) funksiyası kimi istifadə ediləcəkdir. Bu funksiya, URL-dəki dinamik id hissəsini qəbul edəcək və bu id-yə uyğun olan blogun detalları səhifəsini "render" edəcəkdir.

#? 15) " blogs = data["blogs"] " - Burda neylədik? Bu kod, Python dilində bir dəyişən (variable) olan "blogs" adlı bir siyahı (list) yaradır. Bu siyahı, "data" adlı bir dəyişənin içərisindəki "blogs" adlı açara aid olan siyahıdır. Yəni, bu kodu əlavə etdikdən sonra "blogs" adlı bir dəyişən yaranacaq və bu dəyişən içərisində "data" adlı bir dəyişənin içərisindəki "blogs" adlı açara aid olan blog məlumatlarını saxlayan bir siyahı olacaqdır.

#? 16) " selectedBlog = [blog for blog in blogs if blog["id"] == id][0] " - Burda neylədik? Bu kod, Python dilində bir siyahı (list) anlayışını (list comprehension) istifadə edərək "blogs" adlı siyahı içərisindəki blogları dövr edir və hər bir blogun "id" açarının dəyərinin "id" adlı parametrə bərabər olub olmadığını yoxlayır. Əgər bərabərdirsə, o blogu yeni bir siyahıya əlavə edir. Nəticədə, bu kod "blogs" adlı siyahı içərisindəki bloglardan yalnız "id" adlı parametrlə eyni olan blogu seçir və bu seçilmiş blogu "selectedBlog" adlı bir dəyişənə təyin edir. "[0]" hissəsi isə seçilmiş blogun ilk elementini (yəni, yalnız bir blogun seçildiyi halda) əldə etmək üçün istifadə olunur. Yəni, bu kodu əlavə etdikdən sonra "selectedBlog" adlı bir dəyişən yaranacaq və bu dəyişən içərisində "blogs" adlı siyahı içərisindəki bloglardan yalnız "id" adlı parametrlə eyni olan blogun məlumatları olacaqdır.
    
#? 17) " return render(request, "templates_myapp/blog-details.html", {"blog": selectedBlog[0]} })" - Burda neylədik? Bu kod, Django-nun "render" funksiyasını istifadə edərək bir HTTP cavabı (response) yaratır və göndərir. "render" funksiyası üç parametr qəbul edir: request - Bu parametr, Django-nun HTTP sorğusunu (request) təmsil edir. "templates_myapp/blog-details.html" - Bu parametr, "render" ediləcək şablonun (template) yolunu göstərir. Bu nümunədə, "templates_myapp" adlı bir qovluğun içərisindəki "blog-details.html" adlı bir şablon "render" ediləcəkdir. {"blog": selectedBlog[0]} - Bu parametr, "render" ediləcək şablona göndəriləcək məlumatları ehtiva edən bir lüğətdir (dictionary). Bu nümunədə, "blog" adlı bir açar və ona aid olan dəyər var. Bu dəyər, "selectedBlog" adlı bir dəyişənin ilk elementidir (yəni, yalnız bir blogun seçildiyi halda). Yəni, bu kodu əlavə etdikdən sonra "blog_details" funksiyası çağırıldığında, "templates_myapp/blog-details.html" adlı şablon "render" ediləcək və bu şablona {"blog": selectedBlog[0]} adlı lüğətdəki məlumatlar göndəriləcəkdir. Nəticə olaraq, istifadəçiyə bu məlumatlarla doldurulmuş bir veb səhifəsi göstəriləcəkdir.
    
#! "views.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 2) "blog-details.html" adlı faylın içərisində aşağıdakı kodları yazırıq.

# {% block content %}

# <div class="container mt-3">
#     <div class="row">
#         <div class="col-3">

#             {% include 'partials/_categories.html' %}

#         </div>

#         <div class="col-9">

#         <div class="card mb-3">
#             <div class="row">
#                 <div class="col-md-3">
#                     <img src="{% static blog.image %}" alt="{{ blog.title}} " class="img-fluid">
#                 </div>
#                 <div class="col-md-9">
#                     <div class="card-body">
#                         <h5 class="card-title">
#                             {{ blog.title }}
#                         </h5>
#                         <p class="card-text">{{ blog.description }}</p>
#                     </div>
#                 </div>
#             </div>
#         </div>
#         </div>
#     </div>
# </div>

# {% endblock %}

#? 1) " {% block content %} " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir blokun (block) başlanğıcını göstərir. "content" adlı bir blok yaratırıq. Bu blok, alt şablonlarda doldurulacaq və fərqli məzmunlar göstərəcəkdir. Yəni bu kodu əlavə etdikdən sonra "index.html" adlı şablonda "content" adlı bir blokun başlanğıcını göstərmiş oluruq.

#? 2) " <div class="container mt-3"> " - Burda neylədik? Bu kod, HTML-də bir konteyner (container) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="container mt-3"" hissəsi isə bu bölmənin "bootstrap"un "container" sinifinə ve "mt-3" sinifinə aid olduğunu göstərir. "container" sinifi, içərisindəki məzmunu mərkəzləşdirir və genişliyini müəyyən bir maksimuma qədər məhdudlaşdırır. "mt-3" sinifi isə bu bölmənin üstündə 3 vahid boşluq (margin-top) əlavə edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki məzmun mərkəzləşdirilmiş və genişliyi müəyyən bir maksimuma qədər məhdudlaşdırılmış olacaqdır və bu bölmənin üstündə 3 vahid boşluq olacaqdır.

#? 3) " <div class="row"> " - Burda neylədik? Bu kod, HTML-də bir sıra (row) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="row"" hissəsi isə bu bölmənin "bootstrap"un "row" sinifinə aid olduğunu göstərir. "row" sinifi, içərisindəki sütunların (columns) düzgün hizalanmasını təmin edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki sütunlar düzgün hizalanmış olacaqdır.

#? 4) " <div class="col-3"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-3"" hissəsi isə bu bölmənin "bootstrap"un "col-3" sinifinə aid olduğunu göstərir. "col-3" sinifi, bu sütunun genişliyinin 12 sütunlu bir ızgarada (grid) 3 sütun genişliyində olduğunu göstərir. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə, 12 sütunlu bir ızgarada 3 sütun genişliyində olacaqdır.

#? 5) " {% include 'partials/_categories.html' %} " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir şablonu daxil etmək (include) üçün istifadə olunur. "{% include 'partials/_categories.html' %}" hissəsi, "partials" adlı qovluğun içərisindəki "_categories.html" adlı şablonu cari şablona daxil edər. Yəni bu kodu əlavə etdikdən sonra "base.html" adlı şablonda "partials/_categories.html" adlı şablonun içərisindəki kodlar işlənəcək və nəticədə "base.html" adlı şablonda "partials/_categories.html" adlı şablonun içərisindəki kodlar görünəcəkdir.

#? 6) " </div> " - Burda neylədik? "class"ı "col-3" olan "div" elementini bağladıq.

#? 7) " <div class="col-9"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-9"" hissəsi isə bu bölmənin "bootstrap"un "col-9" sinifinə aid olduğunu göstərir. "col-9" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sisteminde 9 sütun genişliyində olduğunu göstərir. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə genişliyi 9 sütun olacaqdır.

#? 8) " <div class="card mb-3"> " - Burda neylədik? Bu kod, HTML-də bir kart (card) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card mb-3"" hissəsi isə bu bölmənin "bootstrap"un "card" sinifinə və "mb-3" sinfinə aid olduğunu göstərir. card sinfi bir kart komponenti yaratmaq üçün istifadə olunur və daxilindəki elementləri xüsusi bir stil (üslub) ilə göstərir. "mb-3" sinfi isə bu blokun (bölmənin) alt hissəsinə 3 vahidlik boşluq (margin-bottom) əlavə edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə xüsusi stilə malik bir kart görünəcək və bu kartın altında 3 vahidlik boşluq buraxılacaqdır.

#? 9) " <div class="row"> " - Burda neylədik? Bu kod, HTML-də bir sıra (row) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="row"" hissəsi isə bu bölmənin "bootstrap"un "row" sinifinə aid olduğunu göstərir. "row" sinifi, içərisindəki sütunların (columns) düzgün hizalanmasını təmin edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki sütunlar düzgün hizalanmış olacaqdır.

#? 10) " <div class="col-md-3"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-3"" hissəsi isə bu bölmənin "bootstrap"un "col-md-3" sinifinə aid olduğunu göstərir. "col-md-3" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 3 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 3 sütun olacaq şəkildə hizalanacaqdır.

#? 11) " <img src="{% static blog.image %}" alt="{{ blog.title}} " class="img-fluid"> " - Burda neylədik? Bu kod, HTML-də bir şəkil (image) elementi yaratmaq üçün istifadə olunur. <img> teqi bir şəkli göstərmək üçün istifadə edilir. src atributu şəklin qaynağını (mənbəyini) bildirir və burada Django-nun static şablon teqindən (template tag) istifadə edilərək blog.image dəyişənindəki şəkil yolu qeyd olunur. alt atributu şəkil yüklənmədikdə və ya tapılmadıqda göstəriləcək alternativ mətni bildirir və burada blog.title dəyişənindəki başlıqdan istifadə edilir. class="img-fluid" hissəsi isə bu şəklin Bootstrap-ın img-fluid klasına aid olduğunu göstərir, bu da şəklin yerləşdiyi konteynerin genişliyinə uyğun olaraq avtomatik ölçüləndirilməsini təmin edir. Yəni, bu kodu əlavə etdikdən sonra veb səhifənizdə blog.image dəyişənindəki şəkil göstəriləcək və şəkil yüklənmədikdə blog.title dəyişənindəki başlıq alternativ mətn kimi görünəcəkdir. Bundan əlavə, şəkil yerləşdiyi konteynerin genişliyinə görə avtomatik olaraq ölçüləndiriləcəkdir.

#? 12) " </div> " - Burda neylədik? "class"ı "col-md-3" olan "div" elementini bağladıq.

#? 13) " <div class="col-md-9"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-9"" hissəsi isə bu bölmənin "bootstrap"un "col-md-9" sinifinə aid olduğunu göstərir. "col-md-9" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 9 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 9 sütun olacaq şəkildə hizalanacaqdır.

#? 14) " <div class="card-body"> " - Burda neylədik? Bu kod, HTML-də bir kartın (card) içərisindəki məzmunu (content) yerləşdirmək üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card-body"" hissəsi isə bu bölmənin "bootstrap"un "card-body" sinifinə aid olduğunu göstərir. "card-body" sinifi, bir kartın içərisindəki məzmunu xüsusi bir stil (üslub) ilə göstərir və kartın əsas hissəsini təşkil edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdəki bu bölmə kartın içərisindəki məzmunu xüsusi bir stil ilə göstərəcəkdir.

#? 15) " <h5 class="card-title">{{ blog.title }}</h5> " - Burda neylədik? Bu kod, HTML-də bir başlıq (heading) elementi yaratmaq üçün istifadə olunur. <h5> teqi HTML-də bir başlıq səviyyəsini bildirir və burada card-title klasına sahib bir başlıq yaradılmışdır. {{ blog.title }} ifadəsi isə Django-nun şablon dilində (template language) bir dəyişəni təmsil edir və bu dəyişənin dəyəri blog.title olaraq qeyd olunmuşdur. Yəni, bu kodu əlavə etdikdən sonra veb səhifənizdə blog.title dəyişəninin dəyəri card-title klasına sahib bir başlıq kimi görüntülənəcəkdir.

#? 16) " <p class="card-text">{{ blog.description }}</p> " - Burda neylədik? Bu kod, HTML-də bir paragraf (paragraph) elementi  yaratmaq üçün istifadə olunur. "<p>"" teqi bir paraqraf yaratmaq üçün istifadə edilir. "class="card-text""" hissəsi isə bu paraqrafın Bootstrap-ın "card-text" klasına aid olduğunu göstərir, bu da paraqrafa kart daxilindəki mətn üçün xüsusi bir stil tətbiq edir. "{{ blog.description }}" hissəsi isə paraqrafın görünən mətnini təyin edir və burada "blog.description" dəyişənindəki açıqlama (təsvir) göstərilir. Yəni, bu kodu əlavə etdikdən sonra veb səhifənizdə "blog.description" dəyişənindəki açıqlamanı göstərən bir paraqraf olacaq və bu paraqraf "card-text" klasına aid olduğu üçün kart daxilindəki mətnə xüsusi bir stil tətbiq ediləcəkdir.

#? 17) " </div> " - Burda neylədik? "class"ı "card-body" olan "div" elementini bağladıq.

#? 18) " </div> " - Burda neylədik? "class"ı "col-md-9" olan "div" elementini bağladıq.

#? 19) " </div> " - Burda neylədik? "class"ı "row" olan "div" elementini bağladıq.

#? 20) " </div> " - Burda neylədik? "class"ı "card mb-3" olan "div" elementini bağladıq.

#? 21) " </div> " - Burda neylədik? "class"ı "col-9" olan "div" elementini bağladıq.

#? 22) " </div> " - Burda neylədik? "class"ı "row" olan "div" elementini bağladıq.

#? 23) " </div> " - Burda neylədik? "class"ı "container mt-3" olan "div" elementini bağladıq.

#? 24) " {% endblock %} " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir blokun (block) sonunu göstərir. "content" adlı blokun sonunu göstərmiş oluruq. Yəni bu kodu əlavə etdikdən sonra "index.html" adlı şablonda "content" adlı blokun sonunu göstərmiş oluruq.

#! "blog-details.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#* Bunların hamısın belə yazdıqdan sonra, 

#* "http://127.0.0.1:8000/user" və "http://127.0.0.1:8000/user/index" ünvanına daxil olduqda "index.html" adlı bir səhifə göstəriləcəkdir və bu dəfə bu ünavnlarda "card"ların hamısı eyni olacaqdır. Çünki biz "base.html" adlı faylın içərisindəki "card mb-3"lərin hamısını deaktiv etmişdik və yalnız bir "card mb-3"ü kopyalayaraq "templates_myapp/partials/_blog.html" adlı fayla yapışdırmışdıq. Daha sonra isə "base.html" adlı faylın içərisində aşağıdakı kodu yazmışdıq. Amma bu dəfə biz dinamik hala gətirmiş olduq. Yəni birdən çox səhifə yaratdıq və "navbar"ı ayrı "card"ları ayrı yerdən inteqrasiya etmiş olduq. Əlavə olaraq biz bu dəfə "link"ləri dinamik hala gətirdik. Yəni yuxarıdakı "link"lərə kliklədikdə "index.html" və "blog.html" səhifələrinə yönləndiriləcəkdir. Əvvəlki dərslərdə isə bu "link"lər statik idi. Yəni kliklədikdə heç bir səhifəyə yönləndirmirdi. Əlavə olaraq biz bu dəfə bura daxil olduqda bizə bir "card" məlumatı göstəriləcəkdir. Çünki "index" funksiyası çağırıldığında, "templates_myapp/index.html" adlı şablon "render" ediləcək və bu şablona "context" adlı lüğətdəki "blog" məlumatları göndəriləcəkdir. Nəticə olaraq, istifadəçiyə bu məlumatlarla doldurulmuş bir veb səhifəsi göstəriləcəkdir.

#* "http://127.0.0.1:8000/user/blogs" ünvanına daxil olduqda "blog.html" adlı bir səhifə göstəriləcəkdir və bu dəfə bu ünavnlarda "card"ların hamısı eyni olacaqdır. Çünki biz "base.html" adlı faylın içərisindəki "card mb-3"lərin hamısını deaktiv etmişdik və yalnız bir "card mb-3"ü kopyalayaraq "templates_myapp/partials/_blog.html" adlı fayla yapışdırmışdıq. Daha sonra isə "base.html" adlı faylın içərisində aşağıdakı kodu yazmışdıq. Amma bu dəfə biz dinamik hala gətirmiş olduq. Yəni birdən çox səhifə yaratdıq və "navbar"ı ayrı "card"ları ayrı yerdən inteqrasiya etmiş olduq. Əlavə olaraq biz bu dəfə "link"ləri dinamik hala gətirdik. Yəni yuxarıdakı "link"lərə kliklədikdə "index.html" və "blog.html" səhifələrinə yönləndiriləcəkdir. Əvvəlki dərslərdə isə bu "link"lər statik idi. Yəni kliklədikdə heç bir səhifəyə yönləndirmirdi. Əlavə olaraq biz bu dəfə bura daxil olduqda bizə iki "card" məlumatı göstəriləcəkdir. Çünki "blogs" funksiyası çağırıldığında, "templates_myapp/blog.html" adlı şablon "render" ediləcək və bu şablona "context" adlı lüğətdəki "blog" məlumatları göndəriləcəkdir. Nəticə olaraq, istifadəçiyə bu məlumatlarla doldurulmuş bir veb səhifəsi göstəriləcəkdir.

#* "http://127.0.0.1:8000/user/blogs/1" və "http://127.0.0.1:8000/user/blogs/5" və s. ünvanlarına daxil olduqda isə "blog-details.html" adlı bir səhifə göstəriləcəkdir və bu dəfə bu ünavnlarda "card"ların hamısı eyni olacaqdır. Çünki biz "base.html" adlı faylın içərisindəki "card mb-3"lərin hamısını deaktiv etmişdik və yalnız bir "card mb-3"ü kopyalayaraq "templates_myapp/partials/_blog.html" adlı fayla yapışdırmışdıq. Daha sonra isə "base.html" adlı faylın içərisində aşağıdakı kodu yazmışdıq. Amma bu dəfə biz dinamik hala gətirmiş olduq. Yəni birdən çox səhifə yaratdıq və "navbar"ı ayrı "card"ları ayrı yerdən inteqrasiya etmiş olduq. "blog-details" səhifəsində isə "card"lar olmayacaqdır. Çünki onları əlavə etmədik.Əlavə olaraq biz bu dəfə "link"ləri dinamik hala gətirdik. Yəni yuxarıdakı "link"lərə kliklədikdə "index.html" və "blog.html" səhifələrinə yönləndiriləcəkdir. Əvvəlki dərslərdə isə bu "link"lər statik idi. Yəni kliklədikdə heç bir səhifəyə yönləndirmirdi. Amma biz "blog-details" səhifəsinə heç bir "link" əlavə etmədik. Yəni bu səhifədə heç bir "link" olmayacaqdır. Çünki biz onu əlavə etmədik. Yəni bu səhifəyə yalnız "http://127.0.0.1:8000/user/blogs/1" və "http://127.0.0.1:8000/user/blogs/5" və s. ünvanlarına daxil olduqda daxil ola biləcəksiniz. Amma bu səhifədə biz heç bir "card" məlumatı görməyəcəyik. Çünki biz onu əlavə etmədik. Yəni bu səhifədə yalnız "id" məlumatı görsənəcəkdir. Amma bu dəfə "http://127.0.0.1:8000/user/blogs/1" və "http://127.0.0.1:8000/user/blogs/2" ünvanlarına daxil olduqda "card" məlumatları göstəriləcəkdir. Ancaq yalnız bir "card" məlumatı göstəriləcəkdir. Buna səbəb isə "blog_details" funksiyasında "selectedBlog" adlı bir dəyişən yaratmışıq və bu dəyişən "blogs" adlı siyahı içərisindəki bloglardan yalnız "id" adlı parametrlə eyni olan blogun məlumatlarını saxlayır. Yəni bu kodu əlavə etdikdən sonra "blog_details" funksiyası çağırıldığında, "templates_myapp/blog-details.html" adlı şablon "render" ediləcək və bu şablona {"blog": selectedBlog[0]} adlı lüğətdəki məlumatlar göndəriləcəkdir. Nəticə olaraq, istifadəçiyə bu məlumatlarla doldurulmuş bir veb səhifəsi göstəriləcəkdir.


# *******************************


#& 21) Django Models

#^ 1) Bunları yazmamışdan öncə "base.html"da " <!-- & 9) Öncə yaratdığımız ana qovluq olan "myproject" adlı qovluğun içərisində "templates" adlı bir qovluq yaratmalıyıq. --> " bu hissəyə aid olanı deaktiv edirik. Amma " {% block content %} {% endblock %} " bu hissəni saxlayırıq hələki silmirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 2) Daha sonra "index.html"da " <!--& 12) Bu dəfə ana qovluq olan "myproject" adlı qovluğun içərisində yox bu çölündə "static" adlı bir qovluq yaradaq səhifələrin arxa-fon rəngini dəyişək va ana səhifəyə yəni "index.html"a ordan bir şəkil əlavə edək. --> " və " <!--& 13) Hər bir səhifənin özünə bir "css" faylı əlavə edək. --> " bu hissəyə aid olanı deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 3) Ardınca "myproject" adlı əsas qovluğun içərisində "myapp" adlı qovluğun içərisində olan "templates" adlı bir qovluq var idi. Bu qovluğun içərisində "templates_myapp" adlı bir qovluq var idi. Bu qovluğun içərisində isə "css" adlı bir qovluq var idi. Bu qovluğun içərisində "home.css" adlı bir fayl var. O faylında " /*& 13) Hər bir səhifənin özünə bir "css" faylı əlavə edək. */ " u hissəyə aid olanı deaktiv edirik. Yəni ümumi deaktiv edirik elə. (Bunları keçən dərs deaktiv etmişdik)

#^ 4) "base.html"da " <!--& 15) Bootstrap ile Dizayn verərək səhifəmizi gözəlləşdirək. --> " bu hissəyə aid olan "navbar"ı deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 5) "base.html"da " <!--& 15) Bootstrap ile Dizayn verərək səhifəmizi gözəlləşdirək. --> " bu hissəyə aid olan "list-group"u deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 6) "base.html"da " <!--& 15) Bootstrap ile Dizayn verərək səhifəmizi gözəlləşdirək. --> " bu hissəyə aid olan "card mb-3"lərin hamısın deaktiv edirik. Yalnız bir "card mb-3"ü kopyalayırıq. (Bunları keçən dərs deaktiv etmişdik)

#^ 7) "base.html"da " <!--& 16) Partial Templates ilə işləmək. --> " bu hissəyə aid olan "includ"u deaktiv edirik. Yəni " {% include 'partials/_navbar.html' %} " bu kodu deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 8) "base.html"da "class"ı "container" olana aid hərşeyi deaktiv edirik. Yəni " <div class="container"> "in içində olan hərşeyi deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 9) "base.html"da olan bütün " {% block content %} {% endblock %} " bunları silirik. Yəni "base.html"da " {% block content %} {% endblock %} " bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 10) "base.html"da "  <!--& 16) Partial Templates ilə işləmək. --> " bu hissəyə aid olan "{% include 'templates_myapp/partials/_blog.html' %}" bunların hamısın sildik. Yəni "base.html"da "{% include 'templates_myapp/partials/_blog.html' %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 11) "index.html"da "{% block content %}" və ondan bir qədər aşağıda olan "{% endblock %}" silirik. Yəni "index.html"da "{% block content %}" və "{% endblock %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs silmişdik)

#^ 12) "blog.html"da "{% block content %}" və "{% endblock %}" silirik. Yəni "index.html"da "{% block content %}" və "{% endblock %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs silmişdik)

#^ 13) "blog.html"da "{% block content %} <h1>Blogs Details {{ id }}</h1> {% endblock %}" silirik. Yəni "index.html"da "{% block content %} <h1>Blogs Details {{ id }}</h1> {% endblock %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır.  (Bunları keçən dərs silmişdik)

#^ 14) "index.html" faylının içində <!--& 17) Bu dəfə hər səhifəyə özəl olsun. Yəni biraz daha dinamik hala gətirək. -->" bu hissəyə aid olan "{% include 'templates_myapp/partials/_blog.html' %}" bunların hamısın sildik. Yəni "index.html"da "{% include 'templates_myapp/partials/_blog.html' %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 15) "blog.html" faylının içində <!--& 17) Bu dəfə hər səhifəyə özəl olsun. Yəni biraz daha dinamik hala gətirək. -->" bu hissəyə aid olan "{% include 'templates_myapp/partials/_blog.html' %}" bunların hamısın sildik. Yəni "blog.html"da "{% include 'templates_myapp/partials/_blog.html' %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 16) "views.py" adlı faylın içindəki " #& 8) " bu hissəyə aid olan bütün kodları silirik. Yəni "views.py"da " #& 8) " bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır.

#^ 17) "index.html" faylınını içində "<!--& 18) Page Links -->" bu hissəyə aid olan "{% for i in "xxxx" %} {% include 'templates_myapp/partials/_blog.html' %} {% endfor %}" bu kodu silirik. Yəni "index.html"da "{% for i in "xxxx" %} {% include 'templates_myapp/partials/_blog.html' %} {% endfor %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır.

#^ 18) "blog.html" faylınını içində "<!--& 18) Page Links -->" bu hissəyə aid olan "{% for i in "xxxx" %} {% include 'templates_myapp/partials/_blog.html' %} {% endfor %}" bu kodu silirik. Yəni "blog.html"da "{% for i in "xxxx" %} {% include 'templates_myapp/partials/_blog.html' %} {% endfor %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 19) "_blog.html" faylının içindəki "<!--& 18) Page Links -->" bu hissəyə aid olan bütün kodları silirik. Yəni "_blog.html"da "<!--& 18) Page Links -->" bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır. 

#^ 20) "views.py" adlı faylın içindəki " #& 19) " bu hissəyə aid olan bütün kodları silirik. Yəni "views.py"da " #& 8) " bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır.

#^ 21) "blog-details.html" adlı faylın içindəki " <!--& 17) Bu dəfə hər səhifəyə özəl olsun. Yəni biraz daha dinamik hala gətirək. --> " bu hissəyə aid olan bütün kodları silirik. Yəni "blog-details.html"da " <!--& 17) Bu dəfə hər səhifəyə özəl olsun. Yəni biraz daha dinamik hala gətirək. --> " bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır.

#^ 22) "blog-details.html" adlı faylın içindəki " {% extends "base.html" %} " bunu ən başa aldıq.

#? 1) Ana qovluq olan "myproject" adlı qovluğun içərisində "myapp" adlı qovluğun içərisində olan "models.py" adlı bir fayla aşağıdakı kodları yazırıq.

# class Blog(models.Model):
#     title = models.CharField(max_length=200)
#     image = models.ImageField(max_lenght=50)
#     description = models.TextField()
#     is_active = models.BooleanField(default=False)
#     is_home = models.BooleanField(default=False)

# class Category(models.Model):
#     name = models.CharField(max_length=150)

#? 1) " class Blog(models.Model): " - Burda neylədik? Bu kod, Django-nun model (model) sinifini istifadə edərək bir "Blog" adlı model yaratmaq üçün istifadə olunur. "models.Model" sinifi, Django-nun model sinifidir və bu sinifi miras alaraq yeni bir model yaradırıq. Yəni bu kodu əlavə etdikdən sonra "Blog" adlı bir model yaradılmış olacaqdır.

#? 2) " title = models.CharField(max_length=200) " - Burda neylədik? Bu kod, "Blog" modelinə "title" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.CharField" sinifi,Django-nun simvol sahəsi (character field) klasıdır və bu klasdan istifadə edərək bir simvol sahəsi yaradırıq. "max_length=200" parametri isə bu simvol sahəsininin maksimum uzunluğunu 200 simvol olaraq təyin edir. Yəni bu kodu əlavə etdikdən sonra Blog modelinə title adlı bir simvol sahəsi əlavə olunmuş olacaq və bu sahənin maksimum uzunluğu 200 simvol təşkil edəcəkdir.

#? 3) " image = models.ImageField(max_lenght=50) " - Burda neylədik? Bu kod, "Blog" modelinə "image" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.ImageField" sinifi, Django-nun şəkil sahəsi (image field) klasıdır və bu klasdan istifadə edərək bir şəkil sahəsi yaradırıq. "max_length=50" parametri isə bu şəkil sahəsininin maksimum uzunluğunu 50 simvol olaraq təyin edər. Yəni bu kodu əlavə etdikdən sonra Blog modelinə image adlı bir şəkil sahəsi əlavə olunmuş olacaq və bu sahənin maksimum uzunluğu 50 simvol təşkil edəcəkdir.

#? 4) " description = models.TextField() " - Burda neylədik? Bu kod, "Blog" modelinə "description" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.TextField" sinifi, Django-nun mətn sahəsi (text field) klasıdır və bu klasdan istifadə edərək bir mətn sahəsi yaradırıq. Yani bu kodu əlavə etdikdən sonra Blog modeline description adlı bir mətn sahəsi əlavə etmiş olacaq və bu sahənin uzunluğu hədsiz olacaqtır.

#? 5) " is_active = models.BooleanField(default=False) " - Burda neylədik? Bu kod, "Blog" modelinə "is_active" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.BooleanField" sinifi, Django-nun boolean sahəsi (boolean field) klasıdır və bu klasdan istifadə edərək bir boolean sahəsi yaradırıq. "default=False" parametri isə bu boolean sahəsininin varsayılan (default) dəyərini "False" olaraq təyin edər. Yəni bu kodu əlavə etdikdən sonra Blog modeline "is_active" adlı bir boolean sahəsi əlavə etmiş olacaq və bu sahənin varsayılan dəyəri "False" olacaqdır.

#? 6) " is_home = models.BooleanField(default=False) " - Burda neylədik? Bu kod, "Blog" modelinə "is_home" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.BooleanField" sinifi, Django-nun boolean sahəsi (boolean field) klasıdır və bu klasdan istifadə edərək bir boolean sahəsi yaradırıq. "default=False" parametri isə bu boolean sahəsininin varsayılan (default) dəyərini "False" olaraq təyin edər. Yəni bu kodu əlavə etdikdən sonra Blog modeline "is_home" adlı bir boolean sahəsi əlavə etmiş olacaq və bu sahənin varsayılan dəyəri "False" olacaqdır.

#? 7) " class Category(models.Model): " - Burda neylədik? Bu kod, Django-nun model (model) sinifini istifadə edərək bir "Category" adlı model yaratmaq üçün istifadə olunur. "models.Model" sinifi, Django-nun model sinifidir və bu sinifi miras alaraq yeni bir model yaradırıq. Yəni bu kodu əlavə etdikdən sonra "Category" adlı bir model yaradılmış olacaqdır.

#? 8) " name = models.CharField(max_length=150) " - Burda neylədik? Bu kod, "Category" modelinə "name" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.CharField" sinifi,Django-nun simvol sahəsi (character field) klasıdır və bu klasdan istifadə edərək bir simvol sahəsi yaradırıq. "max_length=150" parametri isə bu simvol sahəsininin maksimum uzunluğunu 150 simvol olaraq təyin edir. Yəni bu kodu əlavə etdikdən sonra Category modeline name adlı bir simvol sahəsi əlavə olunmuş olacaq və bu sahənin maksimum uzunluğu 150 simvol təşkil edəcəkdir.

#! "models.py" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#* Bunların hamısın belə yazdıqdan sonra, 

#* "http://127.0.0.1:8000/user" və "http://127.0.0.1:8000/user/index" ünvanına daxil olduqda "index.html" adlı bir səhifə göstəriləcəkdir və bu dəfə bu ünavnlarda "card"ların hamısı eyni olacaqdır. Çünki biz "base.html" adlı faylın içərisindəki "card mb-3"lərin hamısını deaktiv etmişdik və yalnız bir "card mb-3"ü kopyalayaraq "templates_myapp/partials/_blog.html" adlı fayla yapışdırmışdıq. Daha sonra isə "base.html" adlı faylın içərisində aşağıdakı kodu yazmışdıq. Amma bu dəfə biz dinamik hala gətirmiş olduq. Yəni birdən çox səhifə yaratdıq və "navbar"ı ayrı "card"ları ayrı yerdən inteqrasiya etmiş olduq. Əlavə olaraq biz bu dəfə "link"ləri dinamik hala gətirdik. Yəni yuxarıdakı "link"lərə kliklədikdə "index.html" və "blog.html" səhifələrinə yönləndiriləcəkdir. Əvvəlki dərslərdə isə bu "link"lər statik idi. Yəni kliklədikdə heç bir səhifəyə yönləndirmirdi. Əlavə olaraq biz bu dəfə bura daxil olduqda bizə bir "card" məlumatı göstəriləcəkdir. Çünki "index" funksiyası çağırıldığında, "templates_myapp/index.html" adlı şablon "render" ediləcək və bu şablona "context" adlı lüğətdəki "blog" məlumatları göndəriləcəkdir. Nəticə olaraq, istifadəçiyə bu məlumatlarla doldurulmuş bir veb səhifəsi göstəriləcəkdir.

#* "http://127.0.0.1:8000/user/blogs" ünvanına daxil olduqda "blog.html" adlı bir səhifə göstəriləcəkdir və bu dəfə bu ünavnlarda "card"ların hamısı eyni olacaqdır. Çünki biz "base.html" adlı faylın içərisindəki "card mb-3"lərin hamısını deaktiv etmişdik və yalnız bir "card mb-3"ü kopyalayaraq "templates_myapp/partials/_blog.html" adlı fayla yapışdırmışdıq. Daha sonra isə "base.html" adlı faylın içərisində aşağıdakı kodu yazmışdıq. Amma bu dəfə biz dinamik hala gətirmiş olduq. Yəni birdən çox səhifə yaratdıq və "navbar"ı ayrı "card"ları ayrı yerdən inteqrasiya etmiş olduq. Əlavə olaraq biz bu dəfə "link"ləri dinamik hala gətirdik. Yəni yuxarıdakı "link"lərə kliklədikdə "index.html" və "blog.html" səhifələrinə yönləndiriləcəkdir. Əvvəlki dərslərdə isə bu "link"lər statik idi. Yəni kliklədikdə heç bir səhifəyə yönləndirmirdi. Əlavə olaraq biz bu dəfə bura daxil olduqda bizə iki "card" məlumatı göstəriləcəkdir. Çünki "blogs" funksiyası çağırıldığında, "templates_myapp/blog.html" adlı şablon "render" ediləcək və bu şablona "context" adlı lüğətdəki "blog" məlumatları göndəriləcəkdir. Nəticə olaraq, istifadəçiyə bu məlumatlarla doldurulmuş bir veb səhifəsi göstəriləcəkdir.

#* "http://127.0.0.1:8000/user/blogs/1" və "http://127.0.0.1:8000/user/blogs/5" və s. ünvanlarına daxil olduqda isə "blog-details.html" adlı bir səhifə göstəriləcəkdir və bu dəfə bu ünavnlarda "card"ların hamısı eyni olacaqdır. Çünki biz "base.html" adlı faylın içərisindəki "card mb-3"lərin hamısını deaktiv etmişdik və yalnız bir "card mb-3"ü kopyalayaraq "templates_myapp/partials/_blog.html" adlı fayla yapışdırmışdıq. Daha sonra isə "base.html" adlı faylın içərisində aşağıdakı kodu yazmışdıq. Amma bu dəfə biz dinamik hala gətirmiş olduq. Yəni birdən çox səhifə yaratdıq və "navbar"ı ayrı "card"ları ayrı yerdən inteqrasiya etmiş olduq. "blog-details" səhifəsində isə "card"lar olmayacaqdır. Çünki onları əlavə etmədik.Əlavə olaraq biz bu dəfə "link"ləri dinamik hala gətirdik. Yəni yuxarıdakı "link"lərə kliklədikdə "index.html" və "blog.html" səhifələrinə yönləndiriləcəkdir. Əvvəlki dərslərdə isə bu "link"lər statik idi. Yəni kliklədikdə heç bir səhifəyə yönləndirmirdi. Amma biz "blog-details" səhifəsinə heç bir "link" əlavə etmədik. Yəni bu səhifədə heç bir "link" olmayacaqdır. Çünki biz onu əlavə etmədik. Yəni bu səhifəyə yalnız "http://127.0.0.1:8000/user/blogs/1" və "http://127.0.0.1:8000/user/blogs/5" və s. ünvanlarına daxil olduqda daxil ola biləcəksiniz. Amma bu səhifədə biz heç bir "card" məlumatı görməyəcəyik. Çünki biz onu əlavə etmədik. Yəni bu səhifədə yalnız "id" məlumatı görsənəcəkdir. Amma bu dəfə "http://127.0.0.1:8000/user/blogs/1" və "http://127.0.0.1:8000/user/blogs/2" ünvanlarına daxil olduqda "card" məlumatları göstəriləcəkdir. Ancaq yalnız bir "card" məlumatı göstəriləcəkdir. Buna səbəb isə "blog_details" funksiyasında "selectedBlog" adlı bir dəyişən yaratmışıq və bu dəyişən "blogs" adlı siyahı içərisindəki bloglardan yalnız "id" adlı parametrlə eyni olan blogun məlumatlarını saxlayır. Yəni bu kodu əlavə etdikdən sonra "blog_details" funksiyası çağırıldığında, "templates_myapp/blog-details.html" adlı şablon "render" ediləcək və bu şablona {"blog": selectedBlog[0]} adlı lüğətdəki məlumatlar göndəriləcəkdir. Nəticə olaraq, istifadəçiyə bu məlumatlarla doldurulmuş bir veb səhifəsi göstəriləcəkdir.

#* Bu dərsimizdə isə biz bir "Blog" adlı bir model yaratdıq və bu modelin içərisində "title", "image", "description", "is_active" və "is_home" adlı sahələr yaratdıq. Daha sonra isə "Category" adlı bir model yaratdıq və bu modelin içərisində isə yalnız "name" adlı bir sahə yaratdıq.









#! https://docs.djangoproject.com/en/6.0/ref/models/ - #! https://docs.djangoproject.com/en/6.0/ref/models/fields/ - Django-nun model sahələri haqqında ətraflı məlumat üçün bu linklərə daxil ola bilərsiniz. Bu linklərdə Django-nun model sahələrinin növləri, parametrləri və istifadə qaydaları haqqında geniş məlumat verilmişdir. Hər bir sahə növü üçün nümunələr və izahlar da mövcuddur. Bu linkləri istifadə edərək Django modellərində istifadə olunan sahələr haqqında daha ətraflı məlumat əldə edə bilərsiniz.


# *******************************


#& 22) Migrations

#^ 1) Bunları yazmamışdan öncə "base.html"da " <!-- & 9) Öncə yaratdığımız ana qovluq olan "myproject" adlı qovluğun içərisində "templates" adlı bir qovluq yaratmalıyıq. --> " bu hissəyə aid olanı deaktiv edirik. Amma " {% block content %} {% endblock %} " bu hissəni saxlayırıq hələki silmirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 2) Daha sonra "index.html"da " <!--& 12) Bu dəfə ana qovluq olan "myproject" adlı qovluğun içərisində yox bu çölündə "static" adlı bir qovluq yaradaq səhifələrin arxa-fon rəngini dəyişək va ana səhifəyə yəni "index.html"a ordan bir şəkil əlavə edək. --> " və " <!--& 13) Hər bir səhifənin özünə bir "css" faylı əlavə edək. --> " bu hissəyə aid olanı deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 3) Ardınca "myproject" adlı əsas qovluğun içərisində "myapp" adlı qovluğun içərisində olan "templates" adlı bir qovluq var idi. Bu qovluğun içərisində "templates_myapp" adlı bir qovluq var idi. Bu qovluğun içərisində isə "css" adlı bir qovluq var idi. Bu qovluğun içərisində "home.css" adlı bir fayl var. O faylında " /*& 13) Hər bir səhifənin özünə bir "css" faylı əlavə edək. */ " u hissəyə aid olanı deaktiv edirik. Yəni ümumi deaktiv edirik elə. (Bunları keçən dərs deaktiv etmişdik)

#^ 4) "base.html"da " <!--& 15) Bootstrap ile Dizayn verərək səhifəmizi gözəlləşdirək. --> " bu hissəyə aid olan "navbar"ı deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 5) "base.html"da " <!--& 15) Bootstrap ile Dizayn verərək səhifəmizi gözəlləşdirək. --> " bu hissəyə aid olan "list-group"u deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 6) "base.html"da " <!--& 15) Bootstrap ile Dizayn verərək səhifəmizi gözəlləşdirək. --> " bu hissəyə aid olan "card mb-3"lərin hamısın deaktiv edirik. Yalnız bir "card mb-3"ü kopyalayırıq. (Bunları keçən dərs deaktiv etmişdik)

#^ 7) "base.html"da " <!--& 16) Partial Templates ilə işləmək. --> " bu hissəyə aid olan "includ"u deaktiv edirik. Yəni " {% include 'partials/_navbar.html' %} " bu kodu deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 8) "base.html"da "class"ı "container" olana aid hərşeyi deaktiv edirik. Yəni " <div class="container"> "in içində olan hərşeyi deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 9) "base.html"da olan bütün " {% block content %} {% endblock %} " bunları silirik. Yəni "base.html"da " {% block content %} {% endblock %} " bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 10) "base.html"da "  <!--& 16) Partial Templates ilə işləmək. --> " bu hissəyə aid olan "{% include 'templates_myapp/partials/_blog.html' %}" bunların hamısın sildik. Yəni "base.html"da "{% include 'templates_myapp/partials/_blog.html' %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 11) "index.html"da "{% block content %}" və ondan bir qədər aşağıda olan "{% endblock %}" silirik. Yəni "index.html"da "{% block content %}" və "{% endblock %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs silmişdik)

#^ 12) "blog.html"da "{% block content %}" və "{% endblock %}" silirik. Yəni "index.html"da "{% block content %}" və "{% endblock %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs silmişdik)

#^ 13) "blog.html"da "{% block content %} <h1>Blogs Details {{ id }}</h1> {% endblock %}" silirik. Yəni "index.html"da "{% block content %} <h1>Blogs Details {{ id }}</h1> {% endblock %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır.  (Bunları keçən dərs silmişdik)

#^ 14) "index.html" faylının içində <!--& 17) Bu dəfə hər səhifəyə özəl olsun. Yəni biraz daha dinamik hala gətirək. -->" bu hissəyə aid olan "{% include 'templates_myapp/partials/_blog.html' %}" bunların hamısın sildik. Yəni "index.html"da "{% include 'templates_myapp/partials/_blog.html' %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 15) "blog.html" faylının içində <!--& 17) Bu dəfə hər səhifəyə özəl olsun. Yəni biraz daha dinamik hala gətirək. -->" bu hissəyə aid olan "{% include 'templates_myapp/partials/_blog.html' %}" bunların hamısın sildik. Yəni "blog.html"da "{% include 'templates_myapp/partials/_blog.html' %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 16) "views.py" adlı faylın içindəki " #& 8) " bu hissəyə aid olan bütün kodları silirik. Yəni "views.py"da " #& 8) " bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır.

#^ 17) "index.html" faylınını içində "<!--& 18) Page Links -->" bu hissəyə aid olan "{% for i in "xxxx" %} {% include 'templates_myapp/partials/_blog.html' %} {% endfor %}" bu kodu silirik. Yəni "index.html"da "{% for i in "xxxx" %} {% include 'templates_myapp/partials/_blog.html' %} {% endfor %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır.

#^ 18) "blog.html" faylınını içində "<!--& 18) Page Links -->" bu hissəyə aid olan "{% for i in "xxxx" %} {% include 'templates_myapp/partials/_blog.html' %} {% endfor %}" bu kodu silirik. Yəni "blog.html"da "{% for i in "xxxx" %} {% include 'templates_myapp/partials/_blog.html' %} {% endfor %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 19) "_blog.html" faylının içindəki "<!--& 18) Page Links -->" bu hissəyə aid olan bütün kodları silirik. Yəni "_blog.html"da "<!--& 18) Page Links -->" bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır. 

#^ 20) "views.py" adlı faylın içindəki " #& 19) " bu hissəyə aid olan bütün kodları silirik. Yəni "views.py"da " #& 8) " bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır.

#^ 21) "blog-details.html" adlı faylın içindəki " <!--& 17) Bu dəfə hər səhifəyə özəl olsun. Yəni biraz daha dinamik hala gətirək. --> " bu hissəyə aid olan bütün kodları silirik. Yəni "blog-details.html"da " <!--& 17) Bu dəfə hər səhifəyə özəl olsun. Yəni biraz daha dinamik hala gətirək. --> " bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır.

#^ 22) "blog-details.html" adlı faylın içindəki " {% extends "base.html" %} " bunu ən başa aldıq.

#? 1) Terminalda aşağdakı əmrləri yazırıq.

#^ 1) Öncə bizdə əvvəlcədən olan "migrations"ları işlək vəziyyətə gətirək.
#* python manage.py migrate
#^ Bu əmri işlətdikdə "Applying contenttypes.0001_initial... OK" və "Applying auth.0001_initial... OK" və s. kimi mesajlar görsənəcəkdir. Bu mesajlar, Django-nun "migrations" sisteminin işlədiyini və verilənlər bazasında lazımi cədvəllərin yaradıldığını göstərir.
#^ 2) Daha sonra "DB Browser (SQLite)" proqramını açırıq.
#^ 3) "DB Browser (SQLite)" proqramında "Open Database" düyməsinə klikləyirik.
#^ 4) Açılan pəncərədə "myproject" adlı qovluğun içərisində "db.sqlite3" adlı bir fayl var. O faylı seçirik və "Open" düyməsinə klikləyirik.
#^ Belə etdikdə "DB Browser (SQLite)" proqramında "db.sqlite3" adlı verilənlər bazası açılacaqdır və içində çoxlu məlumatlar görsənəcəkdir. Bu məlumatlar, Django-nun "migrations" sistemi tərəfindən yaradılan cədvəllər və məlumatlardır. Bu cədvəllər arasında "auth_user", "auth_group", "auth_permission", "django_content_type" və s. kimi cədvəllər olacaqdır. Bu cədvəllər, Django-nun istifadəçi idarəetmə sistemi, icazə sistemi və digər funksiyalarını təmin etmək üçün istifadə olunur. Bu cədvəllərin içindəki məlumatlar isə Django-nun işləməsi üçün lazımi məlumatlardır. Əvvəl məlumat bazası boş idi, amma "migrate" əmri işlədikdən sonra bu cədvəllər və məlumatlar yaradılmış oldu.
#^ 5) Daha sonra terminala geri dönürük və aşağıdakı əmri yazaraq layihəmizi çalışdırırıq.
#* python manage.py runserver
#^ Bu əmri işlətdikdə artıq 18 dənə "migrations" əmri işlədilmiş olacaqdır. Bu əmrlər, Django-nun "migrations" sistemi tərəfindən yaradılan cədvəllərin və məlumatların verilənlər bazasına tətbiq edildiyini göstərir. Bu əmrlərin işlədilməsi ilə artıq biz terminalda heç bir bildiriş mesajı görməyəcəyik. Bu o deməkdir ki, Django-nun "migrations" sistemi artıq işlədilmiş və verilənlər bazasında lazımi cədvəllər və məlumatlar yaradılmışdır və bu dəfə terminalda "System check identified no issues (0 silenced)." mesajı görsənəcəkdir. Bu mesaj, Django-nun sistem yoxlamasının heç bir problem tapmadığını göstərir. Bu o deməkdir ki, layihəmiz hazırdır və işlək vəziyyətdədir.
#^ 6) Keçən dərs yaratdığımız "model"ləri yeni bir "migration" olaraq verilənlər bazasına tətbiq edək. Bunun üçün aşağıdakı əmri yazırıq.
#* python manage.py makemigrations
#^ Bu əmri işlətdikdə "Migrations for 'myapp':", "myapp/migrations/0001_initial.py", "+ Create model Blog" və "+ Create model Category" kimi mesajlar görsənəcəkdir. Bu mesajlar, Django-nun "migrations" sisteminin yeni bir "migration" yaratdığını və bu "migration"ın "myapp" adlı tətbiq üçün olduğunu göstərir. Həmçinin ana qovluq olan "myproject"in içərisində də "migrations" adlı bir qovluq yaradılacaq və o qovluğun içində "__init__.py" adlı bir fayl və "0001_initial.py" adlı bir fayl yaradılacaqdır. "0001_initial.py" adlı faylın içərisində isə "Blog" və "Category" modellərinin yaradılması üçün lazımi kodlar olacaqdır. Bu kodlar, Django-nun "migrations" sistemi tərəfindən avtomatik olaraq yaradılır və bu kodlar verilənlər bazasında lazımi cədvəllərin yaradılması üçün istifadə olunur. Bu kodları əlavə etdikdən sonra artıq biz terminalda heç bir bildiriş mesajı görməyəcəyik. Bu o deməkdir ki, Django-nun "migrations" sistemi artıq yeni bir "migration" yaratmışdır və bu "migration" hazırdır verilənlər bazasına tətbiq edilməyə.
#^ 7) Daha sonra "DB Browser (SQLite)" proqramını açırıq. Açıqdırsa əgər, ona geri dönürük və hər ehtimal "refesh" düyməsinə klikləyirik ki dəyişiklər qeyd olunmayıbsa qeyd olunsunlar.
#^ 8) "DB Browser (SQLite)" proqramında bayaqkı məlumatların arasında "myapp_blog" və "myapp_category" adlı iki yeni cədvəl görsənəcəkdir. Bu cədvəllər, "Blog" və "Category" modellərinin yaradılması üçün Django-nun "migrations" sistemi tərəfindən yaradılmışdır. 
#^ 9) "myapp_blog" cədvəlində üzərinə gəlib sağ kliklədikdə "Browse Data" seçimini seçirik və bu cədvəldə "id", "title", "image", "description", "is_active" və "is_home" adlı sütunlar görsənəcəkdir. Bu sütunlar, "Blog" modelində yaratdığımız sahələrə uyğun gəlir. Hələki bu cədvəldə heç bir məlumat olmayacaqdır, çünki biz hələki bu modellərə heç bir məlumat əlavə etməmişik.
#^ 10) Sonra "Table: "myapp_blog" yazılan yerə kliklədikdə açılan siyahıdan "myapp_category" cədvəlində üzərinə kliklədikdə bu cədvəldə "id" və "name" adlı sütunlar görsənəcəkdir. Bu sütunlar, "Category" modelində yaratdığımız sahələrə uyğun gəlir. Hələki bu cədvəldə heç bir məlumat olmayacaqdır, çünki biz hələki bu modellərə heç bir məlumat əlavə etməmişik.
#^ 11) "Table: "myapp_category" yazılan yerə kliklədikdə açılan siyahıdan "django_migrations" cədvəlində üzərinə kliklədikdə bu cədvəldə "id", "app", "name", "applied" adlı sütunlar görsənəcəkdir. Bu sütunlar, Django-nun "migrations" sisteminin işlədiyini və verilənlər bazasında tətbiq edilmiş "migration"ların qeyd olunduğunu, həmçinin qeyd olunma zamanını göstərir.


#* Bu dərsimizdə isə biz "migrations" haqqında məlumat əldə etdik. "Migrations"lar, Django-nun verilənlər bazası cədvəllərini və məlumatlarını idarə etmək üçün istifadə olunan bir sistemdir. "Migrations"lar vasitəsilə biz modellərdə etdiyimiz dəyişiklikləri verilənlər bazasına tətbiq edə bilirik. Bu dərsimizdə biz "migrate" və "makemigrations" əmrlərini istifadə edərək "migrations"ları idarə etdik və verilənlər bazasında lazımi cədvəllərin yaradıldığını gördük. Əlavə olaraq "DB Browser (SQLite)" proqramını istifadə edərək verilənlər bazasında yaradılan cədvəlləri və sütunları gördük.


# *******************************


#& 23) Django Queries

#^ 1) Bunları yazmamışdan öncə "base.html"da " <!-- & 9) Öncə yaratdığımız ana qovluq olan "myproject" adlı qovluğun içərisində "templates" adlı bir qovluq yaratmalıyıq. --> " bu hissəyə aid olanı deaktiv edirik. Amma " {% block content %} {% endblock %} " bu hissəni saxlayırıq hələki silmirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 2) Daha sonra "index.html"da " <!--& 12) Bu dəfə ana qovluq olan "myproject" adlı qovluğun içərisində yox bu çölündə "static" adlı bir qovluq yaradaq səhifələrin arxa-fon rəngini dəyişək va ana səhifəyə yəni "index.html"a ordan bir şəkil əlavə edək. --> " və " <!--& 13) Hər bir səhifənin özünə bir "css" faylı əlavə edək. --> " bu hissəyə aid olanı deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 3) Ardınca "myproject" adlı əsas qovluğun içərisində "myapp" adlı qovluğun içərisində olan "templates" adlı bir qovluq var idi. Bu qovluğun içərisində "templates_myapp" adlı bir qovluq var idi. Bu qovluğun içərisində isə "css" adlı bir qovluq var idi. Bu qovluğun içərisində "home.css" adlı bir fayl var. O faylında " /*& 13) Hər bir səhifənin özünə bir "css" faylı əlavə edək. */ " u hissəyə aid olanı deaktiv edirik. Yəni ümumi deaktiv edirik elə. (Bunları keçən dərs deaktiv etmişdik)

#^ 4) "base.html"da " <!--& 15) Bootstrap ile Dizayn verərək səhifəmizi gözəlləşdirək. --> " bu hissəyə aid olan "navbar"ı deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 5) "base.html"da " <!--& 15) Bootstrap ile Dizayn verərək səhifəmizi gözəlləşdirək. --> " bu hissəyə aid olan "list-group"u deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 6) "base.html"da " <!--& 15) Bootstrap ile Dizayn verərək səhifəmizi gözəlləşdirək. --> " bu hissəyə aid olan "card mb-3"lərin hamısın deaktiv edirik. Yalnız bir "card mb-3"ü kopyalayırıq. (Bunları keçən dərs deaktiv etmişdik)

#^ 7) "base.html"da " <!--& 16) Partial Templates ilə işləmək. --> " bu hissəyə aid olan "includ"u deaktiv edirik. Yəni " {% include 'partials/_navbar.html' %} " bu kodu deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 8) "base.html"da "class"ı "container" olana aid hərşeyi deaktiv edirik. Yəni " <div class="container"> "in içində olan hərşeyi deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 9) "base.html"da olan bütün " {% block content %} {% endblock %} " bunları silirik. Yəni "base.html"da " {% block content %} {% endblock %} " bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 10) "base.html"da "  <!--& 16) Partial Templates ilə işləmək. --> " bu hissəyə aid olan "{% include 'templates_myapp/partials/_blog.html' %}" bunların hamısın sildik. Yəni "base.html"da "{% include 'templates_myapp/partials/_blog.html' %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 11) "index.html"da "{% block content %}" və ondan bir qədər aşağıda olan "{% endblock %}" silirik. Yəni "index.html"da "{% block content %}" və "{% endblock %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs silmişdik)

#^ 12) "blog.html"da "{% block content %}" və "{% endblock %}" silirik. Yəni "index.html"da "{% block content %}" və "{% endblock %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs silmişdik)

#^ 13) "blog.html"da "{% block content %} <h1>Blogs Details {{ id }}</h1> {% endblock %}" silirik. Yəni "index.html"da "{% block content %} <h1>Blogs Details {{ id }}</h1> {% endblock %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır.  (Bunları keçən dərs silmişdik)

#^ 14) "index.html" faylının içində <!--& 17) Bu dəfə hər səhifəyə özəl olsun. Yəni biraz daha dinamik hala gətirək. -->" bu hissəyə aid olan "{% include 'templates_myapp/partials/_blog.html' %}" bunların hamısın sildik. Yəni "index.html"da "{% include 'templates_myapp/partials/_blog.html' %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 15) "blog.html" faylının içində <!--& 17) Bu dəfə hər səhifəyə özəl olsun. Yəni biraz daha dinamik hala gətirək. -->" bu hissəyə aid olan "{% include 'templates_myapp/partials/_blog.html' %}" bunların hamısın sildik. Yəni "blog.html"da "{% include 'templates_myapp/partials/_blog.html' %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 16) "views.py" adlı faylın içindəki " #& 8) " bu hissəyə aid olan bütün kodları silirik. Yəni "views.py"da " #& 8) " bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır.

#^ 17) "index.html" faylınını içində "<!--& 18) Page Links -->" bu hissəyə aid olan "{% for i in "xxxx" %} {% include 'templates_myapp/partials/_blog.html' %} {% endfor %}" bu kodu silirik. Yəni "index.html"da "{% for i in "xxxx" %} {% include 'templates_myapp/partials/_blog.html' %} {% endfor %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır.

#^ 18) "blog.html" faylınını içində "<!--& 18) Page Links -->" bu hissəyə aid olan "{% for i in "xxxx" %} {% include 'templates_myapp/partials/_blog.html' %} {% endfor %}" bu kodu silirik. Yəni "blog.html"da "{% for i in "xxxx" %} {% include 'templates_myapp/partials/_blog.html' %} {% endfor %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 19) "_blog.html" faylının içindəki "<!--& 18) Page Links -->" bu hissəyə aid olan bütün kodları silirik. Yəni "_blog.html"da "<!--& 18) Page Links -->" bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır. 

#^ 20) "views.py" adlı faylın içindəki " #& 19) " bu hissəyə aid olan bütün kodları silirik. Yəni "views.py"da " #& 8) " bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır.

#^ 21) "blog-details.html" adlı faylın içindəki " <!--& 17) Bu dəfə hər səhifəyə özəl olsun. Yəni biraz daha dinamik hala gətirək. --> " bu hissəyə aid olan bütün kodları silirik. Yəni "blog-details.html"da " <!--& 17) Bu dəfə hər səhifəyə özəl olsun. Yəni biraz daha dinamik hala gətirək. --> " bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır.

#^ 22) "blog-details.html" adlı faylın içindəki " {% extends "base.html" %} " bunu ən başa aldıq.

#? 1) Terminalda aşağdakı əmrləri yazırıq.

#^ 1) Öncə bizdə əvvəlcədən olan "migrations"ları işlək vəziyyətə gətirək.
#* python manage.py migrate
#^ Bu əmri işlətdikdə "Applying contenttypes.0001_initial... OK" və "Applying auth.0001_initial... OK" və s. kimi mesajlar görsənəcəkdir. Bu mesajlar, Django-nun "migrations" sisteminin işlədiyini və verilənlər bazasında lazımi cədvəllərin yaradıldığını göstərir.
#^ 2) Daha sonra "DB Browser (SQLite)" proqramını açırıq.
#^ 3) "DB Browser (SQLite)" proqramında "Open Database" düyməsinə klikləyirik.
#^ 4) Açılan pəncərədə "myproject" adlı qovluğun içərisində "db.sqlite3" adlı bir fayl var. O faylı seçirik və "Open" düyməsinə klikləyirik.
#^ Belə etdikdə "DB Browser (SQLite)" proqramında "db.sqlite3" adlı verilənlər bazası açılacaqdır və içində çoxlu məlumatlar görsənəcəkdir. Bu məlumatlar, Django-nun "migrations" sistemi tərəfindən yaradılan cədvəllər və məlumatlardır. Bu cədvəllər arasında "auth_user", "auth_group", "auth_permission", "django_content_type" və s. kimi cədvəllər olacaqdır. Bu cədvəllər, Django-nun istifadəçi idarəetmə sistemi, icazə sistemi və digər funksiyalarını təmin etmək üçün istifadə olunur. Bu cədvəllərin içindəki məlumatlar isə Django-nun işləməsi üçün lazımi məlumatlardır. Əvvəl məlumat bazası boş idi, amma "migrate" əmri işlədikdən sonra bu cədvəllər və məlumatlar yaradılmış oldu.
#^ 5) Daha sonra terminala geri dönürük və aşağıdakı əmri yazaraq layihəmizi çalışdırırıq.
#* python manage.py runserver
#^ Bu əmri işlətdikdə artıq 18 dənə "migrations" əmri işlədilmiş olacaqdır. Bu əmrlər, Django-nun "migrations" sistemi tərəfindən yaradılan cədvəllərin və məlumatların verilənlər bazasına tətbiq edildiyini göstərir. Bu əmrlərin işlədilməsi ilə artıq biz terminalda heç bir bildiriş mesajı görməyəcəyik. Bu o deməkdir ki, Django-nun "migrations" sistemi artıq işlədilmiş və verilənlər bazasında lazımi cədvəllər və məlumatlar yaradılmışdır və bu dəfə terminalda "System check identified no issues (0 silenced)." mesajı görsənəcəkdir. Bu mesaj, Django-nun sistem yoxlamasının heç bir problem tapmadığını göstərir. Bu o deməkdir ki, layihəmiz hazırdır və işlək vəziyyətdədir.
#^ 6) Keçən dərs yaratdığımız "model"ləri yeni bir "migration" olaraq verilənlər bazasına tətbiq edək. Bunun üçün aşağıdakı əmri yazırıq.
#* python manage.py makemigrations
#^ Bu əmri işlətdikdə "Migrations for 'myapp':", "myapp/migrations/0001_initial.py", "+ Create model Blog" və "+ Create model Category" kimi mesajlar görsənəcəkdir. Bu mesajlar, Django-nun "migrations" sisteminin yeni bir "migration" yaratdığını və bu "migration"ın "myapp" adlı tətbiq üçün olduğunu göstərir. Həmçinin ana qovluq olan "myproject"in içərisində də "migrations" adlı bir qovluq yaradılacaq və o qovluğun içində "__init__.py" adlı bir fayl və "0001_initial.py" adlı bir fayl yaradılacaqdır. "0001_initial.py" adlı faylın içərisində isə "Blog" və "Category" modellərinin yaradılması üçün lazımi kodlar olacaqdır. Bu kodlar, Django-nun "migrations" sistemi tərəfindən avtomatik olaraq yaradılır və bu kodlar verilənlər bazasında lazımi cədvəllərin yaradılması üçün istifadə olunur. Bu kodları əlavə etdikdən sonra artıq biz terminalda heç bir bildiriş mesajı görməyəcəyik. Bu o deməkdir ki, Django-nun "migrations" sistemi artıq yeni bir "migration" yaratmışdır və bu "migration" hazırdır verilənlər bazasına tətbiq edilməyə.
#^ 7) Daha sonra "DB Browser (SQLite)" proqramını açırıq. Açıqdırsa əgər, ona geri dönürük və hər ehtimal "refesh" düyməsinə klikləyirik ki dəyişiklər qeyd olunmayıbsa qeyd olunsunlar.
#^ 8) "DB Browser (SQLite)" proqramında bayaqkı məlumatların arasında "myapp_blog" və "myapp_category" adlı iki yeni cədvəl görsənəcəkdir. Bu cədvəllər, "Blog" və "Category" modellərinin yaradılması üçün Django-nun "migrations" sistemi tərəfindən yaradılmışdır. 
#^ 9) "myapp_blog" cədvəlində üzərinə gəlib sağ kliklədikdə "Browse Data" seçimini seçirik və bu cədvəldə "id", "title", "image", "description", "is_active" və "is_home" adlı sütunlar görsənəcəkdir. Bu sütunlar, "Blog" modelində yaratdığımız sahələrə uyğun gəlir. Hələki bu cədvəldə heç bir məlumat olmayacaqdır, çünki biz hələki bu modellərə heç bir məlumat əlavə etməmişik.
#^ 10) Sonra "Table: "myapp_blog" yazılan yerə kliklədikdə açılan siyahıdan "myapp_category" cədvəlində üzərinə kliklədikdə bu cədvəldə "id" və "name" adlı sütunlar görsənəcəkdir. Bu sütunlar, "Category" modelində yaratdığımız sahələrə uyğun gəlir. Hələki bu cədvəldə heç bir məlumat olmayacaqdır, çünki biz hələki bu modellərə heç bir məlumat əlavə etməmişik.
#^ 11) "Table: "myapp_category" yazılan yerə kliklədikdə açılan siyahıdan "django_migrations" cədvəlində üzərinə kliklədikdə bu cədvəldə "id", "app", "name", "applied" adlı sütunlar görsənəcəkdir. Bu sütunlar, Django-nun "migrations" sisteminin işlədiyini və verilənlər bazasında tətbiq edilmiş "migration"ların qeyd olunduğunu, həmçinin qeyd olunma zamanını göstərir.


# *******************************


#^ İndi isə yeni bir qeyd əlavə edək.
#^ 1) "shell"ə daxil olmaq üçün terminalda aşağıdakı əmri yazırıq.
#* python manage.py shell
#^ Bu əmri işlətdikdə terminalda ython 3.13.5 (tags/v3.13.5:6cb20a2, Jun 11 2025, 16:15:46) [MSC v.1943 64 bit (AMD64)] on win32 Type "help", "copyright", "credits" or "license" for more information." kimi mesajlar görsənəcəkdir. Bu mesajlar, Python-un interaktiv mühitinə daxil olduğumuzu göstərir. Bu o deməkdir ki, artıq biz Python kodlarını birbaşa terminalda yaza və işlədə bilərik.
#^ 2) "models.py" adlı faylın içindəki "Blog" modelini "import" etmək üçün aşağıdakı kodu yazırıq.
#* from myapp.models import Blog
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "Blog" modelini uğurla əlavə etmişik və artıq bu modeli terminalda istifadə edə bilərik.
#^ 3) Artıq biz "import" etdiyimiz "Blog" modelini istifadə edərək yeni bir qeyd əlavə edə bilərik. Bunun üçün aşağıdakı kodu yazırıq.
#* b1 = Blog(title="Tam Veb Proqramlaşdırma Kursu", image="all.jpeg", description="Çox gözəl bir kurs", is_active=True, is_home=True)
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "b1" adlı bir dəyişən yaratmışıq və bu dəyişən "Blog" modelinin bir nümunəsidir. Bu nümunənin "title" sahəsi "Tam Veb Proqramlaşdırma Kursu", "image" sahəsi "all.jpeg", "description" sahəsi "Çox gözəl bir kurs", "is_active" sahəsi "True" və "is_home" sahəsi "True" olaraq təyin edilmişdir. Hələki bu qeyd verilənlər bazasına əlavə edilməmişdir, çünki biz hələki bu nümunəni yaddaşa yazmamışıq.
#^ 4) Yaddaşa yazmaq üçün aşağıdakı kodu yazırıq.
#* b1.save()  
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "b1" adlı nümunə verilənlər bazasına əlavə edilmişdir. Daha sonra "DB Browser (SQLite)" proqramını açırıq. Açıqdırsa əgər, ona geri dönürük və hər ehtimal "refesh" düyməsinə klikləyirik ki dəyişiklər qeyd olunmayıbsa qeyd olunsunlar.
#^ 5) "myapp_blog" cədvəlində üzərinə gəlib sağ kliklədikdə "Browse Data" seçimini seçirik və bu cədvəldə "id", "title", "image", "description", "is_active" və "is_home" adlı sütunlar görsənəcəkdir və o sütunlar da isə "id"nin altında "1", "title"ın altında "Tam Veb Proqramlaşdırma Kursu", "image"ın altında "all.jpeg", "description"ın altında "Çox gözəl bir kurs", "is_active"ın altında "1" və "is_home"un altında isə "1" yazıldığını görsənəcəkdir. Bu o deməkdir ki, biz uğurla yeni bir qeyd əlavə etmişik və bu qeyd verilənlər bazasında saxlanılmışdır. Bu nümunənin "id" sahəsi avtomatik olaraq 1 olaraq təyin edilmişdir, çünki bu bizim ilk qeydimizdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunənin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğun gəlir.
#^ 6) "import" etdiyimiz "Blog" modelini istifadə edərək ikinci qeyd əlavə edə bilərik. Bunun üçün aşağıdakı kodu yazırıq.
#* b2 = Blog(title="Python kursu", image="python.jpeg", description="Çox gözəl bir kurs", is_active=True, is_home=True)
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "b2" adlı bir dəyişən yaratmışıq və bu dəyişən "Blog" modelinin bir nümunəsidir. Bu nümunənin "title" sahəsi "Python", "image" sahəsi "python.jpeg", "description" sahəsi "Çox gözəl bir kurs", "is_active" sahəsi "True" və "is_home" sahəsi "True" olaraq təyin edilmişdir. Hələki bu qeyd verilənlər bazasına əlavə edilməmişdir, çünki biz hələki bu nümunəni yaddaşa yazmamışıq.
#^ 7) Yaddaşa yazmaq üçün aşağıdakı kodu yazırıq.
#* b2.save()
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "b2" adlı nümunə verilənlər bazasına əlavə edilmişdir. Daha sonra "DB Browser (SQLite)" proqramını açırıq. Açıqdırsa əgər, ona geri dönürük və hər ehtimal "refesh" düyməsinə klikləyirik ki dəyişiklər qeyd olunmayıbsa qeyd olunsunlar.
#^ 8) "myapp_blog" cədvəlində üzərinə gəlib sağ kliklədikdə "Browse Data" seçimini seçirik və bu cədvəldə "id", "title", "image", "description", "is_active" və "is_home" adlı sütunlar görsənəcəkdir və o sütunlar da isə "id"nin altında "2", "title"ın altında "Python kursu", "image"ın altında "python.jpeg", "description"ın altında "Çox gözəl bir kurs", "is_active"ın altında "1" və "is_home"un altında isə "1" yazıldığını görsənəcəkdir. Bu o deməkdir ki, biz uğurla yeni bir qeyd əlavə etmişik və bu qeyd verilənlər bazasında saxlanılmışdır. Bu nümunənin "id" sahəsi avtomatik olaraq 1 olaraq təyin edilmişdir, çünki bu bizim ilk qeydimizdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunənin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğun gəlir.
#^ 9) "import" etdiyimiz "Blog" modelini istifadə edərək üçüncü qeyd əlavə edə bilərik. Bunun üçün aşağıdakı kodu yazırıq.
#* b3 = Blog(title="JavaScript kursu", image="javascript.jpeg", description="Çox gözəl bir kurs", is_active=True, is_home=True)
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "b3" adlı bir dəyişən yaratmışıq və bu dəyişən "Blog" modelinin bir nümunəsidir. Bu nümunənin "title" sahəsi "JavaScript", "image" sahəsi "javascript.jpeg", "description" sahəsi "Çox gözəl bir kurs", "is_active" sahəsi "True" və "is_home" sahəsi "True" olaraq təyin edilmişdir. Hələki bu qeyd verilənlər bazasına əlavə edilməmişdir, çünki biz hələki bu nümunəni yaddaşa yazmamışıq.
#^ 10) Yaddaşa yazmaq üçün aşağıdakı kodu yazırıq.
#* b3.save()
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "b3" adlı nümunə verilənlər bazasına əlavə edilmişdir. Daha sonra "DB Browser (SQLite)" proqramını açırıq. Açıqdırsa əgər, ona geri dönürük və hər ehtimal "refesh" düyməsinə klikləyirik ki dəyişiklər qeyd olunmayıbsa qeyd olunsunlar.
#^ 11) "myapp_blog" cədvəlində üzərinə gəlib sağ kliklədikdə "Browse Data" seçimini seçirik və bu cədvəldə "id", "title", "image", "description", "is_active" və "is_home" adlı sütunlar görsənəcəkdir və o sütunlar da isə "id"nin altında "3", "title"ın altında "JavaScript kursu", "image"ın altında "javascript.jpeg", "description"ın altında "Çox gözəl bir kurs", "is_active"ın altında "1" və "is_home"un altında isə "1" yazıldığını görsənəcəkdir. Bu o deməkdir ki, biz uğurla yeni bir qeyd əlavə etmişik və bu qeyd verilənlər bazasında saxlanılmışdır. Bu nümunənin "id" sahəsi avtomatik olaraq 1 olaraq təyin edilmişdir, çünki bu bizim ilk qeydimizdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunənin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğun gəlir.
#^ 12) Terminalda da bu nümunələrin hamısını görmək üçün aşağıdakı kodu yazırıq.
#* Blog.objects.all()
#^ Belə yazdıqda terminalda "<QuerySet [<Blog: Blog object (1)>, <Blog: Blog object (2)>, <Blog: Blog object (3)>]>" kimi bir mesaj görsənəcəkdir. Bu mesaj, "Blog" modelindəki bütün qeydləri göstərir. Bu o deməkdir ki, biz uğurla üç yeni qeyd əlavə etmişik və bu qeydlər verilənlər bazasında saxlanılmışdır. Bu qeydlərin hər biri "Blog" modelinin bir nümunəsidir və bu nümunələrin "id" sahəsi avtomatik olaraq təyin edilmişdir, çünki bu bizim əlavə etdiyimiz qeydlərdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunələrin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğun gəlir.
#^ 13) Gələn məlumatlar bir parametr içində saxlaya bilərik. Onun üçün aşağıdakı kodu yazırıq.
#* bloglar = Blog.objects.all()
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "bloglar" adlı bir dəyişən yaratmışıq və bu dəyişən "Blog" modelindəki bütün qeydləri saxlayır. Bu o deməkdir ki, biz uğurla üç yeni qeyd əlavə etmişik və bu qeydlər verilənlər bazasında saxlanılmışdır. Bu qeydlərin hər biri "Blog" modelinin bir nümunəsidir və bu nümunələrin "id" sahəsi avtomatik olaraq təyin edilmişdir, çünki bu bizim əlavə etdiyimiz qeydlərdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunələrin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğun gəlir.
#^ 14) "bloglar" adlı dəyişənin içindəki məlumatları görmək üçün aşağıdakı kodu yazırıq.
#* bloglar
#^ Bu kodu yazdıqda terminalda "<QuerySet [<Blog: Blog object (1)>, <Blog: Blog object (2)>, <Blog: Blog object (3)>]>" kimi bir mesaj görsənəcəkdir. Bu mesaj, "bloglar" adlı dəyişənin içindəki məlumatları göstərir. Bu o deməkdir ki, "bloglar" adlı dəyişən "Blog" modelindəki bütün qeydləri saxlayır və bu qeydlərin hər biri Blog modelinin bir nümunəsidir (instance). Bu nümunələrin id sahəsi (field) avtomatik olaraq təyin edilmişdir, çünki bunlar bizim əlavə etdiyimiz qeydlərdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunələrin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğundur.
#^ 15) "bloglar" adlı dəyişənin içindəki istədiyimiz bir məlumatı görə bilərik. Məsələn, "bloglar" adlı dəyişənin içindəki ilk qeydin "title" sahəsini görmək üçün aşağıdakı kodu yazırıq.
#* bloglar[0].title
#^ Belə yazdıqda terminalda "'Tam Veb Proqramlaşdırma Kursu'" kimi bir mesaj görsənəcəkdir. Bu mesaj, "bloglar" adlı dəyişənin içindəki ilk qeydin "title" sahəsini göstərir. Bu o deməkdir ki, "bloglar" adlı dəyişən "Blog" modelindeki bütün qeydləri saxlayır və bu qeydlərin hər biri "Blog" modelinin bir nümunəsidir (instance). Bu nümunələrin id sahəsi (field) avtomatik olaraq təyin edilmişdir, çünkü bunlar bizim əlavə etdiyimiz qeydlərdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunələrin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğundur. Bu nümunənin "title" sahəsi isə "Tam Veb Proqramlaşdırma Kursu" olaraq təyin edilmişdir.
#^ 16) Bu məlumatları biz dəyişə bilərik. Məsələn, "bloglar" adlı dəyişənin içindəki ilk qeydin "title" sahəsini "Tam Veb Proqramlaşdırma Kursu" yerinə "Tam Veb Proqramlaşdırma Kursu - Təlimi" olaraq dəyişmək üçün aşağıdakı kodu yazırıq.
#* b1.title = "Tam Veb Proqramlaşdırma Kursu - Təlimi"
#^ Belə yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "bloglar" adlı dəyişənin içindəki ilk qeydin "title" sahəsi "Tam Veb Proqramlaşdırma Kursu - Təlimi" olaraq dəyişdirilmişdir. Bu o deməkdir ki, "bloglar" adlı dəyişən "Blog" modelindeki bütün qeydləri saxlayır və bu qeydlərin hər biri "Blog" modelinin bir nümunəsidir (instance). Bu nümunələrin id sahəsi (field) avtomatik olaraq təyin edilmişdir, çünkü bunlar bizim əlavə etdiyimiz qeydlərdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunələrin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğundur. Bu nümunənin "title" sahəsi isə "Tam Veb Proqramlaşdırma Kursu - Təlimi" olaraq dəyişdirilmişdir.
#^ 17) Bu dəyişiklikləri yaddaşa yazmaq üçün aşağıdakı kodu yazırıq.
#* b1.save()
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "bloglar" adlı dəyişənin içindəki ilk qeydin "title" sahəsi "Tam Veb Proqramlaşdırma Kursu - Təlimi" olaraq dəyişdirilmişdir.
#^ 18) Daha sonra yenidən gələn məlumatları həmin parametr içində saxlayaq. Bunun üçün aşağıdakı kodu yazırıq.
#* bloglar = Blog.objects.all()
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "bloglar" adlı bir dəyişən yaratmışıq və bu dəyişən "Blog" modelindəki bütün qeydləri saxlayır. Bu o deməkdir ki, biz uğurla üç yeni qeyd əlavə etmişik və bu qeydlər verilənlər bazasında saxlanılmışdır. Bu qeydlərin hər biri "Blog" modelinin bir nümunəsidir ve bu nümunələrin "id" sahəsi avtomatik olaraq təyin edilmişdir, çünki bu bizim əlavə etdiyimiz qeydlərdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunələrin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğun gəlir. Əlavə olaraq, "bloglar" adlı dəyişənin içindəki ilk qeydin "title" sahəsi "Tam Veb Proqramlaşdırma Kursu - Təlimi" olaraq dəyişdirilmişdir.
#^ 19) "bloglar" adlı dəyişənin içindəki dəyişdiyimiz hissəni görək. Bunun üçün aşağıdakı kodu yazırıq.
#* bloglar[0].title
#^ Belə yazdıqda terminalda "'Tam Veb Proqramlaşdırma Kursu - Təlimi'" kimi bir mesaj görsənəcəkdir. Bu mesaj, "bloglar" adlı dəyişənin içindəki ilk qeydin "title" sahəsini göstərir. Bu o deməkdir ki, "bloglar" adlı dəyişən "Blog" modelindəki bütün qeydləri saxlayır və bu qeydlərin hər biri "Blog" modelinin bir nümunəsidir (instance). Bu nümunələrin id sahəsi (field) avtomatik olaraq təyin edilmişdir, çünkü bunlar bizim əlavə etdiyimiz qeydlərdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunələrin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğundur. Bu nümunənin "title" sahəsi isə "Tam Veb Proqramlaşdırma Kursu - Təlimi" olaraq dəyişdirilmişdir.
#^ 20) Biz həmçinin tək bir qeyd ala bilərik. Həmçinin alacağımız tək qeydin istədiyimiz bir sahəsinə görə ala bilərik. Məsələn, "id"si 1 olan "title" sahəsini almaq üçün aşağıdakı kodu yazırıq.
#* Blog.objects.get(id=1).title
#^ Belə yazdıqda terminalda "'Tam Veb Proqramlaşdırma Kursu - Təlimi'" kimi bir mesaj görsənəcəkdir. Bu mesaj, "id"si 1 olan qeydin "title" sahəsini göstərir. Bu o deməkdir ki, biz "Blog" modelindəki "id" sahəsi 1 olan qeydi almışıq və bu qeydin "title" sahəsi "Tam Veb Proqramlaşdırma Kursu - Təlimi" olaraq təyin edilmişdir. Bu o deməkdir ki, biz tək bir qeyd ala bilirik və bu qeydin istədiyimiz bir sahəsinə görə ala bilirik. Bu nümunənin "id" sahəsi 1 olaraq təyin edilmişdir, çünki bu bizim əlavə etdiyimiz ilk qeyddir ve Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunənin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğundur.

#* Bunları yazaraq biz "Blog" modelindəki qeydləri əlavə edə, dəyişdirə və ala bilərik. Bu əmrlər, Django-nun "ORM" (Object-Relational Mapping) sisteminin işlədiyini və bizə verilənlər bazası ilə əlaqə qurmaq üçün sadə və intuitiv bir yol təqdim etdiyini göstərir. Bu əmrləri istifadə edərək biz verilənlər bazasında istədiyimiz məlumatları əlavə edə, dəyişdirə və ala bilərik və bu məlumatları layihəmizin digər hissələrində istifadə edə bilərik.


# *******************************


#& 24) Qeyd Siyahılama

#^ 1) Bunları yazmamışdan öncə "base.html"da " <!-- & 9) Öncə yaratdığımız ana qovluq olan "myproject" adlı qovluğun içərisində "templates" adlı bir qovluq yaratmalıyıq. --> " bu hissəyə aid olanı deaktiv edirik. Amma " {% block content %} {% endblock %} " bu hissəni saxlayırıq hələki silmirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 2) Daha sonra "index.html"da " <!--& 12) Bu dəfə ana qovluq olan "myproject" adlı qovluğun içərisində yox bu çölündə "static" adlı bir qovluq yaradaq səhifələrin arxa-fon rəngini dəyişək va ana səhifəyə yəni "index.html"a ordan bir şəkil əlavə edək. --> " və " <!--& 13) Hər bir səhifənin özünə bir "css" faylı əlavə edək. --> " bu hissəyə aid olanı deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 3) Ardınca "myproject" adlı əsas qovluğun içərisində "myapp" adlı qovluğun içərisində olan "templates" adlı bir qovluq var idi. Bu qovluğun içərisində "templates_myapp" adlı bir qovluq var idi. Bu qovluğun içərisində isə "css" adlı bir qovluq var idi. Bu qovluğun içərisində "home.css" adlı bir fayl var. O faylında " /*& 13) Hər bir səhifənin özünə bir "css" faylı əlavə edək. */ " u hissəyə aid olanı deaktiv edirik. Yəni ümumi deaktiv edirik elə. (Bunları keçən dərs deaktiv etmişdik)

#^ 4) "base.html"da " <!--& 15) Bootstrap ile Dizayn verərək səhifəmizi gözəlləşdirək. --> " bu hissəyə aid olan "navbar"ı deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 5) "base.html"da " <!--& 15) Bootstrap ile Dizayn verərək səhifəmizi gözəlləşdirək. --> " bu hissəyə aid olan "list-group"u deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 6) "base.html"da " <!--& 15) Bootstrap ile Dizayn verərək səhifəmizi gözəlləşdirək. --> " bu hissəyə aid olan "card mb-3"lərin hamısın deaktiv edirik. Yalnız bir "card mb-3"ü kopyalayırıq. (Bunları keçən dərs deaktiv etmişdik)

#^ 7) "base.html"da " <!--& 16) Partial Templates ilə işləmək. --> " bu hissəyə aid olan "includ"u deaktiv edirik. Yəni " {% include 'partials/_navbar.html' %} " bu kodu deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 8) "base.html"da "class"ı "container" olana aid hərşeyi deaktiv edirik. Yəni " <div class="container"> "in içində olan hərşeyi deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 9) "base.html"da olan bütün " {% block content %} {% endblock %} " bunları silirik. Yəni "base.html"da " {% block content %} {% endblock %} " bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 10) "base.html"da "  <!--& 16) Partial Templates ilə işləmək. --> " bu hissəyə aid olan "{% include 'templates_myapp/partials/_blog.html' %}" bunların hamısın sildik. Yəni "base.html"da "{% include 'templates_myapp/partials/_blog.html' %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 11) "index.html"da "{% block content %}" və ondan bir qədər aşağıda olan "{% endblock %}" silirik. Yəni "index.html"da "{% block content %}" və "{% endblock %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs silmişdik)

#^ 12) "blog.html"da "{% block content %}" və "{% endblock %}" silirik. Yəni "index.html"da "{% block content %}" və "{% endblock %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs silmişdik)

#^ 13) "blog.html"da "{% block content %} <h1>Blogs Details {{ id }}</h1> {% endblock %}" silirik. Yəni "index.html"da "{% block content %} <h1>Blogs Details {{ id }}</h1> {% endblock %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır.  (Bunları keçən dərs silmişdik)

#^ 14) "index.html" faylının içində <!--& 17) Bu dəfə hər səhifəyə özəl olsun. Yəni biraz daha dinamik hala gətirək. -->" bu hissəyə aid olan "{% include 'templates_myapp/partials/_blog.html' %}" bunların hamısın sildik. Yəni "index.html"da "{% include 'templates_myapp/partials/_blog.html' %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 15) "blog.html" faylının içində <!--& 17) Bu dəfə hər səhifəyə özəl olsun. Yəni biraz daha dinamik hala gətirək. -->" bu hissəyə aid olan "{% include 'templates_myapp/partials/_blog.html' %}" bunların hamısın sildik. Yəni "blog.html"da "{% include 'templates_myapp/partials/_blog.html' %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 16) "views.py" adlı faylın içindəki " #& 8) " bu hissəyə aid olan bütün kodları silirik. Yəni "views.py"da " #& 8) " bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır.

#^ 17) "index.html" faylınını içində "<!--& 18) Page Links -->" bu hissəyə aid olan "{% for i in "xxxx" %} {% include 'templates_myapp/partials/_blog.html' %} {% endfor %}" bu kodu silirik. Yəni "index.html"da "{% for i in "xxxx" %} {% include 'templates_myapp/partials/_blog.html' %} {% endfor %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır.

#^ 18) "blog.html" faylınını içində "<!--& 18) Page Links -->" bu hissəyə aid olan "{% for i in "xxxx" %} {% include 'templates_myapp/partials/_blog.html' %} {% endfor %}" bu kodu silirik. Yəni "blog.html"da "{% for i in "xxxx" %} {% include 'templates_myapp/partials/_blog.html' %} {% endfor %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 19) "_blog.html" faylının içindəki "<!--& 18) Page Links -->" bu hissəyə aid olan bütün kodları silirik. Yəni "_blog.html"da "<!--& 18) Page Links -->" bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır. 

#^ 20) "views.py" adlı faylın içindəki " #& 19) " bu hissəyə aid olan bütün kodları silirik. Yəni "views.py"da " #& 8) " bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır.

#^ 21) "blog-details.html" adlı faylın içindəki " <!--& 17) Bu dəfə hər səhifəyə özəl olsun. Yəni biraz daha dinamik hala gətirək. --> " bu hissəyə aid olan bütün kodları silirik. Yəni "blog-details.html"da " <!--& 17) Bu dəfə hər səhifəyə özəl olsun. Yəni biraz daha dinamik hala gətirək. --> " bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır.

#^ 22) "blog-details.html" adlı faylın içindəki " {% extends "base.html" %} " bunu ən başa aldıq.

#^ 23) "views.py" adlı faylın içindəki " #& 20) " bu hissəyə aid olan bütün kodları silirik. Yəni "views.py"da " #& 20) " bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır.

#^ 24) "_blog.html" faylının içindəki "<!--& 19) Dinamik Məlumatla Çalışma. -->" bu hissəyə aid olan bütün kodları deaktiv edirik. Yəni "_blog.html"da "<!--& 19) Dinamik Məlumatla Çalışma. -->" bu hissəyə aid olan bütün kodları deaktiv edirik. 

#^ 25) "blog-details.html" faylının içindəki "Blog Detalının Göstərilməsi." bu hissəyə aid olan bütün kodları silirik. Yəni "_blog.html"da "Blog Detalının Göstərilməsi." bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır.


#? 1) Terminalda aşağdakı əmrləri yazırıq.

#^ 1) Öncə bizdə əvvəlcədən olan "migrations"ları işlək vəziyyətə gətirək.
#* python manage.py migrate
#^ Bu əmri işlətdikdə "Applying contenttypes.0001_initial... OK" və "Applying auth.0001_initial... OK" və s. kimi mesajlar görsənəcəkdir. Bu mesajlar, Django-nun "migrations" sisteminin işlədiyini və verilənlər bazasında lazımi cədvəllərin yaradıldığını göstərir.
#^ 2) Daha sonra "DB Browser (SQLite)" proqramını açırıq.
#^ 3) "DB Browser (SQLite)" proqramında "Open Database" düyməsinə klikləyirik.
#^ 4) Açılan pəncərədə "myproject" adlı qovluğun içərisində "db.sqlite3" adlı bir fayl var. O faylı seçirik və "Open" düyməsinə klikləyirik.
#^ Belə etdikdə "DB Browser (SQLite)" proqramında "db.sqlite3" adlı verilənlər bazası açılacaqdır və içində çoxlu məlumatlar görsənəcəkdir. Bu məlumatlar, Django-nun "migrations" sistemi tərəfindən yaradılan cədvəllər və məlumatlardır. Bu cədvəllər arasında "auth_user", "auth_group", "auth_permission", "django_content_type" və s. kimi cədvəllər olacaqdır. Bu cədvəllər, Django-nun istifadəçi idarəetmə sistemi, icazə sistemi və digər funksiyalarını təmin etmək üçün istifadə olunur. Bu cədvəllərin içindəki məlumatlar isə Django-nun işləməsi üçün lazımi məlumatlardır. Əvvəl məlumat bazası boş idi, amma "migrate" əmri işlədikdən sonra bu cədvəllər və məlumatlar yaradılmış oldu.
#^ 5) Daha sonra terminala geri dönürük və aşağıdakı əmri yazaraq layihəmizi çalışdırırıq.
#* python manage.py runserver
#^ Bu əmri işlətdikdə artıq 18 dənə "migrations" əmri işlədilmiş olacaqdır. Bu əmrlər, Django-nun "migrations" sistemi tərəfindən yaradılan cədvəllərin və məlumatların verilənlər bazasına tətbiq edildiyini göstərir. Bu əmrlərin işlədilməsi ilə artıq biz terminalda heç bir bildiriş mesajı görməyəcəyik. Bu o deməkdir ki, Django-nun "migrations" sistemi artıq işlədilmiş və verilənlər bazasında lazımi cədvəllər və məlumatlar yaradılmışdır və bu dəfə terminalda "System check identified no issues (0 silenced)." mesajı görsənəcəkdir. Bu mesaj, Django-nun sistem yoxlamasının heç bir problem tapmadığını göstərir. Bu o deməkdir ki, layihəmiz hazırdır və işlək vəziyyətdədir.
#^ 6) Keçən dərs yaratdığımız "model"ləri yeni bir "migration" olaraq verilənlər bazasına tətbiq edək. Bunun üçün aşağıdakı əmri yazırıq.
#* python manage.py makemigrations
#^ Bu əmri işlətdikdə "Migrations for 'myapp':", "myapp/migrations/0001_initial.py", "+ Create model Blog" və "+ Create model Category" kimi mesajlar görsənəcəkdir. Bu mesajlar, Django-nun "migrations" sisteminin yeni bir "migration" yaratdığını və bu "migration"ın "myapp" adlı tətbiq üçün olduğunu göstərir. Həmçinin ana qovluq olan "myproject"in içərisində də "migrations" adlı bir qovluq yaradılacaq və o qovluğun içində "__init__.py" adlı bir fayl və "0001_initial.py" adlı bir fayl yaradılacaqdır. "0001_initial.py" adlı faylın içərisində isə "Blog" və "Category" modellərinin yaradılması üçün lazımi kodlar olacaqdır. Bu kodlar, Django-nun "migrations" sistemi tərəfindən avtomatik olaraq yaradılır və bu kodlar verilənlər bazasında lazımi cədvəllərin yaradılması üçün istifadə olunur. Bu kodları əlavə etdikdən sonra artıq biz terminalda heç bir bildiriş mesajı görməyəcəyik. Bu o deməkdir ki, Django-nun "migrations" sistemi artıq yeni bir "migration" yaratmışdır və bu "migration" hazırdır verilənlər bazasına tətbiq edilməyə.
#^ 7) Daha sonra "DB Browser (SQLite)" proqramını açırıq. Açıqdırsa əgər, ona geri dönürük və hər ehtimal "refesh" düyməsinə klikləyirik ki dəyişiklər qeyd olunmayıbsa qeyd olunsunlar.
#^ 8) "DB Browser (SQLite)" proqramında bayaqkı məlumatların arasında "myapp_blog" və "myapp_category" adlı iki yeni cədvəl görsənəcəkdir. Bu cədvəllər, "Blog" və "Category" modellərinin yaradılması üçün Django-nun "migrations" sistemi tərəfindən yaradılmışdır. 
#^ 9) "myapp_blog" cədvəlində üzərinə gəlib sağ kliklədikdə "Browse Data" seçimini seçirik və bu cədvəldə "id", "title", "image", "description", "is_active" və "is_home" adlı sütunlar görsənəcəkdir. Bu sütunlar, "Blog" modelində yaratdığımız sahələrə uyğun gəlir. Hələki bu cədvəldə heç bir məlumat olmayacaqdır, çünki biz hələki bu modellərə heç bir məlumat əlavə etməmişik.
#^ 10) Sonra "Table: "myapp_blog" yazılan yerə kliklədikdə açılan siyahıdan "myapp_category" cədvəlində üzərinə kliklədikdə bu cədvəldə "id" və "name" adlı sütunlar görsənəcəkdir. Bu sütunlar, "Category" modelində yaratdığımız sahələrə uyğun gəlir. Hələki bu cədvəldə heç bir məlumat olmayacaqdır, çünki biz hələki bu modellərə heç bir məlumat əlavə etməmişik.
#^ 11) "Table: "myapp_category" yazılan yerə kliklədikdə açılan siyahıdan "django_migrations" cədvəlində üzərinə kliklədikdə bu cədvəldə "id", "app", "name", "applied" adlı sütunlar görsənəcəkdir. Bu sütunlar, Django-nun "migrations" sisteminin işlədiyini və verilənlər bazasında tətbiq edilmiş "migration"ların qeyd olunduğunu, həmçinin qeyd olunma zamanını göstərir.


# *******************************


#^ İndi isə yeni bir qeyd əlavə edək.
#^ 1) "shell"ə daxil olmaq üçün terminalda aşağıdakı əmri yazırıq.
#* python manage.py shell
#^ Bu əmri işlətdikdə terminalda ython 3.13.5 (tags/v3.13.5:6cb20a2, Jun 11 2025, 16:15:46) [MSC v.1943 64 bit (AMD64)] on win32 Type "help", "copyright", "credits" or "license" for more information." kimi mesajlar görsənəcəkdir. Bu mesajlar, Python-un interaktiv mühitinə daxil olduğumuzu göstərir. Bu o deməkdir ki, artıq biz Python kodlarını birbaşa terminalda yaza və işlədə bilərik.
#^ 2) "models.py" adlı faylın içindəki "Blog" modelini "import" etmək üçün aşağıdakı kodu yazırıq.
#* from myapp.models import Blog
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "Blog" modelini uğurla əlavə etmişik və artıq bu modeli terminalda istifadə edə bilərik.
#^ 3) Artıq biz "import" etdiyimiz "Blog" modelini istifadə edərək yeni bir qeyd əlavə edə bilərik. Bunun üçün aşağıdakı kodu yazırıq.
#* b1 = Blog(title="Tam Veb Proqramlaşdırma Kursu", image="all.jpeg", description="Çox gözəl bir kurs", is_active=True, is_home=True)
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "b1" adlı bir dəyişən yaratmışıq və bu dəyişən "Blog" modelinin bir nümunəsidir. Bu nümunənin "title" sahəsi "Tam Veb Proqramlaşdırma Kursu", "image" sahəsi "all.jpeg", "description" sahəsi "Çox gözəl bir kurs", "is_active" sahəsi "True" və "is_home" sahəsi "True" olaraq təyin edilmişdir. Hələki bu qeyd verilənlər bazasına əlavə edilməmişdir, çünki biz hələki bu nümunəni yaddaşa yazmamışıq.
#^ 4) Yaddaşa yazmaq üçün aşağıdakı kodu yazırıq.
#* b1.save()  
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "b1" adlı nümunə verilənlər bazasına əlavə edilmişdir. Daha sonra "DB Browser (SQLite)" proqramını açırıq. Açıqdırsa əgər, ona geri dönürük və hər ehtimal "refesh" düyməsinə klikləyirik ki dəyişiklər qeyd olunmayıbsa qeyd olunsunlar.
#^ 5) "myapp_blog" cədvəlində üzərinə gəlib sağ kliklədikdə "Browse Data" seçimini seçirik və bu cədvəldə "id", "title", "image", "description", "is_active" və "is_home" adlı sütunlar görsənəcəkdir və o sütunlar da isə "id"nin altında "1", "title"ın altında "Tam Veb Proqramlaşdırma Kursu", "image"ın altında "all.jpeg", "description"ın altında "Çox gözəl bir kurs", "is_active"ın altında "1" və "is_home"un altında isə "1" yazıldığını görsənəcəkdir. Bu o deməkdir ki, biz uğurla yeni bir qeyd əlavə etmişik və bu qeyd verilənlər bazasında saxlanılmışdır. Bu nümunənin "id" sahəsi avtomatik olaraq 1 olaraq təyin edilmişdir, çünki bu bizim ilk qeydimizdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunənin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğun gəlir.
#^ 6) "import" etdiyimiz "Blog" modelini istifadə edərək ikinci qeyd əlavə edə bilərik. Bunun üçün aşağıdakı kodu yazırıq.
#* b2 = Blog(title="Python kursu", image="python.jpeg", description="Çox gözəl bir kurs", is_active=True, is_home=True)
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "b2" adlı bir dəyişən yaratmışıq və bu dəyişən "Blog" modelinin bir nümunəsidir. Bu nümunənin "title" sahəsi "Python", "image" sahəsi "python.jpeg", "description" sahəsi "Çox gözəl bir kurs", "is_active" sahəsi "True" və "is_home" sahəsi "True" olaraq təyin edilmişdir. Hələki bu qeyd verilənlər bazasına əlavə edilməmişdir, çünki biz hələki bu nümunəni yaddaşa yazmamışıq.
#^ 7) Yaddaşa yazmaq üçün aşağıdakı kodu yazırıq.
#* b2.save()
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "b2" adlı nümunə verilənlər bazasına əlavə edilmişdir. Daha sonra "DB Browser (SQLite)" proqramını açırıq. Açıqdırsa əgər, ona geri dönürük və hər ehtimal "refesh" düyməsinə klikləyirik ki dəyişiklər qeyd olunmayıbsa qeyd olunsunlar.
#^ 8) "myapp_blog" cədvəlində üzərinə gəlib sağ kliklədikdə "Browse Data" seçimini seçirik və bu cədvəldə "id", "title", "image", "description", "is_active" və "is_home" adlı sütunlar görsənəcəkdir və o sütunlar da isə "id"nin altında "2", "title"ın altında "Python kursu", "image"ın altında "python.jpeg", "description"ın altında "Çox gözəl bir kurs", "is_active"ın altında "1" və "is_home"un altında isə "1" yazıldığını görsənəcəkdir. Bu o deməkdir ki, biz uğurla yeni bir qeyd əlavə etmişik və bu qeyd verilənlər bazasında saxlanılmışdır. Bu nümunənin "id" sahəsi avtomatik olaraq 1 olaraq təyin edilmişdir, çünki bu bizim ilk qeydimizdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunənin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğun gəlir.
#^ 9) "import" etdiyimiz "Blog" modelini istifadə edərək üçüncü qeyd əlavə edə bilərik. Bunun üçün aşağıdakı kodu yazırıq.
#* b3 = Blog(title="JavaScript kursu", image="javascript.jpeg", description="Çox gözəl bir kurs", is_active=True, is_home=True)
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "b3" adlı bir dəyişən yaratmışıq və bu dəyişən "Blog" modelinin bir nümunəsidir. Bu nümunənin "title" sahəsi "JavaScript", "image" sahəsi "javascript.jpeg", "description" sahəsi "Çox gözəl bir kurs", "is_active" sahəsi "True" və "is_home" sahəsi "True" olaraq təyin edilmişdir. Hələki bu qeyd verilənlər bazasına əlavə edilməmişdir, çünki biz hələki bu nümunəni yaddaşa yazmamışıq.
#^ 10) Yaddaşa yazmaq üçün aşağıdakı kodu yazırıq.
#* b3.save()
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "b3" adlı nümunə verilənlər bazasına əlavə edilmişdir. Daha sonra "DB Browser (SQLite)" proqramını açırıq. Açıqdırsa əgər, ona geri dönürük və hər ehtimal "refesh" düyməsinə klikləyirik ki dəyişiklər qeyd olunmayıbsa qeyd olunsunlar.
#^ 11) "myapp_blog" cədvəlində üzərinə gəlib sağ kliklədikdə "Browse Data" seçimini seçirik və bu cədvəldə "id", "title", "image", "description", "is_active" və "is_home" adlı sütunlar görsənəcəkdir və o sütunlar da isə "id"nin altında "3", "title"ın altında "JavaScript kursu", "image"ın altında "javascript.jpeg", "description"ın altında "Çox gözəl bir kurs", "is_active"ın altında "1" və "is_home"un altında isə "1" yazıldığını görsənəcəkdir. Bu o deməkdir ki, biz uğurla yeni bir qeyd əlavə etmişik və bu qeyd verilənlər bazasında saxlanılmışdır. Bu nümunənin "id" sahəsi avtomatik olaraq 1 olaraq təyin edilmişdir, çünki bu bizim ilk qeydimizdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunənin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğun gəlir.
#^ 12) Terminalda da bu nümunələrin hamısını görmək üçün aşağıdakı kodu yazırıq.
#* Blog.objects.all()
#^ Belə yazdıqda terminalda "<QuerySet [<Blog: Blog object (1)>, <Blog: Blog object (2)>, <Blog: Blog object (3)>]>" kimi bir mesaj görsənəcəkdir. Bu mesaj, "Blog" modelindəki bütün qeydləri göstərir. Bu o deməkdir ki, biz uğurla üç yeni qeyd əlavə etmişik və bu qeydlər verilənlər bazasında saxlanılmışdır. Bu qeydlərin hər biri "Blog" modelinin bir nümunəsidir və bu nümunələrin "id" sahəsi avtomatik olaraq təyin edilmişdir, çünki bu bizim əlavə etdiyimiz qeydlərdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunələrin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğun gəlir.
#^ 13) Gələn məlumatlar bir parametr içində saxlaya bilərik. Onun üçün aşağıdakı kodu yazırıq.
#* bloglar = Blog.objects.all()
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "bloglar" adlı bir dəyişən yaratmışıq və bu dəyişən "Blog" modelindəki bütün qeydləri saxlayır. Bu o deməkdir ki, biz uğurla üç yeni qeyd əlavə etmişik və bu qeydlər verilənlər bazasında saxlanılmışdır. Bu qeydlərin hər biri "Blog" modelinin bir nümunəsidir və bu nümunələrin "id" sahəsi avtomatik olaraq təyin edilmişdir, çünki bu bizim əlavə etdiyimiz qeydlərdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunələrin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğun gəlir.
#^ 14) "bloglar" adlı dəyişənin içindəki məlumatları görmək üçün aşağıdakı kodu yazırıq.
#* bloglar
#^ Bu kodu yazdıqda terminalda "<QuerySet [<Blog: Blog object (1)>, <Blog: Blog object (2)>, <Blog: Blog object (3)>]>" kimi bir mesaj görsənəcəkdir. Bu mesaj, "bloglar" adlı dəyişənin içindəki məlumatları göstərir. Bu o deməkdir ki, "bloglar" adlı dəyişən "Blog" modelindəki bütün qeydləri saxlayır və bu qeydlərin hər biri Blog modelinin bir nümunəsidir (instance). Bu nümunələrin id sahəsi (field) avtomatik olaraq təyin edilmişdir, çünki bunlar bizim əlavə etdiyimiz qeydlərdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunələrin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğundur.
#^ 15) "bloglar" adlı dəyişənin içindəki istədiyimiz bir məlumatı görə bilərik. Məsələn, "bloglar" adlı dəyişənin içindəki ilk qeydin "title" sahəsini görmək üçün aşağıdakı kodu yazırıq.
#* bloglar[0].title
#^ Belə yazdıqda terminalda "'Tam Veb Proqramlaşdırma Kursu'" kimi bir mesaj görsənəcəkdir. Bu mesaj, "bloglar" adlı dəyişənin içindəki ilk qeydin "title" sahəsini göstərir. Bu o deməkdir ki, "bloglar" adlı dəyişən "Blog" modelindeki bütün qeydləri saxlayır və bu qeydlərin hər biri "Blog" modelinin bir nümunəsidir (instance). Bu nümunələrin id sahəsi (field) avtomatik olaraq təyin edilmişdir, çünkü bunlar bizim əlavə etdiyimiz qeydlərdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunələrin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğundur. Bu nümunənin "title" sahəsi isə "Tam Veb Proqramlaşdırma Kursu" olaraq təyin edilmişdir.
#^ 16) Bu məlumatları biz dəyişə bilərik. Məsələn, "bloglar" adlı dəyişənin içindəki ilk qeydin "title" sahəsini "Tam Veb Proqramlaşdırma Kursu" yerinə "Tam Veb Proqramlaşdırma Kursu - Təlimi" olaraq dəyişmək üçün aşağıdakı kodu yazırıq.
#* b1.title = "Tam Veb Proqramlaşdırma Kursu - Təlimi"
#^ Belə yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "bloglar" adlı dəyişənin içindəki ilk qeydin "title" sahəsi "Tam Veb Proqramlaşdırma Kursu - Təlimi" olaraq dəyişdirilmişdir. Bu o deməkdir ki, "bloglar" adlı dəyişən "Blog" modelindeki bütün qeydləri saxlayır və bu qeydlərin hər biri "Blog" modelinin bir nümunəsidir (instance). Bu nümunələrin id sahəsi (field) avtomatik olaraq təyin edilmişdir, çünkü bunlar bizim əlavə etdiyimiz qeydlərdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunələrin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğundur. Bu nümunənin "title" sahəsi isə "Tam Veb Proqramlaşdırma Kursu - Təlimi" olaraq dəyişdirilmişdir.
#^ 17) Bu dəyişiklikləri yaddaşa yazmaq üçün aşağıdakı kodu yazırıq.
#* b1.save()
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "bloglar" adlı dəyişənin içindəki ilk qeydin "title" sahəsi "Tam Veb Proqramlaşdırma Kursu - Təlimi" olaraq dəyişdirilmişdir.
#^ 18) Daha sonra yenidən gələn məlumatları həmin parametr içində saxlayaq. Bunun üçün aşağıdakı kodu yazırıq.
#* bloglar = Blog.objects.all()
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "bloglar" adlı bir dəyişən yaratmışıq və bu dəyişən "Blog" modelindəki bütün qeydləri saxlayır. Bu o deməkdir ki, biz uğurla üç yeni qeyd əlavə etmişik və bu qeydlər verilənlər bazasında saxlanılmışdır. Bu qeydlərin hər biri "Blog" modelinin bir nümunəsidir ve bu nümunələrin "id" sahəsi avtomatik olaraq təyin edilmişdir, çünki bu bizim əlavə etdiyimiz qeydlərdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunələrin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğun gəlir. Əlavə olaraq, "bloglar" adlı dəyişənin içindəki ilk qeydin "title" sahəsi "Tam Veb Proqramlaşdırma Kursu - Təlimi" olaraq dəyişdirilmişdir.
#^ 19) "bloglar" adlı dəyişənin içindəki dəyişdiyimiz hissəni görək. Bunun üçün aşağıdakı kodu yazırıq.
#* bloglar[0].title
#^ Belə yazdıqda terminalda "'Tam Veb Proqramlaşdırma Kursu - Təlimi'" kimi bir mesaj görsənəcəkdir. Bu mesaj, "bloglar" adlı dəyişənin içindəki ilk qeydin "title" sahəsini göstərir. Bu o deməkdir ki, "bloglar" adlı dəyişən "Blog" modelindəki bütün qeydləri saxlayır və bu qeydlərin hər biri "Blog" modelinin bir nümunəsidir (instance). Bu nümunələrin id sahəsi (field) avtomatik olaraq təyin edilmişdir, çünkü bunlar bizim əlavə etdiyimiz qeydlərdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunələrin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğundur. Bu nümunənin "title" sahəsi isə "Tam Veb Proqramlaşdırma Kursu - Təlimi" olaraq dəyişdirilmişdir.
#^ 20) Biz həmçinin tək bir qeyd ala bilərik. Həmçinin alacağımız tək qeydin istədiyimiz bir sahəsinə görə ala bilərik. Məsələn, "id"si 1 olan "title" sahəsini almaq üçün aşağıdakı kodu yazırıq.
#* Blog.objects.get(id=1).title
#^ Belə yazdıqda terminalda "'Tam Veb Proqramlaşdırma Kursu - Təlimi'" kimi bir mesaj görsənəcəkdir. Bu mesaj, "id"si 1 olan qeydin "title" sahəsini göstərir. Bu o deməkdir ki, biz "Blog" modelindəki "id" sahəsi 1 olan qeydi almışıq və bu qeydin "title" sahəsi "Tam Veb Proqramlaşdırma Kursu - Təlimi" olaraq təyin edilmişdir. Bu o deməkdir ki, biz tək bir qeyd ala bilirik və bu qeydin istədiyimiz bir sahəsinə görə ala bilirik. Bu nümunənin "id" sahəsi 1 olaraq təyin edilmişdir, çünki bu bizim əlavə etdiyimiz ilk qeyddir ve Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunənin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğundur.


# *******************************

#^ 1) Öncə "shell" modundan çıxırıq. Bunun üçün aşağıdakı kodu yazırıq.
#* quit() 
#^ Bu kodu yazdıqda biz artıq "shell" modundan çıxmış olacağıq və terminala geri dönəcəyik. Bu o deməkdir ki, artıq biz Python kodlarını birbaşa terminalda yaza və işlədə bilməyəcəyik, çünki biz artıq Python-un interaktiv mühitindən çıxmışıq. Bu o deməkdir ki, biz artıq terminalda normal əmrləri yazaraq layihəmizi idarə edə biləcəyik.


#? 2) Sonra "views.py" adlı faylın içində aşağıdakı kodları yazırıq.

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

#? 1) " from django.http.response import HttpResponse " - Burda neylədik? Bu kod, Django-nun "HTTP" cavablarını (HTTP responses) idarə etmək üçün istifadə olunan "HttpResponse" sinifini import edir. "HttpResponse" sinifi, bir "HTTP" cavabı yaratmaq və göndərmək üçün istifadə olunur. Bu sinifi import edərək, Django tətbiqinizdə "HTTP" cavabları yaratmaq və göndərmək üçün bu sinifi istifadə edə bilərsiniz. Yəni, bu kodu əlavə etdikdən sonra Django tətbiqinizdə "HTTP" cavabları yaratmaq və göndərmək üçün "HttpResponse" sinifini istifadə edə biləcəksiniz.

#? 2) " from django.shortcuts import render " - Burda neylədik? Bu kod, Django-nun şablonları (templates) "render" etmək üçün istifadə olunan "render" funksiyasını import edir. "render" funksiyası, bir "HTTP" cavabı yaratmaq və göndərmək üçün istifadə olunur və çox vaxt bir şablonu (template) "render" etmək üçün istifadə edilir. Bu funksiyanı import edərək, Django tətbiqinizdə şablonları "render" etmək və "HTTP" cavabları (responses) yaratmaq üçün ondan istifadə edə bilərsiniz. Yəni, bu kodu əlavə etdikdən sonra Django tətbiqinizdə şablonları "render" etmək və "HTTP" cavabları formalaşdırmaq üçün "render" funksiyasından istifadə edə biləcəksiniz.

#? 3) " from myapp.models import Blog " - Burda neylədik? Bu kod, "myapp" adlı Django tətbiqinizin "models.py" adlı faylında yaradılmış olan "Blog" modelini import edir. "Blog" modeli, Django-nun "models" sistemində yaradılmış bir sinifdir və bu sinif, verilənlər bazasında bir cədvəl (table) kimi təmsil olunur. Bu modeli import edərək, Django tətbiqinizdə "Blog" modelini istifadə edə bilərsiniz. Yəni, bu kodu əlavə etdikdən sonra Django tətbiqinizdə "Blog" modelini istifadə edərək verilənlər bazasından məlumatları əldə edə və ya yeni məlumatlar əlavə edə biləcəksiniz.

#? 4) " data = { " - Burda neylədik? Bu kod, Python dilində bir dəyişən (variable) olan "data" adlı bir lüğət (dictionary) yaradır. Bu lüğət, "blogs" adlı bir açar (key) və ona aid olan bir siyahı (list) dəyəri (value) ehtiva edir. Bu siyahı, hər biri bir blogu təmsil edən bir neçə lüğətdən ibarətdir. Hər blog lüğəti, "id", "title", "image", "is_active", "is_home" və "description" kimi açarlara və onlara aid olan dəyərlərə malikdir. Yəni, bu kodu əlavə etdikdən sonra "data" adlı bir dəyişən yaranacaq və bu dəyişən içərisində bloglara aid məlumatları saxlayan bir lüğət olacaqdır.

#? 5) " {"id": 1, "title": "Tam Veb Proqramlaşdırma Kursu", "image": "images/all.jpeg", "is_active": True, "is_home": False,"description": "Çox gözəl bir kurs"}," - Burda neylədik? Bu kod, Python dilində bir lüğət (dictionary) yaradır. Bu lüğət, bir blogu təmsil edir və aşağıdakı açar-dəyər cütlərini ehtiva edir: "id": 1 - Bu açar, blogun unikal identifikatorunu (ID) təyin edir və dəyəri 1-dir. "title": "Tam Veb Proqramlaşdırma Kursu" - Bu açar, blogun başlığını (title) təyin edir və dəyəri "Tam Veb Proqramlaşdırma Kursu"dur. "image": "images/all.jpeg" - Bu açar, bloga aid olan şəkil yolunu (image path) təyin edir və dəyəri "images/all.jpeg"dir. "is_active": True - Bu açar, blogun aktiv olub olmadığını təyin edir və dəyəri True (doğru) olaraq təyin edilmişdir. "is_home": False - Bu açar, blogun ana səhifədə (home page) göstərilib göstərilməyəcəyini təyin edir və dəyəri False (yanlış) olaraq təyin edilmişdir. "description": "Çox gözəl bir kurs" - Bu açar, blog haqqında bir təsvir (description) təyin edir və dəyəri "Çox gözəl bir kurs"dur. Yəni, bu kodu əlavə etdikdən sonra bir blogu təmsil edən bir lüğət yaranacaq və bu lüğət içərisində blogun ID-si, başlığı, şəkil yolu, aktivlik vəziyyəti, ana səhifədə göstərilmə vəziyyəti və təsviri kimi məlumatlar saxlanacaqdır.

#? 6) " {"id": 2, "title": "Python kursu", "image": "images/python.jpeg", "is_active": True, "is_home": True, "description": "Çox gözəl bir kurs"}," - Burda neylədik? Bu kod, Python dilində bir lüğət (dictionary) yaradır. Bu lüğət, bir blogu təmsil edir və aşağıdakı açar-dəyər cütlərini ehtiva edir: "id": 2 - Bu açar, blogun unikal identifikatorunu (ID) təyin edir və dəyəri 1-dir. "title": "Python kursu" - Bu açar, blogun başlığını (title) təyin edir və dəyəri "Python kursu"dur. "image": "iimages/python.jpeg" - Bu açar, bloga aid olan şəkil yolunu (image path) təyin edir və dəyəri "images/python.jpeg"dir. "is_active": True - Bu açar, blogun aktiv olub olmadığını təyin edir və dəyəri True (doğru) olaraq təyin edilmişdir. "is_home": True - Bu açar, blogun ana səhifədə (home page) göstərilib göstərilməyəcəyini təyin edir və dəyəri True (doğru) olaraq təyin edilmişdir. "description": "Çox gözəl bir kurs" - Bu açar, blog haqqında bir təsvir (description) təyin edir və dəyəri "Çox gözəl bir kurs"dur. Yəni, bu kodu əlavə etdikdən sonra bir blogu təmsil edən bir lüğət yaranacaq və bu lüğət içərisində blogun ID-si, başlığı, şəkil yolu, aktivlik vəziyyəti, ana səhifədə göstərilmə vəziyyəti və təsviri kimi məlumatlar saxlanacaqdır.

#? 7) " {"id": 3, "title": "JavaScript kursu", "image": "images/javascript.jpeg", "is_active": False, "is_home": True,"description": "Çox gözəl bir kurs"} - Burda neylədik? Bu kod, Python dilində bir lüğət (dictionary) yaradır. Bu lüğət, bir blogu təmsil edir və aşağıdakı açar-dəyər cütlərini ehtiva edir: "id": 3 - Bu açar, blogun unikal identifikatorunu (ID) təyin edir və dəyəri 1-dir. "title": "JavaScript Kursu" - Bu açar, blogun başlığını (title) təyin edir və dəyəri "JavaScript Kursu"dur. "image": "images/javascript.jpeg" - Bu açar, bloga aid olan şəkil yolunu (image path) təyin edir və dəyəri "images/javascript.jpeg"dir. "is_active": False - Bu açar, blogun aktiv olub olmadığını təyin edir və dəyəri False (yanlış) olaraq təyin edilmişdir. "is_home": True - Bu açar, blogun ana səhifədə (home page) göstərilib göstərilməyəcəyini təyin edir və dəyəri True (doğru) olaraq təyin edilmişdir. "description": "Çox gözəl bir kurs" - Bu açar, blog haqqında bir təsvir (description) təyin edir və dəyəri "Çox gözəl bir kurs"dur. Yəni, bu kodu əlavə etdikdən sonra bir blogu təmsil edən bir lüğət yaranacaq və bu lüğət içərisində blogun ID-si, başlığı, şəkil yolu, aktivlik vəziyyəti, ana səhifədə göstərilmə vəziyyəti və təsviri kimi məlumatlar saxlanacaqdır.

#? 8) " ] " - Burda neylədik? Bu kod, Python dilində bir siyahının (list) sonunu təyin edir. Bu siyahı, "blogs" adlı bir açara aid olan dəyərdir və bu siyahının içərisində bir neçə lüğət (dictionary) var. Hər lüğət bir blogu təmsil edir və blogun ID-si, başlığı, şəkil yolu, aktivlik vəziyyəti, ana səhifədə göstərilmə vəziyyəti və təsviri kimi məlumatları ehtiva edir. Yəni, bu kodu əlavə etdikdən sonra "blogs" adlı açara aid olan siyahının sonu təyin edilmiş olacaqdır.

#? 9) " } " - Burda neylədik? Bu kod, Python dilində bir lüğətin (dictionary) sonunu təyin edir. Bu lüğət, "data" adlı bir dəyişənə təyin edilmişdir və bu lüğətin içərisində "blogs" adlı bir açar və ona aid olan bir siyahı dəyəri var. Bu siyahı, hər biri bir blogu təmsil edən bir neçə lüğətdən ibarətdir. Hər blog lüğəti, "id", "title", "image", "is_active", "is_home" və "description" kimi açarlara və onlara aid olan dəyərlərə malikdir. Yəni, bu kodu əlavə etdikdən sonra "data" adlı bir dəyişən yaranacaq və bu dəyişən içərisində bloglara aid məlumatları saxlayan bir lüğət olacaqdır.

#? 10) " def index(request): " - Burda neylədik? Bu kod, Python dilində bir funksiya (function) tanımlar. Bu funksiya, Django tətbiqinizdə bir görünüm (view) funksiyası olaraq istifadə ediləcəkdir. "def" açar sözü, bir funksiyanı təyin etmək (yaratmaq) üçün istifadə olunur. index isə bu funksiyanın adıdır və çox vaxt ana səhifə və ya başlanğıc səhifəsi üçün istifadə edilir. (request) hissəsi isə bu funksiyanın bir parametr qəbul etdiyini göstərir və bu parametr Django-nun HTTP sorğusunu (request) təmsil edir. Yəni, bu kodu əlavə etdikdən sonra index adlı bir funksiya təyin olunmuş olacaq və bu funksiya Django tətbiqinizdə bir view (görünüş) funksiyası kimi istifadə ediləcəkdir.

#? 11) " context = {"blogs": Blog.objects.filter(is_active=True, is_home=True)} " - Burda neylədik? Bu kod, Python dilində bir dəyişən (variable) olan "context" adlı bir lüğət (dictionary) yaradır. Bu lüğət, "blogs" adlı bir açar (key) və ona aid olan bir dəyər (value) ehtiva edir. Bu dəyər, "Blog" modelindəki qeydləri süzgəcdən keçirərək əldə edilir. "Blog.objects.filter(is_active=True, is_home=True)" kodu, "Blog" modelindəki qeydləri süzgəcdən keçirir və yalnız "is_active" sahəsi True (doğru) və "is_home" sahəsi True (doğru) olan qeydləri seçər. Bu o deməkdir ki, "context" adlı lüğətin içərisində "blogs" adlı açara aid olan dəyər, "Blog" modelindəki yalnız aktiv və ana səhifədə göstərilməli olan qeydləri ehtiva edən bir queryset olacaqdır. Yəni, bu kodu əlavə etdikdən sonra "context" adlı bir dəyişən yaranacaq və bu dəyişən içərisində yalnız aktiv və ana səhifədə göstərilməli olan bloglara aid məlumatları saxlayan bir lüğət olacaqdır.

#? 12) " return render(request, "templates_myapp/index.html", context) " - Burda neylədik? Bu kod, Django-nun "render" funksiyasını istifadə edərək bir HTTP cavabı (response) yaratır və göndərir. "render" funksiyası üç parametr qəbul edir: request - Bu parametr, Django-nun HTTP sorğusunu (request) təmsil edir. "templates_myapp/index.html" - Bu parametr, "render" ediləcək şablonun (template) yolunu göstərir. Bu nümunədə, "templates_myapp" adlı bir qovluğun içərisindəki "index.html" adlı bir şablon "render" ediləcəkdir. context - Bu parametr, "render" ediləcək şablona göndəriləcək məlumatları ehtiva edən bir lüğətdir (dictionary). Bu nümunədə, "context" adlı bir dəyişən içərisində "index" məlumatlarını saxlayan bir lüğət var və bu lüğət "render" ediləcək şablona göndəriləcəkdir. Yəni, bu kodu əlavə etdikdən sonra "index" funksiyası çağırıldığında, "templates_myapp/index.html" adlı şablon "render" ediləcək və bu şablona "context" adlı lüğətdəki "index" məlumatları göndəriləcəkdir. Nəticə olaraq, istifadəçiyə bu məlumatlarla doldurulmuş bir veb səhifəsi göstəriləcəkdir.

#? 13) " def blogs(request): " - Burda neylədik? Bu kod, Python dilində bir funksiya (function) tanımlar. Bu funksiya, Django tətbiqinizdə bir görünüm (view) funksiyası olaraq istifadə ediləcəkdir. "def" açar sözü, bir funksiyanı təyin etmək (yaratmaq) üçün istifadə olunur. blogs isə bu funksiyanın adıdır və çox vaxt ana səhifə və ya başlanğıc səhifəsi üçün istifadə edilir. (request) hissəsi isə bu funksiyanın bir parametr qəbul etdiyini göstərir və bu parametr Django-nun HTTP sorğusunu (request) təmsil edir. Yəni, bu kodu əlavə etdikdən sonra blogs adlı bir funksiya təyin olunmuş olacaq və bu funksiya Django tətbiqinizdə bir view (görünüş) funksiyası kimi istifadə ediləcəkdir.

#? 14) " context = {"blogs": Blog.objects.filter(is_active=True)} " - Burda neylədik? Bu kod, Python dilində bir dəyişən (variable) olan "context" adlı bir lüğət (dictionary) yaradır. Bu lüğət, "blogs" adlı bir açar (key) və ona aid olan bir dəyər (value) ehtiva edir. Bu dəyər, "Blog" modelinin "objects" menecerindən istifadə edilərək əldə edilmiş bir queryset-dir. "filter(is_active=True)" metodu, "Blog" modelindəki qeydləri filtreləyir və yalnız "is_active" sahəsi True olan qeydləri qaytarır. Yəni, bu kodu əlavə etdikdən sonra "context" adlı bir dəyişən yaranacaq və bu dəyişən içərisində "blogs" adlı açara aid olan dəyər, "Blog" modelindəki yalnız aktiv olan qeydləri saxlayan bir queryset olacaqdır.\
    
#? 15) " return render(request, "templates_myapp/blog.html", context) " - Burda neylədik? Bu kod, Django-nun "render" funksiyasını istifadə edərək bir HTTP cavabı (response) yaratır və göndərir. "render" funksiyası üç parametr qəbul edir: request - Bu parametr, Django-nun HTTP sorğusunu (request) təmsil edir. "templates_myapp/blog.html" - Bu parametr, "render" ediləcək şablonun (template) yolunu göstərir. Bu nümunədə, "templates_myapp" adlı bir qovluğun içərisindəki "blog.html" adlı bir şablon "render" ediləcəkdir. context - Bu parametr, "render" ediləcək şablona göndəriləcək məlumatları ehtiva edən bir lüğətdir (dictionary). Bu nümunədə, "context" adlı bir dəyişən içərisində "blog" məlumatlarını saxlayan bir lüğət var və bu lüğət "render" ediləcək şablona göndəriləcəkdir. Yəni, bu kodu əlavə etdikdən sonra "blog" funksiyası çağırıldığında, "templates_myapp/blog.html" adlı şablon "render" ediləcək və bu şablona "context" adlı lüğətdəki "blog" məlumatları göndəriləcəkdir. Nəticə olaraq, istifadəçiyə bu məlumatlarla doldurulmuş bir veb səhifəsi göstəriləcəkdir.

#? 16) " def blog_details(request, id): " - Burda neylədik? Bu kod, Python dilində bir funksiya (function) tanımlar. Bu funksiya, Django tətbiqinizdə bir görünüm (view) funksiyası olaraq istifadə ediləcəkdir. "def" açar sözü, bir funksiyanı təyin etmək (yaratmaq) üçün istifadə olunur. blog_details isə bu funksiyanın adıdır və çox vaxt bir blogun detalları səhifəsi üçün istifadə edilir. (request) hissəsi isə bu funksiyanın bir parametr qəbul etdiyini göstərir və bu parametr Django-nun HTTP sorğusunu (request) təmsil edir. id hissəsi isə bu funksiyanın ikinci bir parametr qəbul etdiyini göstərir və bu parametr URL-dəki dinamik bir hissəni təmsil edir. Yəni, bu kodu əlavə etdikdən sonra blog_details adlı bir funksiya təyin olunmuş olacaq və bu funksiya Django tətbiqinizdə bir view (görünüş) funksiyası kimi istifadə ediləcəkdir. Bu funksiya, URL-dəki dinamik id hissəsini qəbul edəcək və bu id-yə uyğun olan blogun detalları səhifəsini "render" edəcəkdir.

#? 17) " blog = Blog.objects.get(id=id) " - Burda neylədik? Bu kod, Django-nun ORM (Object-Relational Mapping) sistemini istifadə edərək "Blog" modelindəki bir qeydi əldə edir. "Blog.objects.get(id=id)" kodu, "Blog" modelindəki qeydləri süzgəcdən keçirir və yalnız "id" sahəsi parametr olaraq verilən id-yə bərabər olan qeydi qaytarır. Bu o deməkdir ki, bu kodu əlavə etdikdən sonra "blog" adlı bir dəyişən yaranacaq və bu dəyişən içərisində "Blog" modelindəki id sahəsi parametr olaraq verilən id-yə bərabər olan qeyd saxlanacaqdır. Yəni, bu kodu əlavə etdikdən sonra "blog" adlı bir dəyişən yaranacaq və bu dəyişən içərisində id sahəsi parametr olaraq verilən id-yə bərabər olan blogun məlumatları saxlanacaqdır.

#? 18) " return render(request, "templates_myapp/blog-details.html", { "blog": blog })" - Burda neylədik? Bu kod, Django-nun "render" funksiyasını istifadə edərək bir HTTP cavabı (response) yaratır və göndərir. "render" funksiyası üç parametr qəbul edir: request - Bu parametr, Django-nun HTTP sorğusunu (request) təmsil edir. "templates_myapp/blog-details.html" - Bu parametr, "render" ediləcək şablonun (template) yolunu göstərir. Bu nümunədə, "templates_myapp" adlı bir qovluğun içərisindəki "blog-details.html" adlı bir şablon "render" ediləcəkdir. { "blog": blog } - Bu parametr, "render" ediləcək şablona göndəriləcək məlumatları ehtiva edən bir lüğətdir (dictionary). Bu nümunədə, bir lüğət yaradılır və bu lüğətdə "blog" adlı açara aid olan dəyər, əvvəlki kodda əldə edilmiş olan "blog" adlı dəyişəndir. Yəni, bu kodu əlavə etdikdən sonra "blog_details" funksiyası çağırıldığında, "templates_myapp/blog-details.html" adlı şablon "render" ediləcək və bu şablona { "blog": blog } adlı lüğətdəki məlumatlar göndəriləcəkdir. Nəticə olaraq, istifadəçiyə bu məlumatlarla doldurulmuş bir veb səhifəsi göstəriləcəkdir.

#! "views.py" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 3) "_blog.html" adlı faylın içərisində aşağıdakı kodları yazırıq.

# {% load static %}

# <div class="card mb-3">
#     <div class="row">
#         <div class="col-md-3">
#             <img src="/static/images/{{ blog.image }}" alt="{{ blog.title }}" class="img-fluid">
#         </div>
#         <div class="col-md-9">
#             <div class="card-body">
#                 <a href="{% url 'blog details' blog.id %}">
#                 {{ blog.title }}
#                 </a>
#                 <p class="card-text">{{ blog.description }}</p>
#             </div>
#         </div>
#     </div>
# </div>

#? 1) " {% load static %} " - Burda neylədik? Bu kod, Django-nun statik fayllarını (static files) idarə etmək üçün istifadə olunan "static" adlı bir template tag kitabxanasını yükləyir. Bu, şablonunuzda statik faylları (məsələn, CSS, JavaScript, şəkillər) istifadə etmək üçün lazım olan bir addımdır.

#? 2) " <div class="card mb-3"> " - Burda neylədik? Bu kod, HTML-də bir kart (card) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card mb-3"" hissəsi isə bu bölmənin "bootstrap"un "card" sinifinə və "mb-3" sinfinə aid olduğunu göstərir. card sinfi bir kart komponenti yaratmaq üçün istifadə olunur və daxilindəki elementləri xüsusi bir stil (üslub) ilə göstərir. "mb-3" sinfi isə bu blokun (bölmənin) alt hissəsinə 3 vahidlik boşluq (margin-bottom) əlavə edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə xüsusi stilə malik bir kart görünəcək və bu kartın altında 3 vahidlik boşluq buraxılacaqdır.

#? 3) " <div class="row"> " - Burda neylədik? Bu kod, HTML-də bir sıra (row) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="row"" hissəsi isə bu bölmənin "bootstrap"un "row" sinifinə aid olduğunu göstərir. "row" sinifi, içərisindəki sütunların (columns) düzgün hizalanmasını təmin edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki sütunlar düzgün hizalanmış olacaqdır.

#? 4) " <div class="col-md-3"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-3"" hissəsi isə bu bölmənin "bootstrap"un "col-md-3" sinifinə aid olduğunu göstərir. "col-md-3" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 3 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 3 sütun olacaq şəkildə hizalanacaqdır.

#? 5) " <img src="/static/images/{{ blog.image }}" alt="{{ blog.title }}" class="img-fluid"> " - Burda neylədik? Bu kod, HTML-də bir şəkil (image) elementi yaratmaq üçün istifadə olunur. "img" teqi bir şəkil elementi yaratmaq üçün istifadə edilir. src atributu, görüntülənmək istənilən şəklin yolu qeyd olunur və burada /static/images/{{ blog.image }} ifadəsindən istifadə edilərək, Django-nun statik fayl idarəetmə sistemi vasitəsilə şəklin ünvanı (yolu) göstərilmişdir. alt atributu şəkil yüklənmədikdə və ya tapılmadıqda göstəriləcək alternativ mətni təyin edir və burada {{ blog.title }} ifadəsindən istifadə olunaraq şəklin başlığı alternativ mətn kimi qeyd edilmişdir. class="img-fluid" isə bu şəklin Bootstrap-ın "img-fluid" klassına aid olduğunu göstərir; bu klass şəklin eninin yerləşdiyi konteynerin eninə görə avtomatik tənzimlənməsini təmin edir. Yəni, bu kodu əlavə etdikdən sonra veb səhifənizdə {{ blog.image }} dəyişənindəki şəkil göstəriləcək, bu şəkil {{ blog.title }} dəyişənindəki başlıqla alternativ mətn kimi təyin olunacaq və şəkil yerləşdiyi konteynerin ölçüsünə görə avtomatik adaptiv (responsive) olacaqdır.

#? 5) " </div> " - Burda neylədik? "class"ı "col-md-3" olan "div" elementini bağladıq.

#? 6) " <div class="col-md-9"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-9"" hissəsi isə bu bölmənin "bootstrap"un "col-md-9" sinifinə aid olduğunu göstərir. "col-md-9" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 9 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 9 sütun olacaq şəkildə hizalanacaqdır.

#? 7) " <div class="card-body"> " - Burda neylədik? Bu kod, HTML-də bir kartın (card) içərisindəki məzmunu (content) yerləşdirmək üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card-body"" hissəsi isə bu bölmənin "bootstrap"un "card-body" sinifinə aid olduğunu göstərir. "card-body" sinifi, bir kartın içərisindəki məzmunu xüsusi bir stil (üslub) ilə göstərir və kartın əsas hissəsini təşkil edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdəki bu bölmə kartın içərisindəki məzmunu xüsusi bir stil ilə göstərəcəkdir.

#? 8) " <a href="{% url 'blog details' blog.id %}">{{ blog.title }}</a> " - Burda neylədik? Bu kod, HTML-də bir keçid (link) elementi yaratmaq üçün istifadə olunur. <a> teqi bir keçid yaratmaq üçün istifadə edilir. href atributu, keçidin hara yönləndiriləcəyini göstərir və burada Django-nun url şablon teqindən (template tag) istifadə edilərək 'blog details' adlı bir URL patterninə "blog.id" dəyişənini göndərir. {{ blog.title }} hissəsi isə keçidin görünən mətnini təyin edir və burada "blog.title" dəyişənindəki başlıq göstərilir. Yəni, bu kodu əlavə etdikdən sonra veb səhifənizdə "blog.title" dəyişənindəki başlığı göstərən bir keçid olacaq və bu keçid klikləndiyində "blog details" adlı URL patternine "blog.id" dəyişəni göndərilərək yönləndirmə ediləcəkdir.

#? 9) " <p class="card-text">{{ blog.description }}</p> " - Burda neylədik? Bu kod, HTML-də bir paragraf (paragraph) elementi  yaratmaq üçün istifadə olunur. "<p>"" teqi bir paraqraf yaratmaq üçün istifadə edilir. "class="card-text""" hissəsi isə bu paraqrafın Bootstrap-ın "card-text" klasına aid olduğunu göstərir, bu da paraqrafa kart daxilindəki mətn üçün xüsusi bir stil tətbiq edir. "{{ blog.description }}" hissəsi isə paraqrafın görünən mətnini təyin edir və burada "blog.description" dəyişənindəki açıqlama (təsvir) göstərilir. Yəni, bu kodu əlavə etdikdən sonra veb səhifənizdə "blog.description" dəyişənindəki açıqlamanı göstərən bir paraqraf olacaq və bu paraqraf "card-text" klasına aid olduğu üçün kart daxilindəki mətnə xüsusi bir stil tətbiq ediləcəkdir.

#? 10) " </div> " - Burda neylədik? "class"ı "card-body" olan "div" elementini bağladıq.

#? 11) " </div> " - Burda neylədik? "class"ı "col-md-9" olan "div" elementini bağladıq.

#? 12) " </div> " - Burda neylədik? "class"ı "row" olan "div" elementini bağladıq.

#? 13) " </div> " - Burda neylədik? "class"ı "card mb-3" olan "div" elementini bağladıq.

#! "_blog.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 4) "blog-details.html" adlı faylın içərisində aşağıdakı kodları yazırıq.

# {% block content %}

# <div class="container mt-3">
#     <div class="row">
#         <div class="col-3">

#             {% include 'partials/_categories.html' %}

#         </div>

#         <div class="col-9">

#         <div class="card mb-3">
#             <div class="row">
#                 <div class="col-md-3">
#                     <img src="/static/images/{{ blog.image }}" class="img-fluid rounded-start" alt="{{ blog.title }}">
#                 </div>
#                 <div class="col-md-9">
#                     <div class="card-body">
#                         <h5 class="card-title">
#                             {{ blog.title }}
#                         </h5>
#                         <p class="card-text">{{ blog.description }}</p>
#                     </div>
#                 </div>
#             </div>
#         </div>
#         </div>
#     </div>
# </div>

# {% endblock %}

#? 1) " {% block content %} " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir blokun (block) başlanğıcını göstərir. "content" adlı bir blok yaratırıq. Bu blok, alt şablonlarda doldurulacaq və fərqli məzmunlar göstərəcəkdir. Yəni bu kodu əlavə etdikdən sonra "index.html" adlı şablonda "content" adlı bir blokun başlanğıcını göstərmiş oluruq.

#? 2) " <div class="container mt-3"> " - Burda neylədik? Bu kod, HTML-də bir konteyner (container) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="container mt-3"" hissəsi isə bu bölmənin "bootstrap"un "container" sinifinə ve "mt-3" sinifinə aid olduğunu göstərir. "container" sinifi, içərisindəki məzmunu mərkəzləşdirir və genişliyini müəyyən bir maksimuma qədər məhdudlaşdırır. "mt-3" sinifi isə bu bölmənin üstündə 3 vahid boşluq (margin-top) əlavə edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki məzmun mərkəzləşdirilmiş və genişliyi müəyyən bir maksimuma qədər məhdudlaşdırılmış olacaqdır və bu bölmənin üstündə 3 vahid boşluq olacaqdır.

#? 3) " <div class="row"> " - Burda neylədik? Bu kod, HTML-də bir sıra (row) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="row"" hissəsi isə bu bölmənin "bootstrap"un "row" sinifinə aid olduğunu göstərir. "row" sinifi, içərisindəki sütunların (columns) düzgün hizalanmasını təmin edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki sütunlar düzgün hizalanmış olacaqdır.

#? 4) " <div class="col-3"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-3"" hissəsi isə bu bölmənin "bootstrap"un "col-3" sinifinə aid olduğunu göstərir. "col-3" sinifi, bu sütunun genişliyinin 12 sütunlu bir ızgarada (grid) 3 sütun genişliyində olduğunu göstərir. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə, 12 sütunlu bir ızgarada 3 sütun genişliyində olacaqdır.

#? 5) " {% include 'partials/_categories.html' %} " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir şablonu daxil etmək (include) üçün istifadə olunur. "{% include 'partials/_categories.html' %}" hissəsi, "partials" adlı qovluğun içərisindəki "_categories.html" adlı şablonu cari şablona daxil edər. Yəni bu kodu əlavə etdikdən sonra "base.html" adlı şablonda "partials/_categories.html" adlı şablonun içərisindəki kodlar işlənəcək və nəticədə "base.html" adlı şablonda "partials/_categories.html" adlı şablonun içərisindəki kodlar görünəcəkdir.

#? 6) " </div> " - Burda neylədik? "class"ı "col-3" olan "div" elementini bağladıq.

#? 7) " <div class="col-9"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-9"" hissəsi isə bu bölmənin "bootstrap"un "col-9" sinifinə aid olduğunu göstərir. "col-9" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sisteminde 9 sütun genişliyində olduğunu göstərir. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə genişliyi 9 sütun olacaqdır.

#? 8) " <div class="card mb-3"> " - Burda neylədik? Bu kod, HTML-də bir kart (card) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card mb-3"" hissəsi isə bu bölmənin "bootstrap"un "card" sinifinə və "mb-3" sinfinə aid olduğunu göstərir. card sinfi bir kart komponenti yaratmaq üçün istifadə olunur və daxilindəki elementləri xüsusi bir stil (üslub) ilə göstərir. "mb-3" sinfi isə bu blokun (bölmənin) alt hissəsinə 3 vahidlik boşluq (margin-bottom) əlavə edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə xüsusi stilə malik bir kart görünəcək və bu kartın altında 3 vahidlik boşluq buraxılacaqdır.

#? 9) " <div class="row"> " - Burda neylədik? Bu kod, HTML-də bir sıra (row) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="row"" hissəsi isə bu bölmənin "bootstrap"un "row" sinifinə aid olduğunu göstərir. "row" sinifi, içərisindəki sütunların (columns) düzgün hizalanmasını təmin edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki sütunlar düzgün hizalanmış olacaqdır.

#? 10) " <div class="col-md-3"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-3"" hissəsi isə bu bölmənin "bootstrap"un "col-md-3" sinifinə aid olduğunu göstərir. "col-md-3" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 3 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 3 sütun olacaq şəkildə hizalanacaqdır.

#? 11) " <img src="/static/images/{{ blog.image }}" class="img-fluid rounded-start" alt="{{ blog.title }}"> " - Burda neylədik? Bu kod, HTML-də bir şəkil (image) elementi yaratmaq üçün istifadə olunur. <img> teqi bir şəkil elementi yaratmaq üçün istifadə edilir. src atributu nümayiş etdirilmək istənilən şəklin yolunu qeyd edir və burada /static/images/{{ blog.image }} ifadəsindən istifadə edilərək, Django-nun statik fayl idarəetmə sistemi vasitəsilə şəklin ünvanı (yolu) göstərilmişdir. class="img-fluid rounded-start" isə bu şəklin Bootstrap-ın "img-fluid" və "rounded-start" klasslarına aid olduğunu göstərir; "img-fluid" klassı şəklin eninin yerləşdiyi konteynerin eninə görə avtomatik tənzimlənməsini təmin edərkən, "rounded-start" klassı isə şəklin sol tərəfinin yuvarlaqlaşdırılmış kənarlarla görünməsini təmin edir. alt atributu şəkil yüklənmədikdə və ya tapılmadıqda göstəriləcək alternativ mətni təyin edir və burada {{ blog.title }} ifadəsindən istifadə olunaraq şəklin başlığı alternativ mətn kimi qeyd edilmişdir. Yəni, bu kodu əlavə etdikdən sonra veb səhifənizdə {{ blog.image }} dəyişənindəki şəkil göstəriləcək, bu şəkil {{ blog.title }} dəyişənindəki başlıqla alternativ mətn kimi təyin olunacaq, şəkil yerləşdiyi konteynerin ölçüsünə görə avtomatik adaptiv (responsive) olacaq və sol tərəfi yuvarlaqlaşdırılmış kənarlarla görünəcəkdir.

#? 12) " </div> " - Burda neylədik? "class"ı "col-md-3" olan "div" elementini bağladıq.

#? 13) " <div class="col-md-9"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-9"" hissəsi isə bu bölmənin "bootstrap"un "col-md-9" sinifinə aid olduğunu göstərir. "col-md-9" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 9 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 9 sütun olacaq şəkildə hizalanacaqdır.

#? 14) " <div class="card-body"> " - Burda neylədik? Bu kod, HTML-də bir kartın (card) içərisindəki məzmunu (content) yerləşdirmək üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card-body"" hissəsi isə bu bölmənin "bootstrap"un "card-body" sinifinə aid olduğunu göstərir. "card-body" sinifi, bir kartın içərisindəki məzmunu xüsusi bir stil (üslub) ilə göstərir və kartın əsas hissəsini təşkil edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdəki bu bölmə kartın içərisindəki məzmunu xüsusi bir stil ilə göstərəcəkdir.

#? 15) " <h5 class="card-title">{{ blog.title }}</h5> " - Burda neylədik? Bu kod, HTML-də bir başlıq (heading) elementi yaratmaq üçün istifadə olunur. <h5> teqi HTML-də bir başlıq səviyyəsini bildirir və burada card-title klasına sahib bir başlıq yaradılmışdır. {{ blog.title }} ifadəsi isə Django-nun şablon dilində (template language) bir dəyişəni təmsil edir və bu dəyişənin dəyəri blog.title olaraq qeyd olunmuşdur. Yəni, bu kodu əlavə etdikdən sonra veb səhifənizdə blog.title dəyişəninin dəyəri card-title klasına sahib bir başlıq kimi görüntülənəcəkdir.

#? 16) " <p class="card-text">{{ blog.description }}</p> " - Burda neylədik? Bu kod, HTML-də bir paragraf (paragraph) elementi  yaratmaq üçün istifadə olunur. "<p>"" teqi bir paraqraf yaratmaq üçün istifadə edilir. "class="card-text""" hissəsi isə bu paraqrafın Bootstrap-ın "card-text" klasına aid olduğunu göstərir, bu da paraqrafa kart daxilindəki mətn üçün xüsusi bir stil tətbiq edir. "{{ blog.description }}" hissəsi isə paraqrafın görünən mətnini təyin edir və burada "blog.description" dəyişənindəki açıqlama (təsvir) göstərilir. Yəni, bu kodu əlavə etdikdən sonra veb səhifənizdə "blog.description" dəyişənindəki açıqlamanı göstərən bir paraqraf olacaq və bu paraqraf "card-text" klasına aid olduğu üçün kart daxilindəki mətnə xüsusi bir stil tətbiq ediləcəkdir.

#? 17) " </div> " - Burda neylədik? "class"ı "card-body" olan "div" elementini bağladıq.

#? 18) " </div> " - Burda neylədik? "class"ı "col-md-9" olan "div" elementini bağladıq.

#? 19) " </div> " - Burda neylədik? "class"ı "row" olan "div" elementini bağladıq.

#? 20) " </div> " - Burda neylədik? "class"ı "card mb-3" olan "div" elementini bağladıq.

#? 21) " </div> " - Burda neylədik? "class"ı "col-9" olan "div" elementini bağladıq.

#? 22) " </div> " - Burda neylədik? "class"ı "row" olan "div" elementini bağladıq.

#? 23) " </div> " - Burda neylədik? "class"ı "container mt-3" olan "div" elementini bağladıq.

#? 24) " {% endblock %} " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir blokun (block) sonunu göstərir. "content" adlı blokun sonunu göstərmiş oluruq. Yəni bu kodu əlavə etdikdən sonra "index.html" adlı şablonda "content" adlı blokun sonunu göstərmiş oluruq.

#! "blog-details.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 5) Ana səhifədə və "blog" səhifəsində "card"ların hamısı görünməsin deyə "DB Browser (SQLite)" proqramında bəzi kartların "is_active" və "is_home" sahələrini "False" (yanlış) olaraq dəyişdiririk. Yəni "1"dən (doğrudan) çevirib eliyəcəyik "0" (səhv) edirik. Bu o deməkdir ki, bu kartlar ana səhifədə və "blog" səhifəsində görünməyəcəkdir. Yəni, bu kartların "is_active" və "is_home" sahələrini "False" olaraq dəyişdirdikdən sonra, bu kartlar ana səhifədə və "blog" səhifəsində görünməyəcəkdir.

#^ 1) Onun üçün "DB Browser (SQLite)" proqramını açırıq.
#^ 2) "DB Browser (SQLite)" proqramında "Open Database" düyməsinə klikləyirik.
#^ 3) Açılan pəncərədə "myproject" adlı qovluğun içərisində "db.sqlite3" adlı bir fayl var. O faylı seçirik və "Open" düyməsinə klikləyirik.
#^ 5) "myapp_blog" cədvəlində üzərinə gəlib sağ kliklədikdə "Browse Data" seçimini seçirik və bu cədvəldə "id", "title", "image", "description", "is_active" və "is_home" adlı sütunlar görsənəcəkdir və o sütunlar da isə "id"nin altında "1", "title"ın altında "Tam Veb Proqramlaşdırma Kursu", "image"ın altında "all.jpeg", "description"ın altında "Çox gözəl bir kurs", "is_active"ın altında "1" və "is_home"un altında isə "1" yazıldığını görsənəcəkdir. Bu o deməkdir ki, biz uğurla yeni bir qeyd əlavə etmişik və bu qeyd verilənlər bazasında saxlanılmışdır. Bu nümunənin "id" sahəsi avtomatik olaraq 1 olaraq təyin edilmişdir, çünki bu bizim ilk qeydimizdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunənin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğun gəlir.
#^ 6) Onun üçün "Tam Veb Proqramlaşdırma Kursu" adlı qeydin "is_active" hissəsinin altında yazılan "1"ə klik edirik. O zaman sağ tərəfdə açılan pəncərədə "1" "1" yazılan yerdə ikinci "1" rəqəmini "0" (səhv) edirik və "Apply" düyməsinə klikləyirik. O zaman "is_active" sahəsi "0" (səhv) olaraq dəyişəcəkdir.
#^ 7) Daha sonra "Python kursu" adlı qeydin "is_home" hissəsinin altında yazılan "1"ə klik edirik. O zaman sağ tərəfdə açılan pəncərədə "1" "1" yazılan yerdə ikinci "1" rəqəmini "0" (səhv) edirik və "Apply" düyməsinə klikləyirik. O zaman "is_home" sahəsi "0" (səhv) olaraq dəyişəcəkdir.
#^ 8) Bu dəyişiklikləri yadda saxlamaq üçün yuxarıda yazılan "Write Changes" düyməsinə klikləyirik. O zaman bu dəyişikliklər verilənlər bazasında saxlanacaqdır.

#* Bunları yazaraq biz qeydləri siyahılandırmış olduq. Yəni "ana" səhifədə bizim qabağımıza 1 "card" çıxacaq. "blog" səhifəsində isə 2 "card" çıxacaqdır. Çünki biz "Tam Veb Proqramlaşdırma Kursu" adlı qeydin "is_active" sahəsini "0" (səhv) etdik və bu o deməkdir ki, bu qeyd ana səhifədə və "blog" səhifəsində görünməyəcəkdir. Biz "Python kursu" adlı qeydin "is_home" sahəsini "0" (səhv) etdik və bu o deməkdir ki, bu qeyd ana səhifədə görünməyəcəkdir, amma "blog" səhifəsində görünəcəkdir. Yəni, biz bu dəyişiklikləri etdikdən sonra ana səhifədə yalnız "Python kursu" adlı bir "card" görsənəcəkdir və "blog" səhifəsində isə həm "Tam Veb Proqramlaşdırma Kursu", həm də "Python kursu" adlı iki "card" görsənəcəkdir. Həmçinin, biz bu "card"ların adlarına klik etdikdə yəni məsələn "Python kursu" adlı "card"ın adına klik etdikdə, bu "card"ın detalları səhifəsinə yönləndiriləcəkdir. Yəni, biz bu dəyişiklikləri etdikdən sonra ana səhifədə yalnız "Python kursu" adlı bir "card" görsənəcəkdir və bu "card"ın adına klik etdikdə, bu "card"ın detalları səhifəsinə yönləndiriləcəkdir və bu səhifədə "Python kursu" adlı "card"ın məlumatları göstəriləcəkdir. Həmçinin, bu hadisə "blog" səhifəsi üçün də keçərlidir, yəni "blog" səhifəsində həm "Tam Veb Proqramlaşdırma Kursu", həm də "Python kursu" adlı iki "card" görsənəcəkdir və hər iki "card"ın adına klik etdikdə, bu "card"ların detalları səhifəsinə yönləndiriləcəkdir və bu səhifədə hər iki "card"ın məlumatları göstəriləcəkdir.


# *******************************


#& 26) Modellərin Admin Proyektinə Əıavə Edilməsi

#^ 1) Bunları yazmamışdan öncə "base.html"da " <!-- & 9) Öncə yaratdığımız ana qovluq olan "myproject" adlı qovluğun içərisində "templates" adlı bir qovluq yaratmalıyıq. --> " bu hissəyə aid olanı deaktiv edirik. Amma " {% block content %} {% endblock %} " bu hissəni saxlayırıq hələki silmirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 2) Daha sonra "index.html"da " <!--& 12) Bu dəfə ana qovluq olan "myproject" adlı qovluğun içərisində yox bu çölündə "static" adlı bir qovluq yaradaq səhifələrin arxa-fon rəngini dəyişək va ana səhifəyə yəni "index.html"a ordan bir şəkil əlavə edək. --> " və " <!--& 13) Hər bir səhifənin özünə bir "css" faylı əlavə edək. --> " bu hissəyə aid olanı deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 3) Ardınca "myproject" adlı əsas qovluğun içərisində "myapp" adlı qovluğun içərisində olan "templates" adlı bir qovluq var idi. Bu qovluğun içərisində "templates_myapp" adlı bir qovluq var idi. Bu qovluğun içərisində isə "css" adlı bir qovluq var idi. Bu qovluğun içərisində "home.css" adlı bir fayl var. O faylında " /*& 13) Hər bir səhifənin özünə bir "css" faylı əlavə edək. */ " u hissəyə aid olanı deaktiv edirik. Yəni ümumi deaktiv edirik elə. (Bunları keçən dərs deaktiv etmişdik)

#^ 4) "base.html"da " <!--& 15) Bootstrap ile Dizayn verərək səhifəmizi gözəlləşdirək. --> " bu hissəyə aid olan "navbar"ı deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 5) "base.html"da " <!--& 15) Bootstrap ile Dizayn verərək səhifəmizi gözəlləşdirək. --> " bu hissəyə aid olan "list-group"u deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 6) "base.html"da " <!--& 15) Bootstrap ile Dizayn verərək səhifəmizi gözəlləşdirək. --> " bu hissəyə aid olan "card mb-3"lərin hamısın deaktiv edirik. Yalnız bir "card mb-3"ü kopyalayırıq. (Bunları keçən dərs deaktiv etmişdik)

#^ 7) "base.html"da " <!--& 16) Partial Templates ilə işləmək. --> " bu hissəyə aid olan "includ"u deaktiv edirik. Yəni " {% include 'partials/_navbar.html' %} " bu kodu deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 8) "base.html"da "class"ı "container" olana aid hərşeyi deaktiv edirik. Yəni " <div class="container"> "in içində olan hərşeyi deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 9) "base.html"da olan bütün " {% block content %} {% endblock %} " bunları silirik. Yəni "base.html"da " {% block content %} {% endblock %} " bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 10) "base.html"da "  <!--& 16) Partial Templates ilə işləmək. --> " bu hissəyə aid olan "{% include 'templates_myapp/partials/_blog.html' %}" bunların hamısın sildik. Yəni "base.html"da "{% include 'templates_myapp/partials/_blog.html' %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 11) "index.html"da "{% block content %}" və ondan bir qədər aşağıda olan "{% endblock %}" silirik. Yəni "index.html"da "{% block content %}" və "{% endblock %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs silmişdik)

#^ 12) "blog.html"da "{% block content %}" və "{% endblock %}" silirik. Yəni "index.html"da "{% block content %}" və "{% endblock %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs silmişdik)

#^ 13) "blog.html"da "{% block content %} <h1>Blogs Details {{ id }}</h1> {% endblock %}" silirik. Yəni "index.html"da "{% block content %} <h1>Blogs Details {{ id }}</h1> {% endblock %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır.  (Bunları keçən dərs silmişdik)

#^ 14) "index.html" faylının içində <!--& 17) Bu dəfə hər səhifəyə özəl olsun. Yəni biraz daha dinamik hala gətirək. -->" bu hissəyə aid olan "{% include 'templates_myapp/partials/_blog.html' %}" bunların hamısın sildik. Yəni "index.html"da "{% include 'templates_myapp/partials/_blog.html' %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 15) "blog.html" faylının içində <!--& 17) Bu dəfə hər səhifəyə özəl olsun. Yəni biraz daha dinamik hala gətirək. -->" bu hissəyə aid olan "{% include 'templates_myapp/partials/_blog.html' %}" bunların hamısın sildik. Yəni "blog.html"da "{% include 'templates_myapp/partials/_blog.html' %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 16) "views.py" adlı faylın içindəki " #& 8) " bu hissəyə aid olan bütün kodları silirik. Yəni "views.py"da " #& 8) " bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır.

#^ 17) "index.html" faylınını içində "<!--& 18) Page Links -->" bu hissəyə aid olan "{% for i in "xxxx" %} {% include 'templates_myapp/partials/_blog.html' %} {% endfor %}" bu kodu silirik. Yəni "index.html"da "{% for i in "xxxx" %} {% include 'templates_myapp/partials/_blog.html' %} {% endfor %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır.

#^ 18) "blog.html" faylınını içində "<!--& 18) Page Links -->" bu hissəyə aid olan "{% for i in "xxxx" %} {% include 'templates_myapp/partials/_blog.html' %} {% endfor %}" bu kodu silirik. Yəni "blog.html"da "{% for i in "xxxx" %} {% include 'templates_myapp/partials/_blog.html' %} {% endfor %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 19) "_blog.html" faylının içindəki "<!--& 18) Page Links -->" bu hissəyə aid olan bütün kodları silirik. Yəni "_blog.html"da "<!--& 18) Page Links -->" bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır. 

#^ 20) "views.py" adlı faylın içindəki " #& 19) " bu hissəyə aid olan bütün kodları silirik. Yəni "views.py"da " #& 8) " bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır.

#^ 21) "blog-details.html" adlı faylın içindəki " <!--& 17) Bu dəfə hər səhifəyə özəl olsun. Yəni biraz daha dinamik hala gətirək. --> " bu hissəyə aid olan bütün kodları silirik. Yəni "blog-details.html"da " <!--& 17) Bu dəfə hər səhifəyə özəl olsun. Yəni biraz daha dinamik hala gətirək. --> " bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır.

#^ 22) "blog-details.html" adlı faylın içindəki " {% extends "base.html" %} " bunu ən başa aldıq.

#^ 23) "views.py" adlı faylın içindəki " #& 20) " bu hissəyə aid olan bütün kodları silirik. Yəni "views.py"da " #& 20) " bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır.

#^ 24) "_blog.html" faylının içindəki "<!--& 19) Dinamik Məlumatla Çalışma. -->" bu hissəyə aid olan bütün kodları deaktiv edirik. Yəni "_blog.html"da "<!--& 19) Dinamik Məlumatla Çalışma. -->" bu hissəyə aid olan bütün kodları deaktiv edirik. 

#^ 25) "blog-details.html" faylının içindəki "Blog Detalının Göstərilməsi." bu hissəyə aid olan bütün kodları silirik. Yəni "_blog.html"da "Blog Detalının Göstərilməsi." bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır.


#? 1) Terminalda aşağdakı əmrləri yazırıq.

#^ 1) Öncə bizdə əvvəlcədən olan "migrations"ları işlək vəziyyətə gətirək.
#* python manage.py migrate
#^ Bu əmri işlətdikdə "Applying contenttypes.0001_initial... OK" və "Applying auth.0001_initial... OK" və s. kimi mesajlar görsənəcəkdir. Bu mesajlar, Django-nun "migrations" sisteminin işlədiyini və verilənlər bazasında lazımi cədvəllərin yaradıldığını göstərir.
#^ 2) Daha sonra "DB Browser (SQLite)" proqramını açırıq.
#^ 3) "DB Browser (SQLite)" proqramında "Open Database" düyməsinə klikləyirik.
#^ 4) Açılan pəncərədə "myproject" adlı qovluğun içərisində "db.sqlite3" adlı bir fayl var. O faylı seçirik və "Open" düyməsinə klikləyirik.
#^ Belə etdikdə "DB Browser (SQLite)" proqramında "db.sqlite3" adlı verilənlər bazası açılacaqdır və içində çoxlu məlumatlar görsənəcəkdir. Bu məlumatlar, Django-nun "migrations" sistemi tərəfindən yaradılan cədvəllər və məlumatlardır. Bu cədvəllər arasında "auth_user", "auth_group", "auth_permission", "django_content_type" və s. kimi cədvəllər olacaqdır. Bu cədvəllər, Django-nun istifadəçi idarəetmə sistemi, icazə sistemi və digər funksiyalarını təmin etmək üçün istifadə olunur. Bu cədvəllərin içindəki məlumatlar isə Django-nun işləməsi üçün lazımi məlumatlardır. Əvvəl məlumat bazası boş idi, amma "migrate" əmri işlədikdən sonra bu cədvəllər və məlumatlar yaradılmış oldu.
#^ 5) Daha sonra terminala geri dönürük və aşağıdakı əmri yazaraq layihəmizi çalışdırırıq.
#* python manage.py runserver
#^ Bu əmri işlətdikdə artıq 18 dənə "migrations" əmri işlədilmiş olacaqdır. Bu əmrlər, Django-nun "migrations" sistemi tərəfindən yaradılan cədvəllərin və məlumatların verilənlər bazasına tətbiq edildiyini göstərir. Bu əmrlərin işlədilməsi ilə artıq biz terminalda heç bir bildiriş mesajı görməyəcəyik. Bu o deməkdir ki, Django-nun "migrations" sistemi artıq işlədilmiş və verilənlər bazasında lazımi cədvəllər və məlumatlar yaradılmışdır və bu dəfə terminalda "System check identified no issues (0 silenced)." mesajı görsənəcəkdir. Bu mesaj, Django-nun sistem yoxlamasının heç bir problem tapmadığını göstərir. Bu o deməkdir ki, layihəmiz hazırdır və işlək vəziyyətdədir.
#^ 6) Keçən dərs yaratdığımız "model"ləri yeni bir "migration" olaraq verilənlər bazasına tətbiq edək. Bunun üçün aşağıdakı əmri yazırıq.
#* python manage.py makemigrations
#^ Bu əmri işlətdikdə "Migrations for 'myapp':", "myapp/migrations/0001_initial.py", "+ Create model Blog" və "+ Create model Category" kimi mesajlar görsənəcəkdir. Bu mesajlar, Django-nun "migrations" sisteminin yeni bir "migration" yaratdığını və bu "migration"ın "myapp" adlı tətbiq üçün olduğunu göstərir. Həmçinin ana qovluq olan "myproject"in içərisində də "migrations" adlı bir qovluq yaradılacaq və o qovluğun içində "__init__.py" adlı bir fayl və "0001_initial.py" adlı bir fayl yaradılacaqdır. "0001_initial.py" adlı faylın içərisində isə "Blog" və "Category" modellərinin yaradılması üçün lazımi kodlar olacaqdır. Bu kodlar, Django-nun "migrations" sistemi tərəfindən avtomatik olaraq yaradılır və bu kodlar verilənlər bazasında lazımi cədvəllərin yaradılması üçün istifadə olunur. Bu kodları əlavə etdikdən sonra artıq biz terminalda heç bir bildiriş mesajı görməyəcəyik. Bu o deməkdir ki, Django-nun "migrations" sistemi artıq yeni bir "migration" yaratmışdır və bu "migration" hazırdır verilənlər bazasına tətbiq edilməyə.
#^ 7) Daha sonra "DB Browser (SQLite)" proqramını açırıq. Açıqdırsa əgər, ona geri dönürük və hər ehtimal "refesh" düyməsinə klikləyirik ki dəyişiklər qeyd olunmayıbsa qeyd olunsunlar.
#^ 8) "DB Browser (SQLite)" proqramında bayaqkı məlumatların arasında "myapp_blog" və "myapp_category" adlı iki yeni cədvəl görsənəcəkdir. Bu cədvəllər, "Blog" və "Category" modellərinin yaradılması üçün Django-nun "migrations" sistemi tərəfindən yaradılmışdır. 
#^ 9) "myapp_blog" cədvəlində üzərinə gəlib sağ kliklədikdə "Browse Data" seçimini seçirik və bu cədvəldə "id", "title", "image", "description", "is_active" və "is_home" adlı sütunlar görsənəcəkdir. Bu sütunlar, "Blog" modelində yaratdığımız sahələrə uyğun gəlir. Hələki bu cədvəldə heç bir məlumat olmayacaqdır, çünki biz hələki bu modellərə heç bir məlumat əlavə etməmişik.
#^ 10) Sonra "Table: "myapp_blog" yazılan yerə kliklədikdə açılan siyahıdan "myapp_category" cədvəlində üzərinə kliklədikdə bu cədvəldə "id" və "name" adlı sütunlar görsənəcəkdir. Bu sütunlar, "Category" modelində yaratdığımız sahələrə uyğun gəlir. Hələki bu cədvəldə heç bir məlumat olmayacaqdır, çünki biz hələki bu modellərə heç bir məlumat əlavə etməmişik.
#^ 11) "Table: "myapp_category" yazılan yerə kliklədikdə açılan siyahıdan "django_migrations" cədvəlində üzərinə kliklədikdə bu cədvəldə "id", "app", "name", "applied" adlı sütunlar görsənəcəkdir. Bu sütunlar, Django-nun "migrations" sisteminin işlədiyini və verilənlər bazasında tətbiq edilmiş "migration"ların qeyd olunduğunu, həmçinin qeyd olunma zamanını göstərir.


# *******************************


#^ İndi isə yeni bir qeyd əlavə edək.
#^ 1) "shell"ə daxil olmaq üçün terminalda aşağıdakı əmri yazırıq.
#* python manage.py shell
#^ Bu əmri işlətdikdə terminalda ython 3.13.5 (tags/v3.13.5:6cb20a2, Jun 11 2025, 16:15:46) [MSC v.1943 64 bit (AMD64)] on win32 Type "help", "copyright", "credits" or "license" for more information." kimi mesajlar görsənəcəkdir. Bu mesajlar, Python-un interaktiv mühitinə daxil olduğumuzu göstərir. Bu o deməkdir ki, artıq biz Python kodlarını birbaşa terminalda yaza və işlədə bilərik.
#^ 2) "models.py" adlı faylın içindəki "Blog" modelini "import" etmək üçün aşağıdakı kodu yazırıq.
#* from myapp.models import Blog
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "Blog" modelini uğurla əlavə etmişik və artıq bu modeli terminalda istifadə edə bilərik.
#^ 3) Artıq biz "import" etdiyimiz "Blog" modelini istifadə edərək yeni bir qeyd əlavə edə bilərik. Bunun üçün aşağıdakı kodu yazırıq.
#* b1 = Blog(title="Tam Veb Proqramlaşdırma Kursu", image="all.jpeg", description="Çox gözəl bir kurs", is_active=True, is_home=True)
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "b1" adlı bir dəyişən yaratmışıq və bu dəyişən "Blog" modelinin bir nümunəsidir. Bu nümunənin "title" sahəsi "Tam Veb Proqramlaşdırma Kursu", "image" sahəsi "all.jpeg", "description" sahəsi "Çox gözəl bir kurs", "is_active" sahəsi "True" və "is_home" sahəsi "True" olaraq təyin edilmişdir. Hələki bu qeyd verilənlər bazasına əlavə edilməmişdir, çünki biz hələki bu nümunəni yaddaşa yazmamışıq.
#^ 4) Yaddaşa yazmaq üçün aşağıdakı kodu yazırıq.
#* b1.save()  
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "b1" adlı nümunə verilənlər bazasına əlavə edilmişdir. Daha sonra "DB Browser (SQLite)" proqramını açırıq. Açıqdırsa əgər, ona geri dönürük və hər ehtimal "refesh" düyməsinə klikləyirik ki dəyişiklər qeyd olunmayıbsa qeyd olunsunlar.
#^ 5) "myapp_blog" cədvəlində üzərinə gəlib sağ kliklədikdə "Browse Data" seçimini seçirik və bu cədvəldə "id", "title", "image", "description", "is_active" və "is_home" adlı sütunlar görsənəcəkdir və o sütunlar da isə "id"nin altında "1", "title"ın altında "Tam Veb Proqramlaşdırma Kursu", "image"ın altında "all.jpeg", "description"ın altında "Çox gözəl bir kurs", "is_active"ın altında "1" və "is_home"un altında isə "1" yazıldığını görsənəcəkdir. Bu o deməkdir ki, biz uğurla yeni bir qeyd əlavə etmişik və bu qeyd verilənlər bazasında saxlanılmışdır. Bu nümunənin "id" sahəsi avtomatik olaraq 1 olaraq təyin edilmişdir, çünki bu bizim ilk qeydimizdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunənin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğun gəlir.
#^ 6) "import" etdiyimiz "Blog" modelini istifadə edərək ikinci qeyd əlavə edə bilərik. Bunun üçün aşağıdakı kodu yazırıq.
#* b2 = Blog(title="Python kursu", image="python.jpeg", description="Çox gözəl bir kurs", is_active=True, is_home=True)
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "b2" adlı bir dəyişən yaratmışıq və bu dəyişən "Blog" modelinin bir nümunəsidir. Bu nümunənin "title" sahəsi "Python", "image" sahəsi "python.jpeg", "description" sahəsi "Çox gözəl bir kurs", "is_active" sahəsi "True" və "is_home" sahəsi "True" olaraq təyin edilmişdir. Hələki bu qeyd verilənlər bazasına əlavə edilməmişdir, çünki biz hələki bu nümunəni yaddaşa yazmamışıq.
#^ 7) Yaddaşa yazmaq üçün aşağıdakı kodu yazırıq.
#* b2.save()
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "b2" adlı nümunə verilənlər bazasına əlavə edilmişdir. Daha sonra "DB Browser (SQLite)" proqramını açırıq. Açıqdırsa əgər, ona geri dönürük və hər ehtimal "refesh" düyməsinə klikləyirik ki dəyişiklər qeyd olunmayıbsa qeyd olunsunlar.
#^ 8) "myapp_blog" cədvəlində üzərinə gəlib sağ kliklədikdə "Browse Data" seçimini seçirik və bu cədvəldə "id", "title", "image", "description", "is_active" və "is_home" adlı sütunlar görsənəcəkdir və o sütunlar da isə "id"nin altında "2", "title"ın altında "Python kursu", "image"ın altında "python.jpeg", "description"ın altında "Çox gözəl bir kurs", "is_active"ın altında "1" və "is_home"un altında isə "1" yazıldığını görsənəcəkdir. Bu o deməkdir ki, biz uğurla yeni bir qeyd əlavə etmişik və bu qeyd verilənlər bazasında saxlanılmışdır. Bu nümunənin "id" sahəsi avtomatik olaraq 1 olaraq təyin edilmişdir, çünki bu bizim ilk qeydimizdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunənin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğun gəlir.
#^ 9) "import" etdiyimiz "Blog" modelini istifadə edərək üçüncü qeyd əlavə edə bilərik. Bunun üçün aşağıdakı kodu yazırıq.
#* b3 = Blog(title="JavaScript kursu", image="javascript.jpeg", description="Çox gözəl bir kurs", is_active=True, is_home=True)
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "b3" adlı bir dəyişən yaratmışıq və bu dəyişən "Blog" modelinin bir nümunəsidir. Bu nümunənin "title" sahəsi "JavaScript", "image" sahəsi "javascript.jpeg", "description" sahəsi "Çox gözəl bir kurs", "is_active" sahəsi "True" və "is_home" sahəsi "True" olaraq təyin edilmişdir. Hələki bu qeyd verilənlər bazasına əlavə edilməmişdir, çünki biz hələki bu nümunəni yaddaşa yazmamışıq.
#^ 10) Yaddaşa yazmaq üçün aşağıdakı kodu yazırıq.
#* b3.save()
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "b3" adlı nümunə verilənlər bazasına əlavə edilmişdir. Daha sonra "DB Browser (SQLite)" proqramını açırıq. Açıqdırsa əgər, ona geri dönürük və hər ehtimal "refesh" düyməsinə klikləyirik ki dəyişiklər qeyd olunmayıbsa qeyd olunsunlar.
#^ 11) "myapp_blog" cədvəlində üzərinə gəlib sağ kliklədikdə "Browse Data" seçimini seçirik və bu cədvəldə "id", "title", "image", "description", "is_active" və "is_home" adlı sütunlar görsənəcəkdir və o sütunlar da isə "id"nin altında "3", "title"ın altında "JavaScript kursu", "image"ın altında "javascript.jpeg", "description"ın altında "Çox gözəl bir kurs", "is_active"ın altında "1" və "is_home"un altında isə "1" yazıldığını görsənəcəkdir. Bu o deməkdir ki, biz uğurla yeni bir qeyd əlavə etmişik və bu qeyd verilənlər bazasında saxlanılmışdır. Bu nümunənin "id" sahəsi avtomatik olaraq 1 olaraq təyin edilmişdir, çünki bu bizim ilk qeydimizdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunənin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğun gəlir.
#^ 12) Terminalda da bu nümunələrin hamısını görmək üçün aşağıdakı kodu yazırıq.
#* Blog.objects.all()
#^ Belə yazdıqda terminalda "<QuerySet [<Blog: Blog object (1)>, <Blog: Blog object (2)>, <Blog: Blog object (3)>]>" kimi bir mesaj görsənəcəkdir. Bu mesaj, "Blog" modelindəki bütün qeydləri göstərir. Bu o deməkdir ki, biz uğurla üç yeni qeyd əlavə etmişik və bu qeydlər verilənlər bazasında saxlanılmışdır. Bu qeydlərin hər biri "Blog" modelinin bir nümunəsidir və bu nümunələrin "id" sahəsi avtomatik olaraq təyin edilmişdir, çünki bu bizim əlavə etdiyimiz qeydlərdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunələrin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğun gəlir.
#^ 13) Gələn məlumatlar bir parametr içində saxlaya bilərik. Onun üçün aşağıdakı kodu yazırıq.
#* bloglar = Blog.objects.all()
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "bloglar" adlı bir dəyişən yaratmışıq və bu dəyişən "Blog" modelindəki bütün qeydləri saxlayır. Bu o deməkdir ki, biz uğurla üç yeni qeyd əlavə etmişik və bu qeydlər verilənlər bazasında saxlanılmışdır. Bu qeydlərin hər biri "Blog" modelinin bir nümunəsidir və bu nümunələrin "id" sahəsi avtomatik olaraq təyin edilmişdir, çünki bu bizim əlavə etdiyimiz qeydlərdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunələrin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğun gəlir.
#^ 14) "bloglar" adlı dəyişənin içindəki məlumatları görmək üçün aşağıdakı kodu yazırıq.
#* bloglar
#^ Bu kodu yazdıqda terminalda "<QuerySet [<Blog: Blog object (1)>, <Blog: Blog object (2)>, <Blog: Blog object (3)>]>" kimi bir mesaj görsənəcəkdir. Bu mesaj, "bloglar" adlı dəyişənin içindəki məlumatları göstərir. Bu o deməkdir ki, "bloglar" adlı dəyişən "Blog" modelindəki bütün qeydləri saxlayır və bu qeydlərin hər biri Blog modelinin bir nümunəsidir (instance). Bu nümunələrin id sahəsi (field) avtomatik olaraq təyin edilmişdir, çünki bunlar bizim əlavə etdiyimiz qeydlərdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunələrin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğundur.
#^ 15) "bloglar" adlı dəyişənin içindəki istədiyimiz bir məlumatı görə bilərik. Məsələn, "bloglar" adlı dəyişənin içindəki ilk qeydin "title" sahəsini görmək üçün aşağıdakı kodu yazırıq.
#* bloglar[0].title
#^ Belə yazdıqda terminalda "'Tam Veb Proqramlaşdırma Kursu'" kimi bir mesaj görsənəcəkdir. Bu mesaj, "bloglar" adlı dəyişənin içindəki ilk qeydin "title" sahəsini göstərir. Bu o deməkdir ki, "bloglar" adlı dəyişən "Blog" modelindeki bütün qeydləri saxlayır və bu qeydlərin hər biri "Blog" modelinin bir nümunəsidir (instance). Bu nümunələrin id sahəsi (field) avtomatik olaraq təyin edilmişdir, çünkü bunlar bizim əlavə etdiyimiz qeydlərdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunələrin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğundur. Bu nümunənin "title" sahəsi isə "Tam Veb Proqramlaşdırma Kursu" olaraq təyin edilmişdir.
#^ 16) Bu məlumatları biz dəyişə bilərik. Məsələn, "bloglar" adlı dəyişənin içindəki ilk qeydin "title" sahəsini "Tam Veb Proqramlaşdırma Kursu" yerinə "Tam Veb Proqramlaşdırma Kursu - Təlimi" olaraq dəyişmək üçün aşağıdakı kodu yazırıq.
#* b1.title = "Tam Veb Proqramlaşdırma Kursu - Təlimi"
#^ Belə yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "bloglar" adlı dəyişənin içindəki ilk qeydin "title" sahəsi "Tam Veb Proqramlaşdırma Kursu - Təlimi" olaraq dəyişdirilmişdir. Bu o deməkdir ki, "bloglar" adlı dəyişən "Blog" modelindeki bütün qeydləri saxlayır və bu qeydlərin hər biri "Blog" modelinin bir nümunəsidir (instance). Bu nümunələrin id sahəsi (field) avtomatik olaraq təyin edilmişdir, çünkü bunlar bizim əlavə etdiyimiz qeydlərdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunələrin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğundur. Bu nümunənin "title" sahəsi isə "Tam Veb Proqramlaşdırma Kursu - Təlimi" olaraq dəyişdirilmişdir.
#^ 17) Bu dəyişiklikləri yaddaşa yazmaq üçün aşağıdakı kodu yazırıq.
#* b1.save()
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "bloglar" adlı dəyişənin içindəki ilk qeydin "title" sahəsi "Tam Veb Proqramlaşdırma Kursu - Təlimi" olaraq dəyişdirilmişdir.
#^ 18) Daha sonra yenidən gələn məlumatları həmin parametr içində saxlayaq. Bunun üçün aşağıdakı kodu yazırıq.
#* bloglar = Blog.objects.all()
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "bloglar" adlı bir dəyişən yaratmışıq və bu dəyişən "Blog" modelindəki bütün qeydləri saxlayır. Bu o deməkdir ki, biz uğurla üç yeni qeyd əlavə etmişik və bu qeydlər verilənlər bazasında saxlanılmışdır. Bu qeydlərin hər biri "Blog" modelinin bir nümunəsidir ve bu nümunələrin "id" sahəsi avtomatik olaraq təyin edilmişdir, çünki bu bizim əlavə etdiyimiz qeydlərdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunələrin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğun gəlir. Əlavə olaraq, "bloglar" adlı dəyişənin içindəki ilk qeydin "title" sahəsi "Tam Veb Proqramlaşdırma Kursu - Təlimi" olaraq dəyişdirilmişdir.
#^ 19) "bloglar" adlı dəyişənin içindəki dəyişdiyimiz hissəni görək. Bunun üçün aşağıdakı kodu yazırıq.
#* bloglar[0].title
#^ Belə yazdıqda terminalda "'Tam Veb Proqramlaşdırma Kursu - Təlimi'" kimi bir mesaj görsənəcəkdir. Bu mesaj, "bloglar" adlı dəyişənin içindəki ilk qeydin "title" sahəsini göstərir. Bu o deməkdir ki, "bloglar" adlı dəyişən "Blog" modelindəki bütün qeydləri saxlayır və bu qeydlərin hər biri "Blog" modelinin bir nümunəsidir (instance). Bu nümunələrin id sahəsi (field) avtomatik olaraq təyin edilmişdir, çünkü bunlar bizim əlavə etdiyimiz qeydlərdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunələrin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğundur. Bu nümunənin "title" sahəsi isə "Tam Veb Proqramlaşdırma Kursu - Təlimi" olaraq dəyişdirilmişdir.
#^ 20) Biz həmçinin tək bir qeyd ala bilərik. Həmçinin alacağımız tək qeydin istədiyimiz bir sahəsinə görə ala bilərik. Məsələn, "id"si 1 olan "title" sahəsini almaq üçün aşağıdakı kodu yazırıq.
#* Blog.objects.get(id=1).title
#^ Belə yazdıqda terminalda "'Tam Veb Proqramlaşdırma Kursu - Təlimi'" kimi bir mesaj görsənəcəkdir. Bu mesaj, "id"si 1 olan qeydin "title" sahəsini göstərir. Bu o deməkdir ki, biz "Blog" modelindəki "id" sahəsi 1 olan qeydi almışıq və bu qeydin "title" sahəsi "Tam Veb Proqramlaşdırma Kursu - Təlimi" olaraq təyin edilmişdir. Bu o deməkdir ki, biz tək bir qeyd ala bilirik və bu qeydin istədiyimiz bir sahəsinə görə ala bilirik. Bu nümunənin "id" sahəsi 1 olaraq təyin edilmişdir, çünki bu bizim əlavə etdiyimiz ilk qeyddir ve Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunənin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğundur.


# *******************************

#^ 1) Öncə "shell" modundan çıxırıq. Bunun üçün aşağıdakı kodu yazırıq.
#* quit() 
#^ Bu kodu yazdıqda biz artıq "shell" modundan çıxmış olacağıq və terminala geri dönəcəyik. Bu o deməkdir ki, artıq biz Python kodlarını birbaşa terminalda yaza və işlədə bilməyəcəyik, çünki biz artıq Python-un interaktiv mühitindən çıxmışıq. Bu o deməkdir ki, biz artıq terminalda normal əmrləri yazaraq layihəmizi idarə edə biləcəyik.


#? 2) Sonra "views.py" adlı faylın içində aşağıdakı kodları yazırıq.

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

#? 1) " from django.http.response import HttpResponse " - Burda neylədik? Bu kod, Django-nun "HTTP" cavablarını (HTTP responses) idarə etmək üçün istifadə olunan "HttpResponse" sinifini import edir. "HttpResponse" sinifi, bir "HTTP" cavabı yaratmaq və göndərmək üçün istifadə olunur. Bu sinifi import edərək, Django tətbiqinizdə "HTTP" cavabları yaratmaq və göndərmək üçün bu sinifi istifadə edə bilərsiniz. Yəni, bu kodu əlavə etdikdən sonra Django tətbiqinizdə "HTTP" cavabları yaratmaq və göndərmək üçün "HttpResponse" sinifini istifadə edə biləcəksiniz.

#? 2) " from django.shortcuts import render " - Burda neylədik? Bu kod, Django-nun şablonları (templates) "render" etmək üçün istifadə olunan "render" funksiyasını import edir. "render" funksiyası, bir "HTTP" cavabı yaratmaq və göndərmək üçün istifadə olunur və çox vaxt bir şablonu (template) "render" etmək üçün istifadə edilir. Bu funksiyanı import edərək, Django tətbiqinizdə şablonları "render" etmək və "HTTP" cavabları (responses) yaratmaq üçün ondan istifadə edə bilərsiniz. Yəni, bu kodu əlavə etdikdən sonra Django tətbiqinizdə şablonları "render" etmək və "HTTP" cavabları formalaşdırmaq üçün "render" funksiyasından istifadə edə biləcəksiniz.

#? 3) " from myapp.models import Blog " - Burda neylədik? Bu kod, "myapp" adlı Django tətbiqinizin "models.py" adlı faylında yaradılmış olan "Blog" modelini import edir. "Blog" modeli, Django-nun "models" sistemində yaradılmış bir sinifdir və bu sinif, verilənlər bazasında bir cədvəl (table) kimi təmsil olunur. Bu modeli import edərək, Django tətbiqinizdə "Blog" modelini istifadə edə bilərsiniz. Yəni, bu kodu əlavə etdikdən sonra Django tətbiqinizdə "Blog" modelini istifadə edərək verilənlər bazasından məlumatları əldə edə və ya yeni məlumatlar əlavə edə biləcəksiniz.

#? 4) " data = { " - Burda neylədik? Bu kod, Python dilində bir dəyişən (variable) olan "data" adlı bir lüğət (dictionary) yaradır. Bu lüğət, "blogs" adlı bir açar (key) və ona aid olan bir siyahı (list) dəyəri (value) ehtiva edir. Bu siyahı, hər biri bir blogu təmsil edən bir neçə lüğətdən ibarətdir. Hər blog lüğəti, "id", "title", "image", "is_active", "is_home" və "description" kimi açarlara və onlara aid olan dəyərlərə malikdir. Yəni, bu kodu əlavə etdikdən sonra "data" adlı bir dəyişən yaranacaq və bu dəyişən içərisində bloglara aid məlumatları saxlayan bir lüğət olacaqdır.

#? 5) " {"id": 1, "title": "Tam Veb Proqramlaşdırma Kursu", "image": "images/all.jpeg", "is_active": True, "is_home": False,"description": "Çox gözəl bir kurs"}," - Burda neylədik? Bu kod, Python dilində bir lüğət (dictionary) yaradır. Bu lüğət, bir blogu təmsil edir və aşağıdakı açar-dəyər cütlərini ehtiva edir: "id": 1 - Bu açar, blogun unikal identifikatorunu (ID) təyin edir və dəyəri 1-dir. "title": "Tam Veb Proqramlaşdırma Kursu" - Bu açar, blogun başlığını (title) təyin edir və dəyəri "Tam Veb Proqramlaşdırma Kursu"dur. "image": "images/all.jpeg" - Bu açar, bloga aid olan şəkil yolunu (image path) təyin edir və dəyəri "images/all.jpeg"dir. "is_active": True - Bu açar, blogun aktiv olub olmadığını təyin edir və dəyəri True (doğru) olaraq təyin edilmişdir. "is_home": False - Bu açar, blogun ana səhifədə (home page) göstərilib göstərilməyəcəyini təyin edir və dəyəri False (yanlış) olaraq təyin edilmişdir. "description": "Çox gözəl bir kurs" - Bu açar, blog haqqında bir təsvir (description) təyin edir və dəyəri "Çox gözəl bir kurs"dur. Yəni, bu kodu əlavə etdikdən sonra bir blogu təmsil edən bir lüğət yaranacaq və bu lüğət içərisində blogun ID-si, başlığı, şəkil yolu, aktivlik vəziyyəti, ana səhifədə göstərilmə vəziyyəti və təsviri kimi məlumatlar saxlanacaqdır.

#? 6) " {"id": 2, "title": "Python kursu", "image": "images/python.jpeg", "is_active": True, "is_home": True, "description": "Çox gözəl bir kurs"}," - Burda neylədik? Bu kod, Python dilində bir lüğət (dictionary) yaradır. Bu lüğət, bir blogu təmsil edir və aşağıdakı açar-dəyər cütlərini ehtiva edir: "id": 2 - Bu açar, blogun unikal identifikatorunu (ID) təyin edir və dəyəri 1-dir. "title": "Python kursu" - Bu açar, blogun başlığını (title) təyin edir və dəyəri "Python kursu"dur. "image": "iimages/python.jpeg" - Bu açar, bloga aid olan şəkil yolunu (image path) təyin edir və dəyəri "images/python.jpeg"dir. "is_active": True - Bu açar, blogun aktiv olub olmadığını təyin edir və dəyəri True (doğru) olaraq təyin edilmişdir. "is_home": True - Bu açar, blogun ana səhifədə (home page) göstərilib göstərilməyəcəyini təyin edir və dəyəri True (doğru) olaraq təyin edilmişdir. "description": "Çox gözəl bir kurs" - Bu açar, blog haqqında bir təsvir (description) təyin edir və dəyəri "Çox gözəl bir kurs"dur. Yəni, bu kodu əlavə etdikdən sonra bir blogu təmsil edən bir lüğət yaranacaq və bu lüğət içərisində blogun ID-si, başlığı, şəkil yolu, aktivlik vəziyyəti, ana səhifədə göstərilmə vəziyyəti və təsviri kimi məlumatlar saxlanacaqdır.

#? 7) " {"id": 3, "title": "JavaScript kursu", "image": "images/javascript.jpeg", "is_active": False, "is_home": True,"description": "Çox gözəl bir kurs"} - Burda neylədik? Bu kod, Python dilində bir lüğət (dictionary) yaradır. Bu lüğət, bir blogu təmsil edir və aşağıdakı açar-dəyər cütlərini ehtiva edir: "id": 3 - Bu açar, blogun unikal identifikatorunu (ID) təyin edir və dəyəri 1-dir. "title": "JavaScript Kursu" - Bu açar, blogun başlığını (title) təyin edir və dəyəri "JavaScript Kursu"dur. "image": "images/javascript.jpeg" - Bu açar, bloga aid olan şəkil yolunu (image path) təyin edir və dəyəri "images/javascript.jpeg"dir. "is_active": False - Bu açar, blogun aktiv olub olmadığını təyin edir və dəyəri False (yanlış) olaraq təyin edilmişdir. "is_home": True - Bu açar, blogun ana səhifədə (home page) göstərilib göstərilməyəcəyini təyin edir və dəyəri True (doğru) olaraq təyin edilmişdir. "description": "Çox gözəl bir kurs" - Bu açar, blog haqqında bir təsvir (description) təyin edir və dəyəri "Çox gözəl bir kurs"dur. Yəni, bu kodu əlavə etdikdən sonra bir blogu təmsil edən bir lüğət yaranacaq və bu lüğət içərisində blogun ID-si, başlığı, şəkil yolu, aktivlik vəziyyəti, ana səhifədə göstərilmə vəziyyəti və təsviri kimi məlumatlar saxlanacaqdır.

#? 8) " ] " - Burda neylədik? Bu kod, Python dilində bir siyahının (list) sonunu təyin edir. Bu siyahı, "blogs" adlı bir açara aid olan dəyərdir və bu siyahının içərisində bir neçə lüğət (dictionary) var. Hər lüğət bir blogu təmsil edir və blogun ID-si, başlığı, şəkil yolu, aktivlik vəziyyəti, ana səhifədə göstərilmə vəziyyəti və təsviri kimi məlumatları ehtiva edir. Yəni, bu kodu əlavə etdikdən sonra "blogs" adlı açara aid olan siyahının sonu təyin edilmiş olacaqdır.

#? 9) " } " - Burda neylədik? Bu kod, Python dilində bir lüğətin (dictionary) sonunu təyin edir. Bu lüğət, "data" adlı bir dəyişənə təyin edilmişdir və bu lüğətin içərisində "blogs" adlı bir açar və ona aid olan bir siyahı dəyəri var. Bu siyahı, hər biri bir blogu təmsil edən bir neçə lüğətdən ibarətdir. Hər blog lüğəti, "id", "title", "image", "is_active", "is_home" və "description" kimi açarlara və onlara aid olan dəyərlərə malikdir. Yəni, bu kodu əlavə etdikdən sonra "data" adlı bir dəyişən yaranacaq və bu dəyişən içərisində bloglara aid məlumatları saxlayan bir lüğət olacaqdır.

#? 10) " def index(request): " - Burda neylədik? Bu kod, Python dilində bir funksiya (function) tanımlar. Bu funksiya, Django tətbiqinizdə bir görünüm (view) funksiyası olaraq istifadə ediləcəkdir. "def" açar sözü, bir funksiyanı təyin etmək (yaratmaq) üçün istifadə olunur. index isə bu funksiyanın adıdır və çox vaxt ana səhifə və ya başlanğıc səhifəsi üçün istifadə edilir. (request) hissəsi isə bu funksiyanın bir parametr qəbul etdiyini göstərir və bu parametr Django-nun HTTP sorğusunu (request) təmsil edir. Yəni, bu kodu əlavə etdikdən sonra index adlı bir funksiya təyin olunmuş olacaq və bu funksiya Django tətbiqinizdə bir view (görünüş) funksiyası kimi istifadə ediləcəkdir.

#? 11) " context = {"blogs": Blog.objects.filter(is_active=True, is_home=True)} " - Burda neylədik? Bu kod, Python dilində bir dəyişən (variable) olan "context" adlı bir lüğət (dictionary) yaradır. Bu lüğət, "blogs" adlı bir açar (key) və ona aid olan bir dəyər (value) ehtiva edir. Bu dəyər, "Blog" modelindəki qeydləri süzgəcdən keçirərək əldə edilir. "Blog.objects.filter(is_active=True, is_home=True)" kodu, "Blog" modelindəki qeydləri süzgəcdən keçirir və yalnız "is_active" sahəsi True (doğru) və "is_home" sahəsi True (doğru) olan qeydləri seçər. Bu o deməkdir ki, "context" adlı lüğətin içərisində "blogs" adlı açara aid olan dəyər, "Blog" modelindəki yalnız aktiv və ana səhifədə göstərilməli olan qeydləri ehtiva edən bir queryset olacaqdır. Yəni, bu kodu əlavə etdikdən sonra "context" adlı bir dəyişən yaranacaq və bu dəyişən içərisində yalnız aktiv və ana səhifədə göstərilməli olan bloglara aid məlumatları saxlayan bir lüğət olacaqdır.

#? 12) " return render(request, "templates_myapp/index.html", context) " - Burda neylədik? Bu kod, Django-nun "render" funksiyasını istifadə edərək bir HTTP cavabı (response) yaratır və göndərir. "render" funksiyası üç parametr qəbul edir: request - Bu parametr, Django-nun HTTP sorğusunu (request) təmsil edir. "templates_myapp/index.html" - Bu parametr, "render" ediləcək şablonun (template) yolunu göstərir. Bu nümunədə, "templates_myapp" adlı bir qovluğun içərisindəki "index.html" adlı bir şablon "render" ediləcəkdir. context - Bu parametr, "render" ediləcək şablona göndəriləcək məlumatları ehtiva edən bir lüğətdir (dictionary). Bu nümunədə, "context" adlı bir dəyişən içərisində "index" məlumatlarını saxlayan bir lüğət var və bu lüğət "render" ediləcək şablona göndəriləcəkdir. Yəni, bu kodu əlavə etdikdən sonra "index" funksiyası çağırıldığında, "templates_myapp/index.html" adlı şablon "render" ediləcək və bu şablona "context" adlı lüğətdəki "index" məlumatları göndəriləcəkdir. Nəticə olaraq, istifadəçiyə bu məlumatlarla doldurulmuş bir veb səhifəsi göstəriləcəkdir.

#? 13) " def blogs(request): " - Burda neylədik? Bu kod, Python dilində bir funksiya (function) tanımlar. Bu funksiya, Django tətbiqinizdə bir görünüm (view) funksiyası olaraq istifadə ediləcəkdir. "def" açar sözü, bir funksiyanı təyin etmək (yaratmaq) üçün istifadə olunur. blogs isə bu funksiyanın adıdır və çox vaxt ana səhifə və ya başlanğıc səhifəsi üçün istifadə edilir. (request) hissəsi isə bu funksiyanın bir parametr qəbul etdiyini göstərir və bu parametr Django-nun HTTP sorğusunu (request) təmsil edir. Yəni, bu kodu əlavə etdikdən sonra blogs adlı bir funksiya təyin olunmuş olacaq və bu funksiya Django tətbiqinizdə bir view (görünüş) funksiyası kimi istifadə ediləcəkdir.

#? 14) " context = {"blogs": Blog.objects.filter(is_active=True)} " - Burda neylədik? Bu kod, Python dilində bir dəyişən (variable) olan "context" adlı bir lüğət (dictionary) yaradır. Bu lüğət, "blogs" adlı bir açar (key) və ona aid olan bir dəyər (value) ehtiva edir. Bu dəyər, "Blog" modelinin "objects" menecerindən istifadə edilərək əldə edilmiş bir queryset-dir. "filter(is_active=True)" metodu, "Blog" modelindəki qeydləri filtreləyir və yalnız "is_active" sahəsi True olan qeydləri qaytarır. Yəni, bu kodu əlavə etdikdən sonra "context" adlı bir dəyişən yaranacaq və bu dəyişən içərisində "blogs" adlı açara aid olan dəyər, "Blog" modelindəki yalnız aktiv olan qeydləri saxlayan bir queryset olacaqdır.\
    
#? 15) " return render(request, "templates_myapp/blog.html", context) " - Burda neylədik? Bu kod, Django-nun "render" funksiyasını istifadə edərək bir HTTP cavabı (response) yaratır və göndərir. "render" funksiyası üç parametr qəbul edir: request - Bu parametr, Django-nun HTTP sorğusunu (request) təmsil edir. "templates_myapp/blog.html" - Bu parametr, "render" ediləcək şablonun (template) yolunu göstərir. Bu nümunədə, "templates_myapp" adlı bir qovluğun içərisindəki "blog.html" adlı bir şablon "render" ediləcəkdir. context - Bu parametr, "render" ediləcək şablona göndəriləcək məlumatları ehtiva edən bir lüğətdir (dictionary). Bu nümunədə, "context" adlı bir dəyişən içərisində "blog" məlumatlarını saxlayan bir lüğət var və bu lüğət "render" ediləcək şablona göndəriləcəkdir. Yəni, bu kodu əlavə etdikdən sonra "blog" funksiyası çağırıldığında, "templates_myapp/blog.html" adlı şablon "render" ediləcək və bu şablona "context" adlı lüğətdəki "blog" məlumatları göndəriləcəkdir. Nəticə olaraq, istifadəçiyə bu məlumatlarla doldurulmuş bir veb səhifəsi göstəriləcəkdir.

#? 16) " def blog_details(request, id): " - Burda neylədik? Bu kod, Python dilində bir funksiya (function) tanımlar. Bu funksiya, Django tətbiqinizdə bir görünüm (view) funksiyası olaraq istifadə ediləcəkdir. "def" açar sözü, bir funksiyanı təyin etmək (yaratmaq) üçün istifadə olunur. blog_details isə bu funksiyanın adıdır və çox vaxt bir blogun detalları səhifəsi üçün istifadə edilir. (request) hissəsi isə bu funksiyanın bir parametr qəbul etdiyini göstərir və bu parametr Django-nun HTTP sorğusunu (request) təmsil edir. id hissəsi isə bu funksiyanın ikinci bir parametr qəbul etdiyini göstərir və bu parametr URL-dəki dinamik bir hissəni təmsil edir. Yəni, bu kodu əlavə etdikdən sonra blog_details adlı bir funksiya təyin olunmuş olacaq və bu funksiya Django tətbiqinizdə bir view (görünüş) funksiyası kimi istifadə ediləcəkdir. Bu funksiya, URL-dəki dinamik id hissəsini qəbul edəcək və bu id-yə uyğun olan blogun detalları səhifəsini "render" edəcəkdir.

#? 17) " blog = Blog.objects.get(id=id) " - Burda neylədik? Bu kod, Django-nun ORM (Object-Relational Mapping) sistemini istifadə edərək "Blog" modelindəki bir qeydi əldə edir. "Blog.objects.get(id=id)" kodu, "Blog" modelindəki qeydləri süzgəcdən keçirir və yalnız "id" sahəsi parametr olaraq verilən id-yə bərabər olan qeydi qaytarır. Bu o deməkdir ki, bu kodu əlavə etdikdən sonra "blog" adlı bir dəyişən yaranacaq və bu dəyişən içərisində "Blog" modelindəki id sahəsi parametr olaraq verilən id-yə bərabər olan qeyd saxlanacaqdır. Yəni, bu kodu əlavə etdikdən sonra "blog" adlı bir dəyişən yaranacaq və bu dəyişən içərisində id sahəsi parametr olaraq verilən id-yə bərabər olan blogun məlumatları saxlanacaqdır.

#? 18) " return render(request, "templates_myapp/blog-details.html", { "blog": blog })" - Burda neylədik? Bu kod, Django-nun "render" funksiyasını istifadə edərək bir HTTP cavabı (response) yaratır və göndərir. "render" funksiyası üç parametr qəbul edir: request - Bu parametr, Django-nun HTTP sorğusunu (request) təmsil edir. "templates_myapp/blog-details.html" - Bu parametr, "render" ediləcək şablonun (template) yolunu göstərir. Bu nümunədə, "templates_myapp" adlı bir qovluğun içərisindəki "blog-details.html" adlı bir şablon "render" ediləcəkdir. { "blog": blog } - Bu parametr, "render" ediləcək şablona göndəriləcək məlumatları ehtiva edən bir lüğətdir (dictionary). Bu nümunədə, bir lüğət yaradılır və bu lüğətdə "blog" adlı açara aid olan dəyər, əvvəlki kodda əldə edilmiş olan "blog" adlı dəyişəndir. Yəni, bu kodu əlavə etdikdən sonra "blog_details" funksiyası çağırıldığında, "templates_myapp/blog-details.html" adlı şablon "render" ediləcək və bu şablona { "blog": blog } adlı lüğətdəki məlumatlar göndəriləcəkdir. Nəticə olaraq, istifadəçiyə bu məlumatlarla doldurulmuş bir veb səhifəsi göstəriləcəkdir.

#! "views.py" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 3) "_blog.html" adlı faylın içərisində aşağıdakı kodları yazırıq.

# {% load static %}

# <div class="card mb-3">
#     <div class="row">
#         <div class="col-md-3">
#             <img src="/static/images/{{ blog.image }}" alt="{{ blog.title }}" class="img-fluid">
#         </div>
#         <div class="col-md-9">
#             <div class="card-body">
#                 <a href="{% url 'blog details' blog.id %}">
#                 {{ blog.title }}
#                 </a>
#                 <p class="card-text">{{ blog.description }}</p>
#             </div>
#         </div>
#     </div>
# </div>

#? 1) " {% load static %} " - Burda neylədik? Bu kod, Django-nun statik fayllarını (static files) idarə etmək üçün istifadə olunan "static" adlı bir template tag kitabxanasını yükləyir. Bu, şablonunuzda statik faylları (məsələn, CSS, JavaScript, şəkillər) istifadə etmək üçün lazım olan bir addımdır.

#? 2) " <div class="card mb-3"> " - Burda neylədik? Bu kod, HTML-də bir kart (card) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card mb-3"" hissəsi isə bu bölmənin "bootstrap"un "card" sinifinə və "mb-3" sinfinə aid olduğunu göstərir. card sinfi bir kart komponenti yaratmaq üçün istifadə olunur və daxilindəki elementləri xüsusi bir stil (üslub) ilə göstərir. "mb-3" sinfi isə bu blokun (bölmənin) alt hissəsinə 3 vahidlik boşluq (margin-bottom) əlavə edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə xüsusi stilə malik bir kart görünəcək və bu kartın altında 3 vahidlik boşluq buraxılacaqdır.

#? 3) " <div class="row"> " - Burda neylədik? Bu kod, HTML-də bir sıra (row) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="row"" hissəsi isə bu bölmənin "bootstrap"un "row" sinifinə aid olduğunu göstərir. "row" sinifi, içərisindəki sütunların (columns) düzgün hizalanmasını təmin edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki sütunlar düzgün hizalanmış olacaqdır.

#? 4) " <div class="col-md-3"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-3"" hissəsi isə bu bölmənin "bootstrap"un "col-md-3" sinifinə aid olduğunu göstərir. "col-md-3" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 3 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 3 sütun olacaq şəkildə hizalanacaqdır.

#? 5) " <img src="/static/images/{{ blog.image }}" alt="{{ blog.title }}" class="img-fluid"> " - Burda neylədik? Bu kod, HTML-də bir şəkil (image) elementi yaratmaq üçün istifadə olunur. "img" teqi bir şəkil elementi yaratmaq üçün istifadə edilir. src atributu, görüntülənmək istənilən şəklin yolu qeyd olunur və burada /static/images/{{ blog.image }} ifadəsindən istifadə edilərək, Django-nun statik fayl idarəetmə sistemi vasitəsilə şəklin ünvanı (yolu) göstərilmişdir. alt atributu şəkil yüklənmədikdə və ya tapılmadıqda göstəriləcək alternativ mətni təyin edir və burada {{ blog.title }} ifadəsindən istifadə olunaraq şəklin başlığı alternativ mətn kimi qeyd edilmişdir. class="img-fluid" isə bu şəklin Bootstrap-ın "img-fluid" klassına aid olduğunu göstərir; bu klass şəklin eninin yerləşdiyi konteynerin eninə görə avtomatik tənzimlənməsini təmin edir. Yəni, bu kodu əlavə etdikdən sonra veb səhifənizdə {{ blog.image }} dəyişənindəki şəkil göstəriləcək, bu şəkil {{ blog.title }} dəyişənindəki başlıqla alternativ mətn kimi təyin olunacaq və şəkil yerləşdiyi konteynerin ölçüsünə görə avtomatik adaptiv (responsive) olacaqdır.

#? 5) " </div> " - Burda neylədik? "class"ı "col-md-3" olan "div" elementini bağladıq.

#? 6) " <div class="col-md-9"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-9"" hissəsi isə bu bölmənin "bootstrap"un "col-md-9" sinifinə aid olduğunu göstərir. "col-md-9" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 9 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 9 sütun olacaq şəkildə hizalanacaqdır.

#? 7) " <div class="card-body"> " - Burda neylədik? Bu kod, HTML-də bir kartın (card) içərisindəki məzmunu (content) yerləşdirmək üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card-body"" hissəsi isə bu bölmənin "bootstrap"un "card-body" sinifinə aid olduğunu göstərir. "card-body" sinifi, bir kartın içərisindəki məzmunu xüsusi bir stil (üslub) ilə göstərir və kartın əsas hissəsini təşkil edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdəki bu bölmə kartın içərisindəki məzmunu xüsusi bir stil ilə göstərəcəkdir.

#? 8) " <a href="{% url 'blog details' blog.id %}">{{ blog.title }}</a> " - Burda neylədik? Bu kod, HTML-də bir keçid (link) elementi yaratmaq üçün istifadə olunur. <a> teqi bir keçid yaratmaq üçün istifadə edilir. href atributu, keçidin hara yönləndiriləcəyini göstərir və burada Django-nun url şablon teqindən (template tag) istifadə edilərək 'blog details' adlı bir URL patterninə "blog.id" dəyişənini göndərir. {{ blog.title }} hissəsi isə keçidin görünən mətnini təyin edir və burada "blog.title" dəyişənindəki başlıq göstərilir. Yəni, bu kodu əlavə etdikdən sonra veb səhifənizdə "blog.title" dəyişənindəki başlığı göstərən bir keçid olacaq və bu keçid klikləndiyində "blog details" adlı URL patternine "blog.id" dəyişəni göndərilərək yönləndirmə ediləcəkdir.

#? 9) " <p class="card-text">{{ blog.description }}</p> " - Burda neylədik? Bu kod, HTML-də bir paragraf (paragraph) elementi  yaratmaq üçün istifadə olunur. "<p>"" teqi bir paraqraf yaratmaq üçün istifadə edilir. "class="card-text""" hissəsi isə bu paraqrafın Bootstrap-ın "card-text" klasına aid olduğunu göstərir, bu da paraqrafa kart daxilindəki mətn üçün xüsusi bir stil tətbiq edir. "{{ blog.description }}" hissəsi isə paraqrafın görünən mətnini təyin edir və burada "blog.description" dəyişənindəki açıqlama (təsvir) göstərilir. Yəni, bu kodu əlavə etdikdən sonra veb səhifənizdə "blog.description" dəyişənindəki açıqlamanı göstərən bir paraqraf olacaq və bu paraqraf "card-text" klasına aid olduğu üçün kart daxilindəki mətnə xüsusi bir stil tətbiq ediləcəkdir.

#? 10) " </div> " - Burda neylədik? "class"ı "card-body" olan "div" elementini bağladıq.

#? 11) " </div> " - Burda neylədik? "class"ı "col-md-9" olan "div" elementini bağladıq.

#? 12) " </div> " - Burda neylədik? "class"ı "row" olan "div" elementini bağladıq.

#? 13) " </div> " - Burda neylədik? "class"ı "card mb-3" olan "div" elementini bağladıq.

#! "_blog.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 4) "blog-details.html" adlı faylın içərisində aşağıdakı kodları yazırıq.

# {% block content %}

# <div class="container mt-3">
#     <div class="row">
#         <div class="col-3">

#             {% include 'partials/_categories.html' %}

#         </div>

#         <div class="col-9">

#         <div class="card mb-3">
#             <div class="row">
#                 <div class="col-md-3">
#                     <img src="/static/images/{{ blog.image }}" class="img-fluid rounded-start" alt="{{ blog.title }}">
#                 </div>
#                 <div class="col-md-9">
#                     <div class="card-body">
#                         <h5 class="card-title">
#                             {{ blog.title }}
#                         </h5>
#                         <p class="card-text">{{ blog.description }}</p>
#                     </div>
#                 </div>
#             </div>
#         </div>
#         </div>
#     </div>
# </div>

# {% endblock %}

#? 1) " {% block content %} " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir blokun (block) başlanğıcını göstərir. "content" adlı bir blok yaratırıq. Bu blok, alt şablonlarda doldurulacaq və fərqli məzmunlar göstərəcəkdir. Yəni bu kodu əlavə etdikdən sonra "index.html" adlı şablonda "content" adlı bir blokun başlanğıcını göstərmiş oluruq.

#? 2) " <div class="container mt-3"> " - Burda neylədik? Bu kod, HTML-də bir konteyner (container) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="container mt-3"" hissəsi isə bu bölmənin "bootstrap"un "container" sinifinə ve "mt-3" sinifinə aid olduğunu göstərir. "container" sinifi, içərisindəki məzmunu mərkəzləşdirir və genişliyini müəyyən bir maksimuma qədər məhdudlaşdırır. "mt-3" sinifi isə bu bölmənin üstündə 3 vahid boşluq (margin-top) əlavə edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki məzmun mərkəzləşdirilmiş və genişliyi müəyyən bir maksimuma qədər məhdudlaşdırılmış olacaqdır və bu bölmənin üstündə 3 vahid boşluq olacaqdır.

#? 3) " <div class="row"> " - Burda neylədik? Bu kod, HTML-də bir sıra (row) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="row"" hissəsi isə bu bölmənin "bootstrap"un "row" sinifinə aid olduğunu göstərir. "row" sinifi, içərisindəki sütunların (columns) düzgün hizalanmasını təmin edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki sütunlar düzgün hizalanmış olacaqdır.

#? 4) " <div class="col-3"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-3"" hissəsi isə bu bölmənin "bootstrap"un "col-3" sinifinə aid olduğunu göstərir. "col-3" sinifi, bu sütunun genişliyinin 12 sütunlu bir ızgarada (grid) 3 sütun genişliyində olduğunu göstərir. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə, 12 sütunlu bir ızgarada 3 sütun genişliyində olacaqdır.

#? 5) " {% include 'partials/_categories.html' %} " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir şablonu daxil etmək (include) üçün istifadə olunur. "{% include 'partials/_categories.html' %}" hissəsi, "partials" adlı qovluğun içərisindəki "_categories.html" adlı şablonu cari şablona daxil edər. Yəni bu kodu əlavə etdikdən sonra "base.html" adlı şablonda "partials/_categories.html" adlı şablonun içərisindəki kodlar işlənəcək və nəticədə "base.html" adlı şablonda "partials/_categories.html" adlı şablonun içərisindəki kodlar görünəcəkdir.

#? 6) " </div> " - Burda neylədik? "class"ı "col-3" olan "div" elementini bağladıq.

#? 7) " <div class="col-9"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-9"" hissəsi isə bu bölmənin "bootstrap"un "col-9" sinifinə aid olduğunu göstərir. "col-9" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sisteminde 9 sütun genişliyində olduğunu göstərir. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə genişliyi 9 sütun olacaqdır.

#? 8) " <div class="card mb-3"> " - Burda neylədik? Bu kod, HTML-də bir kart (card) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card mb-3"" hissəsi isə bu bölmənin "bootstrap"un "card" sinifinə və "mb-3" sinfinə aid olduğunu göstərir. card sinfi bir kart komponenti yaratmaq üçün istifadə olunur və daxilindəki elementləri xüsusi bir stil (üslub) ilə göstərir. "mb-3" sinfi isə bu blokun (bölmənin) alt hissəsinə 3 vahidlik boşluq (margin-bottom) əlavə edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə xüsusi stilə malik bir kart görünəcək və bu kartın altında 3 vahidlik boşluq buraxılacaqdır.

#? 9) " <div class="row"> " - Burda neylədik? Bu kod, HTML-də bir sıra (row) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="row"" hissəsi isə bu bölmənin "bootstrap"un "row" sinifinə aid olduğunu göstərir. "row" sinifi, içərisindəki sütunların (columns) düzgün hizalanmasını təmin edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki sütunlar düzgün hizalanmış olacaqdır.

#? 10) " <div class="col-md-3"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-3"" hissəsi isə bu bölmənin "bootstrap"un "col-md-3" sinifinə aid olduğunu göstərir. "col-md-3" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 3 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 3 sütun olacaq şəkildə hizalanacaqdır.

#? 11) " <img src="/static/images/{{ blog.image }}" class="img-fluid rounded-start" alt="{{ blog.title }}"> " - Burda neylədik? Bu kod, HTML-də bir şəkil (image) elementi yaratmaq üçün istifadə olunur. <img> teqi bir şəkil elementi yaratmaq üçün istifadə edilir. src atributu nümayiş etdirilmək istənilən şəklin yolunu qeyd edir və burada /static/images/{{ blog.image }} ifadəsindən istifadə edilərək, Django-nun statik fayl idarəetmə sistemi vasitəsilə şəklin ünvanı (yolu) göstərilmişdir. class="img-fluid rounded-start" isə bu şəklin Bootstrap-ın "img-fluid" və "rounded-start" klasslarına aid olduğunu göstərir; "img-fluid" klassı şəklin eninin yerləşdiyi konteynerin eninə görə avtomatik tənzimlənməsini təmin edərkən, "rounded-start" klassı isə şəklin sol tərəfinin yuvarlaqlaşdırılmış kənarlarla görünməsini təmin edir. alt atributu şəkil yüklənmədikdə və ya tapılmadıqda göstəriləcək alternativ mətni təyin edir və burada {{ blog.title }} ifadəsindən istifadə olunaraq şəklin başlığı alternativ mətn kimi qeyd edilmişdir. Yəni, bu kodu əlavə etdikdən sonra veb səhifənizdə {{ blog.image }} dəyişənindəki şəkil göstəriləcək, bu şəkil {{ blog.title }} dəyişənindəki başlıqla alternativ mətn kimi təyin olunacaq, şəkil yerləşdiyi konteynerin ölçüsünə görə avtomatik adaptiv (responsive) olacaq və sol tərəfi yuvarlaqlaşdırılmış kənarlarla görünəcəkdir.

#? 12) " </div> " - Burda neylədik? "class"ı "col-md-3" olan "div" elementini bağladıq.

#? 13) " <div class="col-md-9"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-9"" hissəsi isə bu bölmənin "bootstrap"un "col-md-9" sinifinə aid olduğunu göstərir. "col-md-9" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 9 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 9 sütun olacaq şəkildə hizalanacaqdır.

#? 14) " <div class="card-body"> " - Burda neylədik? Bu kod, HTML-də bir kartın (card) içərisindəki məzmunu (content) yerləşdirmək üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card-body"" hissəsi isə bu bölmənin "bootstrap"un "card-body" sinifinə aid olduğunu göstərir. "card-body" sinifi, bir kartın içərisindəki məzmunu xüsusi bir stil (üslub) ilə göstərir və kartın əsas hissəsini təşkil edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdəki bu bölmə kartın içərisindəki məzmunu xüsusi bir stil ilə göstərəcəkdir.

#? 15) " <h5 class="card-title">{{ blog.title }}</h5> " - Burda neylədik? Bu kod, HTML-də bir başlıq (heading) elementi yaratmaq üçün istifadə olunur. <h5> teqi HTML-də bir başlıq səviyyəsini bildirir və burada card-title klasına sahib bir başlıq yaradılmışdır. {{ blog.title }} ifadəsi isə Django-nun şablon dilində (template language) bir dəyişəni təmsil edir və bu dəyişənin dəyəri blog.title olaraq qeyd olunmuşdur. Yəni, bu kodu əlavə etdikdən sonra veb səhifənizdə blog.title dəyişəninin dəyəri card-title klasına sahib bir başlıq kimi görüntülənəcəkdir.

#? 16) " <p class="card-text">{{ blog.description }}</p> " - Burda neylədik? Bu kod, HTML-də bir paragraf (paragraph) elementi  yaratmaq üçün istifadə olunur. "<p>"" teqi bir paraqraf yaratmaq üçün istifadə edilir. "class="card-text""" hissəsi isə bu paraqrafın Bootstrap-ın "card-text" klasına aid olduğunu göstərir, bu da paraqrafa kart daxilindəki mətn üçün xüsusi bir stil tətbiq edir. "{{ blog.description }}" hissəsi isə paraqrafın görünən mətnini təyin edir və burada "blog.description" dəyişənindəki açıqlama (təsvir) göstərilir. Yəni, bu kodu əlavə etdikdən sonra veb səhifənizdə "blog.description" dəyişənindəki açıqlamanı göstərən bir paraqraf olacaq və bu paraqraf "card-text" klasına aid olduğu üçün kart daxilindəki mətnə xüsusi bir stil tətbiq ediləcəkdir.

#? 17) " </div> " - Burda neylədik? "class"ı "card-body" olan "div" elementini bağladıq.

#? 18) " </div> " - Burda neylədik? "class"ı "col-md-9" olan "div" elementini bağladıq.

#? 19) " </div> " - Burda neylədik? "class"ı "row" olan "div" elementini bağladıq.

#? 20) " </div> " - Burda neylədik? "class"ı "card mb-3" olan "div" elementini bağladıq.

#? 21) " </div> " - Burda neylədik? "class"ı "col-9" olan "div" elementini bağladıq.

#? 22) " </div> " - Burda neylədik? "class"ı "row" olan "div" elementini bağladıq.

#? 23) " </div> " - Burda neylədik? "class"ı "container mt-3" olan "div" elementini bağladıq.

#? 24) " {% endblock %} " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir blokun (block) sonunu göstərir. "content" adlı blokun sonunu göstərmiş oluruq. Yəni bu kodu əlavə etdikdən sonra "index.html" adlı şablonda "content" adlı blokun sonunu göstərmiş oluruq.

#! "blog-details.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 5) Ana səhifədə və "blog" səhifəsində "card"ların hamısı görünməsin deyə "DB Browser (SQLite)" proqramında bəzi kartların "is_active" və "is_home" sahələrini "False" (yanlış) olaraq dəyişdiririk. Yəni "1"dən (doğrudan) çevirib eliyəcəyik "0" (səhv) edirik. Bu o deməkdir ki, bu kartlar ana səhifədə və "blog" səhifəsində görünməyəcəkdir. Yəni, bu kartların "is_active" və "is_home" sahələrini "False" olaraq dəyişdirdikdən sonra, bu kartlar ana səhifədə və "blog" səhifəsində görünməyəcəkdir.

#^ 1) Onun üçün "DB Browser (SQLite)" proqramını açırıq.
#^ 2) "DB Browser (SQLite)" proqramında "Open Database" düyməsinə klikləyirik.
#^ 3) Açılan pəncərədə "myproject" adlı qovluğun içərisində "db.sqlite3" adlı bir fayl var. O faylı seçirik və "Open" düyməsinə klikləyirik.
#^ 5) "myapp_blog" cədvəlində üzərinə gəlib sağ kliklədikdə "Browse Data" seçimini seçirik və bu cədvəldə "id", "title", "image", "description", "is_active" və "is_home" adlı sütunlar görsənəcəkdir və o sütunlar da isə "id"nin altında "1", "title"ın altında "Tam Veb Proqramlaşdırma Kursu", "image"ın altında "all.jpeg", "description"ın altında "Çox gözəl bir kurs", "is_active"ın altında "1" və "is_home"un altında isə "1" yazıldığını görsənəcəkdir. Bu o deməkdir ki, biz uğurla yeni bir qeyd əlavə etmişik və bu qeyd verilənlər bazasında saxlanılmışdır. Bu nümunənin "id" sahəsi avtomatik olaraq 1 olaraq təyin edilmişdir, çünki bu bizim ilk qeydimizdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunənin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğun gəlir.
#^ 6) Onun üçün "Tam Veb Proqramlaşdırma Kursu" adlı qeydin "is_active" hissəsinin altında yazılan "1"ə klik edirik. O zaman sağ tərəfdə açılan pəncərədə "1" "1" yazılan yerdə ikinci "1" rəqəmini "0" (səhv) edirik və "Apply" düyməsinə klikləyirik. O zaman "is_active" sahəsi "0" (səhv) olaraq dəyişəcəkdir.
#^ 7) Daha sonra "Python kursu" adlı qeydin "is_home" hissəsinin altında yazılan "1"ə klik edirik. O zaman sağ tərəfdə açılan pəncərədə "1" "1" yazılan yerdə ikinci "1" rəqəmini "0" (səhv) edirik və "Apply" düyməsinə klikləyirik. O zaman "is_home" sahəsi "0" (səhv) olaraq dəyişəcəkdir.
#^ 8) Bu dəyişiklikləri yadda saxlamaq üçün yuxarıda yazılan "Write Changes" düyməsinə klikləyirik. O zaman bu dəyişikliklər verilənlər bazasında saxlanacaqdır.


# *******************************


#? 6) Biz bu dəfə "link"in sonuna "admin" əlavə edərək birbaşa "admin" panelinə daxil olacayıq.

#^ 1) Admin panelinə daxil olmaq üçün "link"də belə yazacayıq: 
#* http://127.0.0.1:8000/admin/
#^ Belə yazdıqdan sonra "Enter" düyməsinə kliklədikdə, "admin" panelinə daxil olacağıq və burada istifadəçi adı və şifrə tələb olunacaqdır. 
#^ 2) "shell" ilə istifadəçi adı və şifrə yaradaq. 
#^ 3) Daha sonra "createsuperuser" əmri ilə superuser (yəni admin istifadəçi) yaradaq. Bunun üçün aşağıdakı əmri yazırıq.
#* python manage.py createsuperuser
#^ Belə yazdıqda "Username (leave blank to use 'quliyev'):" çıxacaq və burada istifadəçi adını daxil edirik. Məsələn, "admin" yazırıq və "Enter" düyməsinə klikləyirik. Daha sonra "Email address:" çıxacaq və burada email ünvanını daxil edirik. Məsələn, "vquluyev274@gmail.com" yazırıq və "Enter" düyməsinə klikləyirik. Daha sonra "Password:" çıxacaq və burada şifrəni daxil edirik. Məsələn, "vusal123" yazırıq və "Enter" düyməsinə klikləyirik. Daha sonra "Password (again):" çıxacaq və burada şifrəni təkrar daxil edirik. Məsələn, "vusal123" yazırıq və "Enter" düyməsinə klikləyirik. "Superuser created successfully." mesajı çıxacaq və bu o deməkdir ki, superuser (admin istifadəçi) uğurla yaradılmışdır deməkdir.
#^ 4) Daha sonra səhifəni yeniləyirik və "admin" panelinə daxil olmaq üçün istifadəçi adı və şifrəni daxil edirik. Məsələn, istifadəçi adı "admin" və şifrə "vusal123" yazırıq və "Enter" düyməsinə kliklədikdə, "admin" panelinə daxil olacağıq.

#? 7) "urls.py" adlı faylın içərisində aşağıdakı kodları yazırıq.

# admin.site.site_url = '/user/'

#? 1) " admin.site.site_url = '/user/' " - Burda neylədik? Bu kod, Django-nun admin panelindəki "site_url" atributunu dəyişdirir. "admin.site.site_url" ifadəsi, Django-nun admin panelinin əsas URL'sini təmsil edir. Bu kodu əlavə etdikdən sonra, admin panelindəki "site_url" "/user/" olaraq dəyişəcəkdir. Yəni, bu kodu əlavə etdikdən sonra admin panelindəki "site_url" "/user/" olacaqdır.

#! "urls.py" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#^ 5) Açılan admin səhifəsində "VIEW SITE" adlı bir keçid (link) görsənəcəkdir. Bu keçidə kliklədikdə bizim elədiyimiz proyekt səhifəsi açılacaqdır.
#^ 6) "Users" keçidinə kliklədikdə, "Users" adlı bir səhifə açılacaqdır və burada "admin" adlı istifadəçi görsənəcəkdir. Bu o deməkdir ki, biz uğurla superuser (admin istifadəçi) yaratmışıq və bu istifadəçi admin panelində görsənir.
#^ 7) "ADD USER" deyərək yeni bir istifadəçi əlavə edə bilərik. "ADD USER" keçidinə kliklədikdə, yeni bir səhifə açılacaqdır və burada yeni istifadəçi məlumatlarını daxil edə bilərik. Məsələn, "Username" sahəsinə "Vüsal", "Password" sahəsinə "vusal123", "Password (again)" sahəsinə isə "vusal123" yazırıq və "SAVE" düyməsinə kliklədikdə, yeni bir istifadəçi yaradılacaqdır və bu istifadəçi admin panelində görsənəcəkdir.
#^ 8) Bu dəfə yenidən biz "Users" hissəsinə kliklədikdə, "Vüsal" və "admin" adlı iki istifadəçi görsənəcəkdir. Bu o deməkdir ki, biz uğurla yeni bir istifadəçi əlavə etmişik və bu istifadəçi admin panelində görsənir və "Vüsal" yazılan xananın sonunda "STAFF STATUS" yazısı görsənəcəkdir və o xananın altında "x" işarəsi olacaqdır. Bu o deməkdir ki, "Vüsal" adlı istifadəçi ilə proyektə giriş edə bilərik amma "admin panel"inə daxil ola bilmərik.

#* Bunları yazaraq biz "admin paneli"ni gördük və burada yeni istifadəçi yaratmağı öyrəndik. Bundan sonra dərslərimizdə "admin paneli"ndə digər funksiyaları da öyrənəcəyik. 


# *******************************


#& 25) Öncə "Blog" və "Category"lərin "admin" səhifəsinə əlavə edilməsini görək.

#^ 1) Bunları yazmamışdan öncə "base.html"da " <!-- & 9) Öncə yaratdığımız ana qovluq olan "myproject" adlı qovluğun içərisində "templates" adlı bir qovluq yaratmalıyıq. --> " bu hissəyə aid olanı deaktiv edirik. Amma " {% block content %} {% endblock %} " bu hissəni saxlayırıq hələki silmirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 2) Daha sonra "index.html"da " <!--& 12) Bu dəfə ana qovluq olan "myproject" adlı qovluğun içərisində yox bu çölündə "static" adlı bir qovluq yaradaq səhifələrin arxa-fon rəngini dəyişək va ana səhifəyə yəni "index.html"a ordan bir şəkil əlavə edək. --> " və " <!--& 13) Hər bir səhifənin özünə bir "css" faylı əlavə edək. --> " bu hissəyə aid olanı deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 3) Ardınca "myproject" adlı əsas qovluğun içərisində "myapp" adlı qovluğun içərisində olan "templates" adlı bir qovluq var idi. Bu qovluğun içərisində "templates_myapp" adlı bir qovluq var idi. Bu qovluğun içərisində isə "css" adlı bir qovluq var idi. Bu qovluğun içərisində "home.css" adlı bir fayl var. O faylında " /*& 13) Hər bir səhifənin özünə bir "css" faylı əlavə edək. */ " u hissəyə aid olanı deaktiv edirik. Yəni ümumi deaktiv edirik elə. (Bunları keçən dərs deaktiv etmişdik)

#^ 4) "base.html"da " <!--& 15) Bootstrap ile Dizayn verərək səhifəmizi gözəlləşdirək. --> " bu hissəyə aid olan "navbar"ı deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 5) "base.html"da " <!--& 15) Bootstrap ile Dizayn verərək səhifəmizi gözəlləşdirək. --> " bu hissəyə aid olan "list-group"u deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 6) "base.html"da " <!--& 15) Bootstrap ile Dizayn verərək səhifəmizi gözəlləşdirək. --> " bu hissəyə aid olan "card mb-3"lərin hamısın deaktiv edirik. Yalnız bir "card mb-3"ü kopyalayırıq. (Bunları keçən dərs deaktiv etmişdik)

#^ 7) "base.html"da " <!--& 16) Partial Templates ilə işləmək. --> " bu hissəyə aid olan "includ"u deaktiv edirik. Yəni " {% include 'partials/_navbar.html' %} " bu kodu deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 8) "base.html"da "class"ı "container" olana aid hərşeyi deaktiv edirik. Yəni " <div class="container"> "in içində olan hərşeyi deaktiv edirik. (Bunları keçən dərs deaktiv etmişdik)

#^ 9) "base.html"da olan bütün " {% block content %} {% endblock %} " bunları silirik. Yəni "base.html"da " {% block content %} {% endblock %} " bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 10) "base.html"da "  <!--& 16) Partial Templates ilə işləmək. --> " bu hissəyə aid olan "{% include 'templates_myapp/partials/_blog.html' %}" bunların hamısın sildik. Yəni "base.html"da "{% include 'templates_myapp/partials/_blog.html' %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 11) "index.html"da "{% block content %}" və ondan bir qədər aşağıda olan "{% endblock %}" silirik. Yəni "index.html"da "{% block content %}" və "{% endblock %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs silmişdik)

#^ 12) "blog.html"da "{% block content %}" və "{% endblock %}" silirik. Yəni "index.html"da "{% block content %}" və "{% endblock %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs silmişdik)

#^ 13) "blog.html"da "{% block content %} <h1>Blogs Details {{ id }}</h1> {% endblock %}" silirik. Yəni "index.html"da "{% block content %} <h1>Blogs Details {{ id }}</h1> {% endblock %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır.  (Bunları keçən dərs silmişdik)

#^ 14) "index.html" faylının içində <!--& 17) Bu dəfə hər səhifəyə özəl olsun. Yəni biraz daha dinamik hala gətirək. -->" bu hissəyə aid olan "{% include 'templates_myapp/partials/_blog.html' %}" bunların hamısın sildik. Yəni "index.html"da "{% include 'templates_myapp/partials/_blog.html' %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 15) "blog.html" faylının içində <!--& 17) Bu dəfə hər səhifəyə özəl olsun. Yəni biraz daha dinamik hala gətirək. -->" bu hissəyə aid olan "{% include 'templates_myapp/partials/_blog.html' %}" bunların hamısın sildik. Yəni "blog.html"da "{% include 'templates_myapp/partials/_blog.html' %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 16) "views.py" adlı faylın içindəki " #& 8) " bu hissəyə aid olan bütün kodları silirik. Yəni "views.py"da " #& 8) " bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır.

#^ 17) "index.html" faylınını içində "<!--& 18) Page Links -->" bu hissəyə aid olan "{% for i in "xxxx" %} {% include 'templates_myapp/partials/_blog.html' %} {% endfor %}" bu kodu silirik. Yəni "index.html"da "{% for i in "xxxx" %} {% include 'templates_myapp/partials/_blog.html' %} {% endfor %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır.

#^ 18) "blog.html" faylınını içində "<!--& 18) Page Links -->" bu hissəyə aid olan "{% for i in "xxxx" %} {% include 'templates_myapp/partials/_blog.html' %} {% endfor %}" bu kodu silirik. Yəni "blog.html"da "{% for i in "xxxx" %} {% include 'templates_myapp/partials/_blog.html' %} {% endfor %}" bu kodu silirik. Deaktiv etdikdə belə problem yaradır. (Bunları keçən dərs deaktiv etmişdik)

#^ 19) "_blog.html" faylının içindəki "<!--& 18) Page Links -->" bu hissəyə aid olan bütün kodları silirik. Yəni "_blog.html"da "<!--& 18) Page Links -->" bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır. 

#^ 20) "views.py" adlı faylın içindəki " #& 19) " bu hissəyə aid olan bütün kodları silirik. Yəni "views.py"da " #& 8) " bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır.

#^ 21) "blog-details.html" adlı faylın içindəki " <!--& 17) Bu dəfə hər səhifəyə özəl olsun. Yəni biraz daha dinamik hala gətirək. --> " bu hissəyə aid olan bütün kodları silirik. Yəni "blog-details.html"da " <!--& 17) Bu dəfə hər səhifəyə özəl olsun. Yəni biraz daha dinamik hala gətirək. --> " bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır.

#^ 22) "blog-details.html" adlı faylın içindəki " {% extends "base.html" %} " bunu ən başa aldıq.

#^ 23) "views.py" adlı faylın içindəki " #& 20) " bu hissəyə aid olan bütün kodları silirik. Yəni "views.py"da " #& 20) " bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır.

#^ 24) "_blog.html" faylının içindəki "<!--& 19) Dinamik Məlumatla Çalışma. -->" bu hissəyə aid olan bütün kodları deaktiv edirik. Yəni "_blog.html"da "<!--& 19) Dinamik Məlumatla Çalışma. -->" bu hissəyə aid olan bütün kodları deaktiv edirik. 

#^ 25) "blog-details.html" faylının içindəki "Blog Detalının Göstərilməsi." bu hissəyə aid olan bütün kodları silirik. Yəni "_blog.html"da "Blog Detalının Göstərilməsi." bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır.

#^ 26) "admin.py" faylınının içindəki "#& 25) Öncə "Blog" və "Category"lərin "admin" səhifəsinə əlavə edilməsini görək." hissəsinə aid olan hissəni deaktiv edirik. Yəni "admin.py"da "#& 25) Öncə "Blog" və "Category"lərin "admin" səhifəsinə əlavə edilməsini görək." bu hissəyə aid olan kodları deaktiv edirik.

#^ 27) "models.py" faylının içindəki "#& 27) Blog SlugField." bunu edəndə "#& 20) Blog Detalının Göstərilməsi." bu hissəyə aid olan bütün kodları deaktiv edirik. Yəni "models.py"da "#& 20) Blog Detalının Göstərilməsi." bu hissəyə aid olan bütün kodları deaktiv edirik.

#^ 28) "models.py" faylının içindəki "#& 28) "NULL" dəyərlərini doldurmaq." bunu edəndə "#& 27) Blog SlugField." bu hissəyə aid olan bütün kodları deaktiv edirik. Yəni "models.py"da "#& 27) Blog SlugField." bu hissəyə aid olan bütün kodları deaktiv edirik.

#^ 29) "models.py" faylının içindəki "#& 29) Yeni bir "migration" yaradaq və yeni kurslar əlavə edək. Həmçinin "NULL" dəyərlərini "yalnız oxuna bilən" (read-only) edək." bunu edəndə "#& 28) "NULL" dəyərlərini doldurmaq." bu hissəyə aid olan bütün kodları deaktiv edirik. Yəni "models.py"da "#& 28) "NULL" dəyərlərini doldurmaq." bu hissəyə aid olan bütün kodları deaktiv edirik.

#^ 30) "admin.py" faylının içindəki "#& 29) Yeni bir "migration" yaradaq və yeni kurslar əlavə edək. Həmçinin "NULL" dəyərlərini "yalnız oxuna bilən" (read-only) edək." bunu edəndə "#& 26) İndi isə "admin" panelində "Blog" modelinə daxil olaraq yeni bir qeyd əlavə edək. Yəni özəlləşdirilmiş bir "class" sinif əlavə edib, təməl "class"ı sinifi istifadə edib üzərinə ekstra elemetlər əlavə edək. Həmçinin "list_display" sahəsi əlavə edək ki, "admin" panelində "Blog" modelindəki qeydlərin hansı sahələrinin görsənəcəyini təyin edək. Əlavə olaraq "list_editable" sahəsi əlavə edək ki, "admin" panelində "Blog" modelindəki qeydlərin hansı sahələrinin redaktə edilə biləcəyini təyin edək. Son olaraq isə "search_fields" sahəsi əlavə edək ki, "admin" panelində "Blog" modelindəki qeydlərin hansı sahələrinə görə axtarış edilə biləcəyini təyin edək." bu hissəyə aid olan bütün kodları deaktiv edirik. Yəni "admin.py"də "#& 26) İndi isə "admin" panelində "Blog" modelinə daxil olaraq yeni bir qeyd əlavə edək. Yəni özəlləşdirilmiş bir "class" sinif əlavə edib, təməl "class"ı sinifi istifadə edib üzərinə ekstra elemetlər əlavə edək. Həmçinin "list_display" sahəsi əlavə edək ki, "admin" panelində "Blog" modelindəki qeydlərin hansı sahələrinin görsənəcəyini təyin edək. Əlavə olaraq "list_editable" sahəsi əlavə edək ki, "admin" panelində "Blog" modelindəki qeydlərin hansı sahələrinin redaktə edilə biləcəyini təyin edək. Son olaraq isə "search_fields" sahəsi əlavə edək ki, "admin" panelində "Blog" modelindəki qeydlərin hansı sahələrinə görə axtarış edilə biləcəyini təyin edək." bu hissəyə aid olan bütün kodları deaktiv edirik.

#^ 31) "models.py" faylının içindəki "#& 30) Category SlugField." bunu edəndə "#& 29) "Yeni bir "migration" yaradaq və yeni kurslar əlavə edək. Həmçinin "NULL" dəyərlərini "yalnız oxuna bilən" (read-only) edək." bu hissə də "class Category" hissəsinə aid olan hissəni deaktiv edirik. Yəni "models.py"da "#& 29) "Yeni bir "migration" yaradaq və yeni kurslar əlavə edək. Həmçinin "NULL" dəyərlərini "yalnız oxuna bilən" (read-only) edək." bu hissəyə aid olan bütün kodları deaktiv edirik.

#^ 32) "models.py" faylının içindəki "#& 31) Yeni bir "migration" yaradaq və yeni kurslar əlavə edək." bunu edəndə "#& 30) Category SlugField." bu hissəyə aid olan bütün kodları deaktiv edirik. Yəni "models.py"da "#& 30) Category SlugField." bu hissəyə aid olan bütün kodları deaktiv edirik.

#^ 33) "urls.py" faylının içindəki "#& 32) Slug ilə Blog Detalının Alınması." bunu edəndə "#& 18) Page Links" bu hissəyə aid olan bütün kodları deaktiv edirik. Yəni "urls.py"da "#& 18) Page Links" bu hissəyə aid olan bütün kodları deaktiv edirik.

#^ 34) "views.py" faylının içindəki "#& 32) Slug ilə Blog Detalının Alınması." bunu edəndə "#& 24) Qeyd Siyahılama" bu hissəyə aid olan bütün kodları deaktiv edirik. Yəni "views.py"da "#& 24) Qeyd Siyahılama" bu hissəyə aid olan bütün kodları deaktiv edirik.

#^ 35) "_blog.html" faylının içindəki "<!--& 32) Slug ilə Blog Detalının Alınması. -->" bunu edəndə "& 24) Qeyd Siyahılama" bu hissəyə aid olan bütün kodları deaktiv edirik. Yəni "views.py"da "& 24) Qeyd Siyahılama" bu hissəyə aid olan bütün kodları deaktiv edirik.

#^ 36) "models.py" faylının içindəki "#& 33) İmage Uploads." bunu edəndə "#& 29) Yeni bir "migration" yaradaq və yeni kurslar əlavə edək. Həmçinin "NULL" dəyərlərini "yalnız oxuna bilən" (read-only) edək." bu hissəyə aid olan bütün kodları deaktiv edirik. Yəni "models.py"da "#& 29) Yeni bir "migration" yaradaq və yeni kurslar əlavə edək. Həmçinin "NULL" dəyərlərini "yalnız oxuna bilən" (read-only) edək." bu hissəyə aid olan bütün kodları deaktiv edirik.

#^ 37) "urls.py" faylının içindəki "#& 33) İmage Uploads." bunu edəndə "#& 7) Öncə yaratdığımız ana qovluq olan "myproject" adlı qovluğun içərisində "myapp" adlı qovluğun içərisində "templates" adlı bir qovluq yaratmalıyıq." bu hissəyə aid olan bütün kodları deaktiv edirik. Yəni "urls.py"da "#& 7) Öncə yaratdığımız ana qovluq olan "myproject" adlı qovluğun içərisində "myapp" adlı qovluğun içərisində "templates" adlı bir qovluq yaratmalıyıq." bu hissəyə aid olan bütün kodları deaktiv edirik.

#^ 38) "_blog.html" faylının içindəki "<!--& 33) İmage Uploads. -->" bunu edəndə "<!--& 32) Slug ilə Blog Detalının Alınması. -->" bu hissəyə aid olan bütün kodları deaktiv edirik. Yəni "_blog.html"da "<!--& 32) Slug ilə Blog Detalının Alınması. -->" bu hissəyə aid olan bütün kodları deaktiv edirik.

#^ 39) "blog-details.html" faylının içindəki "<!--& 33) İmage Uploads. -->"  bunu edəndə "<!--& 24) Qeyd Siyahılama -->" bu hissəyə aid olan bütün kodları silirik. Yəni "blog-details.html"da "<!--& 24) Qeyd Siyahılama -->" bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır.

#^ 40) "models.py" faylının içindəki "#& 34) Html Editor." bunu edəndə "#& 33) İmage Uploads." bu hissəyə aid olan bütün kodları deaktiv edirik. Yəni "models.py"da "#& 33) İmage Uploads." bu hissəyə aid olan bütün kodları deaktiv edirik.

#^ 41) "_blog.html" faylının içindəki "<!--& 34) Html Editor. -->" bunu edəndə "<!--& 33) İmage Uploads. -->" bu hissəyə aid olan bütün kodları deaktiv edirik. Yəni "_blog.html"da "<!--& 33) İmage Uploads. -->" bu hissəyə aid olan bütün kodları deaktiv edirik.

#^ 42) "blog-details.html" faylının içindəki "<!--& 34) Html Editor. -->" bunu edəndə "<!--& 33) İmage Uploads. -->" bu hissəyə aid olan bütün kodları silirik. Yəni "blog-details.html"da "<!--& 33) İmage Uploads. -->" bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır.

#^ 43) "views.py" faylının içindəki "#& 35) Dinamik Kateqoriya Menyusu." bunu edəndə "#& 32) Slug ilə Blog Detalının Alınması." bu hissəyə aid olan bütün kodları deaktiv edirik. Yəni "views.py"da "#& 32) Slug ilə Blog Detalının Alınması." bu hissəyə aid olan bütün kodları deaktiv edirik.

#^ 44) "_categories.html" faylının içindəki "<!--& 35) Dinamik Kateqoriya Menyusu. -->" bunu edəndə "<!--& 16) Partial Templates ilə işləmək. -->" bu hissəyə aid olan bütün kodları deaktiv edirik. Yəni "_categories.html"da "<!--& 16) Partial Templates ilə işləmək. -->" bu hissəyə aid olan bütün kodları deaktiv edirik.

#^ 45) "urls.py" faylının içindəki "#& 35) Dinamik Kateqoriya Menyusu." bunu edəndə "#& 32) Slug ilə Blog Detalının Alınması." bu hissəyə aid olan bütün kodları deaktiv edirik. Yəni "urls.py"da "#& 32) Slug ilə Blog Detalının Alınması." bu hissəyə aid olan bütün kodları deaktiv edirik.

#^ 46) "models.py" faylının içindəki "#& 36) Many To One Münasibət Tipi." bunu edəndə "#& 31) Yeni bir "migration" yaradaq və yeni kurslar əlavə edək." bunu və "#& 34) Html Editor." bu hissəyə aid olan bütün kodları deaktiv edirik. Yəni "models.py"da "#& 31) Yeni bir "migration" bu hissəyə və "#& 34) Html Editor." bu hissəyə aid olan bütün kodları deaktiv edirik.

#^ 47) "admin.py" faylının içindəki "#& 37) Kateqoriyaya Görə Blog Filtrləmə." bunu edəndə "#& 29) Yeni bir "migration" yaradaq və yeni kurslar əlavə edək. Həmçinin "NULL" dəyərlərini "yalnız oxuna bilən" (read-only) edək." bu hissəyə aid olan bütün kodları deaktiv edirik. Yəni "admin.py"da "#& 29) Yeni bir "migration" yaradaq və yeni kurslar əlavə edək. Həmçinin "NULL" dəyərlərini "yalnız oxuna bilən" (read-only) edək." bu hissəyə aid olan bütün kodları deaktiv edirik.

#^ 48) "views.py" faylının içindəki "#& 37) Kateqoriyaya Görə Blog Filtrləmə." bunu edəndə "#& 35) Dinamik Kateqoriya Menyusu." bu hissəyə aid olan bütün kodları deaktiv edirik. Yəni "views.py"da "#& 35) Dinamik Kateqoriya Menyusu." bu hissəyə aid olan bütün kodları deaktiv edirik.

#^ 49) "blog.html" faylının içindəki "<!--& 37) Kateqoriyaya Görə Blog Filtrləmə. -->" bunu edəndə "<!--& 19) Dinamik Məlumatla Çalışma. -->" bu hissəyə aid olan bütün kodları silirik. Yəni "blog.html"da "<!--& 19) Dinamik Məlumatla Çalışma. -->" bu hissəyə aid olan bütün kodları silirik. Deaktiv etdikdə belə problem yaradır.

#^ 50) "_blog.html" faylının içindəki "<!--& 37) Kateqoriyaya Görə Blog Filtrləmə. -->" bunu edəndə "<!--& 34) Html Editor. -->" bu hissəyə aid olan bütün kodları deaktiv edirik. Yəni "_blog.html"da "<!--& 34) Html Editor. -->" bu hissəyə aid olan bütün kodları deaktiv edirik.

#? 1) Terminalda aşağdakı əmrləri yazırıq.

#^ 1) Öncə bizdə əvvəlcədən olan "migrations"ları işlək vəziyyətə gətirək.
#* python manage.py migrate
#^ Bu əmri işlətdikdə "Applying contenttypes.0001_initial... OK" və "Applying auth.0001_initial... OK" və s. kimi mesajlar görsənəcəkdir. Bu mesajlar, Django-nun "migrations" sisteminin işlədiyini və verilənlər bazasında lazımi cədvəllərin yaradıldığını göstərir.
#^ 2) Daha sonra "DB Browser (SQLite)" proqramını açırıq.
#^ 3) "DB Browser (SQLite)" proqramında "Open Database" düyməsinə klikləyirik.
#^ 4) Açılan pəncərədə "myproject" adlı qovluğun içərisində "db.sqlite3" adlı bir fayl var. O faylı seçirik və "Open" düyməsinə klikləyirik.
#^ Belə etdikdə "DB Browser (SQLite)" proqramında "db.sqlite3" adlı verilənlər bazası açılacaqdır və içində çoxlu məlumatlar görsənəcəkdir. Bu məlumatlar, Django-nun "migrations" sistemi tərəfindən yaradılan cədvəllər və məlumatlardır. Bu cədvəllər arasında "auth_user", "auth_group", "auth_permission", "django_content_type" və s. kimi cədvəllər olacaqdır. Bu cədvəllər, Django-nun istifadəçi idarəetmə sistemi, icazə sistemi və digər funksiyalarını təmin etmək üçün istifadə olunur. Bu cədvəllərin içindəki məlumatlar isə Django-nun işləməsi üçün lazımi məlumatlardır. Əvvəl məlumat bazası boş idi, amma "migrate" əmri işlədikdən sonra bu cədvəllər və məlumatlar yaradılmış oldu.
#^ 5) Daha sonra terminala geri dönürük və aşağıdakı əmri yazaraq layihəmizi çalışdırırıq.
#* python manage.py runserver
#^ Bu əmri işlətdikdə artıq 18 dənə "migrations" əmri işlədilmiş olacaqdır. Bu əmrlər, Django-nun "migrations" sistemi tərəfindən yaradılan cədvəllərin və məlumatların verilənlər bazasına tətbiq edildiyini göstərir. Bu əmrlərin işlədilməsi ilə artıq biz terminalda heç bir bildiriş mesajı görməyəcəyik. Bu o deməkdir ki, Django-nun "migrations" sistemi artıq işlədilmiş və verilənlər bazasında lazımi cədvəllər və məlumatlar yaradılmışdır və bu dəfə terminalda "System check identified no issues (0 silenced)." mesajı görsənəcəkdir. Bu mesaj, Django-nun sistem yoxlamasının heç bir problem tapmadığını göstərir. Bu o deməkdir ki, layihəmiz hazırdır və işlək vəziyyətdədir.
#^ 6) Keçən dərs yaratdığımız "model"ləri yeni bir "migration" olaraq verilənlər bazasına tətbiq edək. Bunun üçün aşağıdakı əmri yazırıq.
#* python manage.py makemigrations
#^ Bu əmri işlətdikdə "Migrations for 'myapp':", "myapp/migrations/0001_initial.py", "+ Create model Blog" və "+ Create model Category" kimi mesajlar görsənəcəkdir. Bu mesajlar, Django-nun "migrations" sisteminin yeni bir "migration" yaratdığını və bu "migration"ın "myapp" adlı tətbiq üçün olduğunu göstərir. Həmçinin ana qovluq olan "myproject"in içərisində də "migrations" adlı bir qovluq yaradılacaq və o qovluğun içində "__init__.py" adlı bir fayl və "0001_initial.py" adlı bir fayl yaradılacaqdır. "0001_initial.py" adlı faylın içərisində isə "Blog" və "Category" modellərinin yaradılması üçün lazımi kodlar olacaqdır. Bu kodlar, Django-nun "migrations" sistemi tərəfindən avtomatik olaraq yaradılır və bu kodlar verilənlər bazasında lazımi cədvəllərin yaradılması üçün istifadə olunur. Bu kodları əlavə etdikdən sonra artıq biz terminalda heç bir bildiriş mesajı görməyəcəyik. Bu o deməkdir ki, Django-nun "migrations" sistemi artıq yeni bir "migration" yaratmışdır və bu "migration" hazırdır verilənlər bazasına tətbiq edilməyə.
#^ 7) Daha sonra "DB Browser (SQLite)" proqramını açırıq. Açıqdırsa əgər, ona geri dönürük və hər ehtimal "refesh" düyməsinə klikləyirik ki dəyişiklər qeyd olunmayıbsa qeyd olunsunlar.
#^ 8) "DB Browser (SQLite)" proqramında bayaqkı məlumatların arasında "myapp_blog" və "myapp_category" adlı iki yeni cədvəl görsənəcəkdir. Bu cədvəllər, "Blog" və "Category" modellərinin yaradılması üçün Django-nun "migrations" sistemi tərəfindən yaradılmışdır. 
#^ 9) "myapp_blog" cədvəlində üzərinə gəlib sağ kliklədikdə "Browse Data" seçimini seçirik və bu cədvəldə "id", "title", "image", "description", "is_active" və "is_home" adlı sütunlar görsənəcəkdir. Bu sütunlar, "Blog" modelində yaratdığımız sahələrə uyğun gəlir. Hələki bu cədvəldə heç bir məlumat olmayacaqdır, çünki biz hələki bu modellərə heç bir məlumat əlavə etməmişik.
#^ 10) Sonra "Table: "myapp_blog" yazılan yerə kliklədikdə açılan siyahıdan "myapp_category" cədvəlində üzərinə kliklədikdə bu cədvəldə "id" və "name" adlı sütunlar görsənəcəkdir. Bu sütunlar, "Category" modelində yaratdığımız sahələrə uyğun gəlir. Hələki bu cədvəldə heç bir məlumat olmayacaqdır, çünki biz hələki bu modellərə heç bir məlumat əlavə etməmişik.
#^ 11) "Table: "myapp_category" yazılan yerə kliklədikdə açılan siyahıdan "django_migrations" cədvəlində üzərinə kliklədikdə bu cədvəldə "id", "app", "name", "applied" adlı sütunlar görsənəcəkdir. Bu sütunlar, Django-nun "migrations" sisteminin işlədiyini və verilənlər bazasında tətbiq edilmiş "migration"ların qeyd olunduğunu, həmçinin qeyd olunma zamanını göstərir.


# *******************************


#^ İndi isə yeni bir qeyd əlavə edək.
#^ 1) "shell"ə daxil olmaq üçün terminalda aşağıdakı əmri yazırıq.
#* python manage.py shell
#^ Bu əmri işlətdikdə terminalda ython 3.13.5 (tags/v3.13.5:6cb20a2, Jun 11 2025, 16:15:46) [MSC v.1943 64 bit (AMD64)] on win32 Type "help", "copyright", "credits" or "license" for more information." kimi mesajlar görsənəcəkdir. Bu mesajlar, Python-un interaktiv mühitinə daxil olduğumuzu göstərir. Bu o deməkdir ki, artıq biz Python kodlarını birbaşa terminalda yaza və işlədə bilərik.
#^ 2) "models.py" adlı faylın içindəki "Blog" modelini "import" etmək üçün aşağıdakı kodu yazırıq.
#* from myapp.models import Blog
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "Blog" modelini uğurla əlavə etmişik və artıq bu modeli terminalda istifadə edə bilərik.
#^ 3) Artıq biz "import" etdiyimiz "Blog" modelini istifadə edərək yeni bir qeyd əlavə edə bilərik. Bunun üçün aşağıdakı kodu yazırıq.
#* b1 = Blog(title="Tam Veb Proqramlaşdırma Kursu", image="all.jpeg", description="Çox gözəl bir kurs", is_active=True, is_home=True)
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "b1" adlı bir dəyişən yaratmışıq və bu dəyişən "Blog" modelinin bir nümunəsidir. Bu nümunənin "title" sahəsi "Tam Veb Proqramlaşdırma Kursu", "image" sahəsi "all.jpeg", "description" sahəsi "Çox gözəl bir kurs", "is_active" sahəsi "True" və "is_home" sahəsi "True" olaraq təyin edilmişdir. Hələki bu qeyd verilənlər bazasına əlavə edilməmişdir, çünki biz hələki bu nümunəni yaddaşa yazmamışıq.
#^ 4) Yaddaşa yazmaq üçün aşağıdakı kodu yazırıq.
#* b1.save()  
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "b1" adlı nümunə verilənlər bazasına əlavə edilmişdir. Daha sonra "DB Browser (SQLite)" proqramını açırıq. Açıqdırsa əgər, ona geri dönürük və hər ehtimal "refesh" düyməsinə klikləyirik ki dəyişiklər qeyd olunmayıbsa qeyd olunsunlar.
#^ 5) "myapp_blog" cədvəlində üzərinə gəlib sağ kliklədikdə "Browse Data" seçimini seçirik və bu cədvəldə "id", "title", "image", "description", "is_active" və "is_home" adlı sütunlar görsənəcəkdir və o sütunlar da isə "id"nin altında "1", "title"ın altında "Tam Veb Proqramlaşdırma Kursu", "image"ın altında "all.jpeg", "description"ın altında "Çox gözəl bir kurs", "is_active"ın altında "1" və "is_home"un altında isə "1" yazıldığını görsənəcəkdir. Bu o deməkdir ki, biz uğurla yeni bir qeyd əlavə etmişik və bu qeyd verilənlər bazasında saxlanılmışdır. Bu nümunənin "id" sahəsi avtomatik olaraq 1 olaraq təyin edilmişdir, çünki bu bizim ilk qeydimizdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunənin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğun gəlir.
#^ 6) "import" etdiyimiz "Blog" modelini istifadə edərək ikinci qeyd əlavə edə bilərik. Bunun üçün aşağıdakı kodu yazırıq.
#* b2 = Blog(title="Python kursu", image="python.jpeg", description="Çox gözəl bir kurs", is_active=True, is_home=True)
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "b2" adlı bir dəyişən yaratmışıq və bu dəyişən "Blog" modelinin bir nümunəsidir. Bu nümunənin "title" sahəsi "Python", "image" sahəsi "python.jpeg", "description" sahəsi "Çox gözəl bir kurs", "is_active" sahəsi "True" və "is_home" sahəsi "True" olaraq təyin edilmişdir. Hələki bu qeyd verilənlər bazasına əlavə edilməmişdir, çünki biz hələki bu nümunəni yaddaşa yazmamışıq.
#^ 7) Yaddaşa yazmaq üçün aşağıdakı kodu yazırıq.
#* b2.save()
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "b2" adlı nümunə verilənlər bazasına əlavə edilmişdir. Daha sonra "DB Browser (SQLite)" proqramını açırıq. Açıqdırsa əgər, ona geri dönürük və hər ehtimal "refesh" düyməsinə klikləyirik ki dəyişiklər qeyd olunmayıbsa qeyd olunsunlar.
#^ 8) "myapp_blog" cədvəlində üzərinə gəlib sağ kliklədikdə "Browse Data" seçimini seçirik və bu cədvəldə "id", "title", "image", "description", "is_active" və "is_home" adlı sütunlar görsənəcəkdir və o sütunlar da isə "id"nin altında "2", "title"ın altında "Python kursu", "image"ın altında "python.jpeg", "description"ın altında "Çox gözəl bir kurs", "is_active"ın altında "1" və "is_home"un altında isə "1" yazıldığını görsənəcəkdir. Bu o deməkdir ki, biz uğurla yeni bir qeyd əlavə etmişik və bu qeyd verilənlər bazasında saxlanılmışdır. Bu nümunənin "id" sahəsi avtomatik olaraq 1 olaraq təyin edilmişdir, çünki bu bizim ilk qeydimizdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunənin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğun gəlir.
#^ 9) "import" etdiyimiz "Blog" modelini istifadə edərək üçüncü qeyd əlavə edə bilərik. Bunun üçün aşağıdakı kodu yazırıq.
#* b3 = Blog(title="JavaScript kursu", image="javascript.jpeg", description="Çox gözəl bir kurs", is_active=True, is_home=True)
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "b3" adlı bir dəyişən yaratmışıq və bu dəyişən "Blog" modelinin bir nümunəsidir. Bu nümunənin "title" sahəsi "JavaScript", "image" sahəsi "javascript.jpeg", "description" sahəsi "Çox gözəl bir kurs", "is_active" sahəsi "True" və "is_home" sahəsi "True" olaraq təyin edilmişdir. Hələki bu qeyd verilənlər bazasına əlavə edilməmişdir, çünki biz hələki bu nümunəni yaddaşa yazmamışıq.
#^ 10) Yaddaşa yazmaq üçün aşağıdakı kodu yazırıq.
#* b3.save()
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "b3" adlı nümunə verilənlər bazasına əlavə edilmişdir. Daha sonra "DB Browser (SQLite)" proqramını açırıq. Açıqdırsa əgər, ona geri dönürük və hər ehtimal "refesh" düyməsinə klikləyirik ki dəyişiklər qeyd olunmayıbsa qeyd olunsunlar.
#^ 11) "myapp_blog" cədvəlində üzərinə gəlib sağ kliklədikdə "Browse Data" seçimini seçirik və bu cədvəldə "id", "title", "image", "description", "is_active" və "is_home" adlı sütunlar görsənəcəkdir və o sütunlar da isə "id"nin altında "3", "title"ın altında "JavaScript kursu", "image"ın altında "javascript.jpeg", "description"ın altında "Çox gözəl bir kurs", "is_active"ın altında "1" və "is_home"un altında isə "1" yazıldığını görsənəcəkdir. Bu o deməkdir ki, biz uğurla yeni bir qeyd əlavə etmişik və bu qeyd verilənlər bazasında saxlanılmışdır. Bu nümunənin "id" sahəsi avtomatik olaraq 1 olaraq təyin edilmişdir, çünki bu bizim ilk qeydimizdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunənin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğun gəlir.
#^ 12) Terminalda da bu nümunələrin hamısını görmək üçün aşağıdakı kodu yazırıq.
#* Blog.objects.all()
#^ Belə yazdıqda terminalda "<QuerySet [<Blog: Blog object (1)>, <Blog: Blog object (2)>, <Blog: Blog object (3)>]>" kimi bir mesaj görsənəcəkdir. Bu mesaj, "Blog" modelindəki bütün qeydləri göstərir. Bu o deməkdir ki, biz uğurla üç yeni qeyd əlavə etmişik və bu qeydlər verilənlər bazasında saxlanılmışdır. Bu qeydlərin hər biri "Blog" modelinin bir nümunəsidir və bu nümunələrin "id" sahəsi avtomatik olaraq təyin edilmişdir, çünki bu bizim əlavə etdiyimiz qeydlərdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunələrin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğun gəlir.
#^ 13) Gələn məlumatlar bir parametr içində saxlaya bilərik. Onun üçün aşağıdakı kodu yazırıq.
#* bloglar = Blog.objects.all()
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "bloglar" adlı bir dəyişən yaratmışıq və bu dəyişən "Blog" modelindəki bütün qeydləri saxlayır. Bu o deməkdir ki, biz uğurla üç yeni qeyd əlavə etmişik və bu qeydlər verilənlər bazasında saxlanılmışdır. Bu qeydlərin hər biri "Blog" modelinin bir nümunəsidir və bu nümunələrin "id" sahəsi avtomatik olaraq təyin edilmişdir, çünki bu bizim əlavə etdiyimiz qeydlərdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunələrin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğun gəlir.
#^ 14) "bloglar" adlı dəyişənin içindəki məlumatları görmək üçün aşağıdakı kodu yazırıq.
#* bloglar
#^ Bu kodu yazdıqda terminalda "<QuerySet [<Blog: Blog object (1)>, <Blog: Blog object (2)>, <Blog: Blog object (3)>]>" kimi bir mesaj görsənəcəkdir. Bu mesaj, "bloglar" adlı dəyişənin içindəki məlumatları göstərir. Bu o deməkdir ki, "bloglar" adlı dəyişən "Blog" modelindəki bütün qeydləri saxlayır və bu qeydlərin hər biri Blog modelinin bir nümunəsidir (instance). Bu nümunələrin id sahəsi (field) avtomatik olaraq təyin edilmişdir, çünki bunlar bizim əlavə etdiyimiz qeydlərdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunələrin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğundur.
#^ 15) "bloglar" adlı dəyişənin içindəki istədiyimiz bir məlumatı görə bilərik. Məsələn, "bloglar" adlı dəyişənin içindəki ilk qeydin "title" sahəsini görmək üçün aşağıdakı kodu yazırıq.
#* bloglar[0].title
#^ Belə yazdıqda terminalda "'Tam Veb Proqramlaşdırma Kursu'" kimi bir mesaj görsənəcəkdir. Bu mesaj, "bloglar" adlı dəyişənin içindəki ilk qeydin "title" sahəsini göstərir. Bu o deməkdir ki, "bloglar" adlı dəyişən "Blog" modelindeki bütün qeydləri saxlayır və bu qeydlərin hər biri "Blog" modelinin bir nümunəsidir (instance). Bu nümunələrin id sahəsi (field) avtomatik olaraq təyin edilmişdir, çünkü bunlar bizim əlavə etdiyimiz qeydlərdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunələrin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğundur. Bu nümunənin "title" sahəsi isə "Tam Veb Proqramlaşdırma Kursu" olaraq təyin edilmişdir.
#^ 16) Bu məlumatları biz dəyişə bilərik. Məsələn, "bloglar" adlı dəyişənin içindəki ilk qeydin "title" sahəsini "Tam Veb Proqramlaşdırma Kursu" yerinə "Tam Veb Proqramlaşdırma Kursu - Təlimi" olaraq dəyişmək üçün aşağıdakı kodu yazırıq.
#* b1.title = "Tam Veb Proqramlaşdırma Kursu - Təlimi"
#^ Belə yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "bloglar" adlı dəyişənin içindəki ilk qeydin "title" sahəsi "Tam Veb Proqramlaşdırma Kursu - Təlimi" olaraq dəyişdirilmişdir. Bu o deməkdir ki, "bloglar" adlı dəyişən "Blog" modelindeki bütün qeydləri saxlayır və bu qeydlərin hər biri "Blog" modelinin bir nümunəsidir (instance). Bu nümunələrin id sahəsi (field) avtomatik olaraq təyin edilmişdir, çünkü bunlar bizim əlavə etdiyimiz qeydlərdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunələrin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğundur. Bu nümunənin "title" sahəsi isə "Tam Veb Proqramlaşdırma Kursu - Təlimi" olaraq dəyişdirilmişdir.
#^ 17) Bu dəyişiklikləri yaddaşa yazmaq üçün aşağıdakı kodu yazırıq.
#* b1.save()
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "bloglar" adlı dəyişənin içindəki ilk qeydin "title" sahəsi "Tam Veb Proqramlaşdırma Kursu - Təlimi" olaraq dəyişdirilmişdir.
#^ 18) Daha sonra yenidən gələn məlumatları həmin parametr içində saxlayaq. Bunun üçün aşağıdakı kodu yazırıq.
#* bloglar = Blog.objects.all()
#^ Bu kodu yazdıqda terminalda heç bir mesaj görsənməyəcəkdir. Bu o deməkdir ki, "bloglar" adlı bir dəyişən yaratmışıq və bu dəyişən "Blog" modelindəki bütün qeydləri saxlayır. Bu o deməkdir ki, biz uğurla üç yeni qeyd əlavə etmişik və bu qeydlər verilənlər bazasında saxlanılmışdır. Bu qeydlərin hər biri "Blog" modelinin bir nümunəsidir ve bu nümunələrin "id" sahəsi avtomatik olaraq təyin edilmişdir, çünki bu bizim əlavə etdiyimiz qeydlərdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunələrin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğun gəlir. Əlavə olaraq, "bloglar" adlı dəyişənin içindəki ilk qeydin "title" sahəsi "Tam Veb Proqramlaşdırma Kursu - Təlimi" olaraq dəyişdirilmişdir.
#^ 19) "bloglar" adlı dəyişənin içindəki dəyişdiyimiz hissəni görək. Bunun üçün aşağıdakı kodu yazırıq.
#* bloglar[0].title
#^ Belə yazdıqda terminalda "'Tam Veb Proqramlaşdırma Kursu - Təlimi'" kimi bir mesaj görsənəcəkdir. Bu mesaj, "bloglar" adlı dəyişənin içindəki ilk qeydin "title" sahəsini göstərir. Bu o deməkdir ki, "bloglar" adlı dəyişən "Blog" modelindəki bütün qeydləri saxlayır və bu qeydlərin hər biri "Blog" modelinin bir nümunəsidir (instance). Bu nümunələrin id sahəsi (field) avtomatik olaraq təyin edilmişdir, çünkü bunlar bizim əlavə etdiyimiz qeydlərdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunələrin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğundur. Bu nümunənin "title" sahəsi isə "Tam Veb Proqramlaşdırma Kursu - Təlimi" olaraq dəyişdirilmişdir.
#^ 20) Biz həmçinin tək bir qeyd ala bilərik. Həmçinin alacağımız tək qeydin istədiyimiz bir sahəsinə görə ala bilərik. Məsələn, "id"si 1 olan "title" sahəsini almaq üçün aşağıdakı kodu yazırıq.
#* Blog.objects.get(id=1).title
#^ Belə yazdıqda terminalda "'Tam Veb Proqramlaşdırma Kursu - Təlimi'" kimi bir mesaj görsənəcəkdir. Bu mesaj, "id"si 1 olan qeydin "title" sahəsini göstərir. Bu o deməkdir ki, biz "Blog" modelindəki "id" sahəsi 1 olan qeydi almışıq və bu qeydin "title" sahəsi "Tam Veb Proqramlaşdırma Kursu - Təlimi" olaraq təyin edilmişdir. Bu o deməkdir ki, biz tək bir qeyd ala bilirik və bu qeydin istədiyimiz bir sahəsinə görə ala bilirik. Bu nümunənin "id" sahəsi 1 olaraq təyin edilmişdir, çünki bu bizim əlavə etdiyimiz ilk qeyddir ve Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunənin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğundur.


# *******************************

#^ 1) Öncə "shell" modundan çıxırıq. Bunun üçün aşağıdakı kodu yazırıq.
#* quit() 
#^ Bu kodu yazdıqda biz artıq "shell" modundan çıxmış olacağıq və terminala geri dönəcəyik. Bu o deməkdir ki, artıq biz Python kodlarını birbaşa terminalda yaza və işlədə bilməyəcəyik, çünki biz artıq Python-un interaktiv mühitindən çıxmışıq. Bu o deməkdir ki, biz artıq terminalda normal əmrləri yazaraq layihəmizi idarə edə biləcəyik.


#? 2) Sonra "views.py" adlı faylın içində aşağıdakı kodları yazırıq.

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

#? 1) " from django.http.response import HttpResponse " - Burda neylədik? Bu kod, Django-nun "HTTP" cavablarını (HTTP responses) idarə etmək üçün istifadə olunan "HttpResponse" sinifini import edir. "HttpResponse" sinifi, bir "HTTP" cavabı yaratmaq və göndərmək üçün istifadə olunur. Bu sinifi import edərək, Django tətbiqinizdə "HTTP" cavabları yaratmaq və göndərmək üçün bu sinifi istifadə edə bilərsiniz. Yəni, bu kodu əlavə etdikdən sonra Django tətbiqinizdə "HTTP" cavabları yaratmaq və göndərmək üçün "HttpResponse" sinifini istifadə edə biləcəksiniz.

#? 2) " from django.shortcuts import render " - Burda neylədik? Bu kod, Django-nun şablonları (templates) "render" etmək üçün istifadə olunan "render" funksiyasını import edir. "render" funksiyası, bir "HTTP" cavabı yaratmaq və göndərmək üçün istifadə olunur və çox vaxt bir şablonu (template) "render" etmək üçün istifadə edilir. Bu funksiyanı import edərək, Django tətbiqinizdə şablonları "render" etmək və "HTTP" cavabları (responses) yaratmaq üçün ondan istifadə edə bilərsiniz. Yəni, bu kodu əlavə etdikdən sonra Django tətbiqinizdə şablonları "render" etmək və "HTTP" cavabları formalaşdırmaq üçün "render" funksiyasından istifadə edə biləcəksiniz.

#? 3) " from myapp.models import Blog " - Burda neylədik? Bu kod, "myapp" adlı Django tətbiqinizin "models.py" adlı faylında yaradılmış olan "Blog" modelini import edir. "Blog" modeli, Django-nun "models" sistemində yaradılmış bir sinifdir və bu sinif, verilənlər bazasında bir cədvəl (table) kimi təmsil olunur. Bu modeli import edərək, Django tətbiqinizdə "Blog" modelini istifadə edə bilərsiniz. Yəni, bu kodu əlavə etdikdən sonra Django tətbiqinizdə "Blog" modelini istifadə edərək verilənlər bazasından məlumatları əldə edə və ya yeni məlumatlar əlavə edə biləcəksiniz.

#? 4) " data = { " - Burda neylədik? Bu kod, Python dilində bir dəyişən (variable) olan "data" adlı bir lüğət (dictionary) yaradır. Bu lüğət, "blogs" adlı bir açar (key) və ona aid olan bir siyahı (list) dəyəri (value) ehtiva edir. Bu siyahı, hər biri bir blogu təmsil edən bir neçə lüğətdən ibarətdir. Hər blog lüğəti, "id", "title", "image", "is_active", "is_home" və "description" kimi açarlara və onlara aid olan dəyərlərə malikdir. Yəni, bu kodu əlavə etdikdən sonra "data" adlı bir dəyişən yaranacaq və bu dəyişən içərisində bloglara aid məlumatları saxlayan bir lüğət olacaqdır.

#? 5) " {"id": 1, "title": "Tam Veb Proqramlaşdırma Kursu", "image": "images/all.jpeg", "is_active": True, "is_home": False,"description": "Çox gözəl bir kurs"}," - Burda neylədik? Bu kod, Python dilində bir lüğət (dictionary) yaradır. Bu lüğət, bir blogu təmsil edir və aşağıdakı açar-dəyər cütlərini ehtiva edir: "id": 1 - Bu açar, blogun unikal identifikatorunu (ID) təyin edir və dəyəri 1-dir. "title": "Tam Veb Proqramlaşdırma Kursu" - Bu açar, blogun başlığını (title) təyin edir və dəyəri "Tam Veb Proqramlaşdırma Kursu"dur. "image": "images/all.jpeg" - Bu açar, bloga aid olan şəkil yolunu (image path) təyin edir və dəyəri "images/all.jpeg"dir. "is_active": True - Bu açar, blogun aktiv olub olmadığını təyin edir və dəyəri True (doğru) olaraq təyin edilmişdir. "is_home": False - Bu açar, blogun ana səhifədə (home page) göstərilib göstərilməyəcəyini təyin edir və dəyəri False (yanlış) olaraq təyin edilmişdir. "description": "Çox gözəl bir kurs" - Bu açar, blog haqqında bir təsvir (description) təyin edir və dəyəri "Çox gözəl bir kurs"dur. Yəni, bu kodu əlavə etdikdən sonra bir blogu təmsil edən bir lüğət yaranacaq və bu lüğət içərisində blogun ID-si, başlığı, şəkil yolu, aktivlik vəziyyəti, ana səhifədə göstərilmə vəziyyəti və təsviri kimi məlumatlar saxlanacaqdır.

#? 6) " {"id": 2, "title": "Python kursu", "image": "images/python.jpeg", "is_active": True, "is_home": True, "description": "Çox gözəl bir kurs"}," - Burda neylədik? Bu kod, Python dilində bir lüğət (dictionary) yaradır. Bu lüğət, bir blogu təmsil edir və aşağıdakı açar-dəyər cütlərini ehtiva edir: "id": 2 - Bu açar, blogun unikal identifikatorunu (ID) təyin edir və dəyəri 1-dir. "title": "Python kursu" - Bu açar, blogun başlığını (title) təyin edir və dəyəri "Python kursu"dur. "image": "iimages/python.jpeg" - Bu açar, bloga aid olan şəkil yolunu (image path) təyin edir və dəyəri "images/python.jpeg"dir. "is_active": True - Bu açar, blogun aktiv olub olmadığını təyin edir və dəyəri True (doğru) olaraq təyin edilmişdir. "is_home": True - Bu açar, blogun ana səhifədə (home page) göstərilib göstərilməyəcəyini təyin edir və dəyəri True (doğru) olaraq təyin edilmişdir. "description": "Çox gözəl bir kurs" - Bu açar, blog haqqında bir təsvir (description) təyin edir və dəyəri "Çox gözəl bir kurs"dur. Yəni, bu kodu əlavə etdikdən sonra bir blogu təmsil edən bir lüğət yaranacaq və bu lüğət içərisində blogun ID-si, başlığı, şəkil yolu, aktivlik vəziyyəti, ana səhifədə göstərilmə vəziyyəti və təsviri kimi məlumatlar saxlanacaqdır.

#? 7) " {"id": 3, "title": "JavaScript kursu", "image": "images/javascript.jpeg", "is_active": False, "is_home": True,"description": "Çox gözəl bir kurs"} - Burda neylədik? Bu kod, Python dilində bir lüğət (dictionary) yaradır. Bu lüğət, bir blogu təmsil edir və aşağıdakı açar-dəyər cütlərini ehtiva edir: "id": 3 - Bu açar, blogun unikal identifikatorunu (ID) təyin edir və dəyəri 1-dir. "title": "JavaScript Kursu" - Bu açar, blogun başlığını (title) təyin edir və dəyəri "JavaScript Kursu"dur. "image": "images/javascript.jpeg" - Bu açar, bloga aid olan şəkil yolunu (image path) təyin edir və dəyəri "images/javascript.jpeg"dir. "is_active": False - Bu açar, blogun aktiv olub olmadığını təyin edir və dəyəri False (yanlış) olaraq təyin edilmişdir. "is_home": True - Bu açar, blogun ana səhifədə (home page) göstərilib göstərilməyəcəyini təyin edir və dəyəri True (doğru) olaraq təyin edilmişdir. "description": "Çox gözəl bir kurs" - Bu açar, blog haqqında bir təsvir (description) təyin edir və dəyəri "Çox gözəl bir kurs"dur. Yəni, bu kodu əlavə etdikdən sonra bir blogu təmsil edən bir lüğət yaranacaq və bu lüğət içərisində blogun ID-si, başlığı, şəkil yolu, aktivlik vəziyyəti, ana səhifədə göstərilmə vəziyyəti və təsviri kimi məlumatlar saxlanacaqdır.

#? 8) " ] " - Burda neylədik? Bu kod, Python dilində bir siyahının (list) sonunu təyin edir. Bu siyahı, "blogs" adlı bir açara aid olan dəyərdir və bu siyahının içərisində bir neçə lüğət (dictionary) var. Hər lüğət bir blogu təmsil edir və blogun ID-si, başlığı, şəkil yolu, aktivlik vəziyyəti, ana səhifədə göstərilmə vəziyyəti və təsviri kimi məlumatları ehtiva edir. Yəni, bu kodu əlavə etdikdən sonra "blogs" adlı açara aid olan siyahının sonu təyin edilmiş olacaqdır.

#? 9) " } " - Burda neylədik? Bu kod, Python dilində bir lüğətin (dictionary) sonunu təyin edir. Bu lüğət, "data" adlı bir dəyişənə təyin edilmişdir və bu lüğətin içərisində "blogs" adlı bir açar və ona aid olan bir siyahı dəyəri var. Bu siyahı, hər biri bir blogu təmsil edən bir neçə lüğətdən ibarətdir. Hər blog lüğəti, "id", "title", "image", "is_active", "is_home" və "description" kimi açarlara və onlara aid olan dəyərlərə malikdir. Yəni, bu kodu əlavə etdikdən sonra "data" adlı bir dəyişən yaranacaq və bu dəyişən içərisində bloglara aid məlumatları saxlayan bir lüğət olacaqdır.

#? 10) " def index(request): " - Burda neylədik? Bu kod, Python dilində bir funksiya (function) tanımlar. Bu funksiya, Django tətbiqinizdə bir görünüm (view) funksiyası olaraq istifadə ediləcəkdir. "def" açar sözü, bir funksiyanı təyin etmək (yaratmaq) üçün istifadə olunur. index isə bu funksiyanın adıdır və çox vaxt ana səhifə və ya başlanğıc səhifəsi üçün istifadə edilir. (request) hissəsi isə bu funksiyanın bir parametr qəbul etdiyini göstərir və bu parametr Django-nun HTTP sorğusunu (request) təmsil edir. Yəni, bu kodu əlavə etdikdən sonra index adlı bir funksiya təyin olunmuş olacaq və bu funksiya Django tətbiqinizdə bir view (görünüş) funksiyası kimi istifadə ediləcəkdir.

#? 11) " context = {"blogs": Blog.objects.filter(is_active=True, is_home=True)} " - Burda neylədik? Bu kod, Python dilində bir dəyişən (variable) olan "context" adlı bir lüğət (dictionary) yaradır. Bu lüğət, "blogs" adlı bir açar (key) və ona aid olan bir dəyər (value) ehtiva edir. Bu dəyər, "Blog" modelindəki qeydləri süzgəcdən keçirərək əldə edilir. "Blog.objects.filter(is_active=True, is_home=True)" kodu, "Blog" modelindəki qeydləri süzgəcdən keçirir və yalnız "is_active" sahəsi True (doğru) və "is_home" sahəsi True (doğru) olan qeydləri seçər. Bu o deməkdir ki, "context" adlı lüğətin içərisində "blogs" adlı açara aid olan dəyər, "Blog" modelindəki yalnız aktiv və ana səhifədə göstərilməli olan qeydləri ehtiva edən bir queryset olacaqdır. Yəni, bu kodu əlavə etdikdən sonra "context" adlı bir dəyişən yaranacaq və bu dəyişən içərisində yalnız aktiv və ana səhifədə göstərilməli olan bloglara aid məlumatları saxlayan bir lüğət olacaqdır.

#? 12) " return render(request, "templates_myapp/index.html", context) " - Burda neylədik? Bu kod, Django-nun "render" funksiyasını istifadə edərək bir HTTP cavabı (response) yaratır və göndərir. "render" funksiyası üç parametr qəbul edir: request - Bu parametr, Django-nun HTTP sorğusunu (request) təmsil edir. "templates_myapp/index.html" - Bu parametr, "render" ediləcək şablonun (template) yolunu göstərir. Bu nümunədə, "templates_myapp" adlı bir qovluğun içərisindəki "index.html" adlı bir şablon "render" ediləcəkdir. context - Bu parametr, "render" ediləcək şablona göndəriləcək məlumatları ehtiva edən bir lüğətdir (dictionary). Bu nümunədə, "context" adlı bir dəyişən içərisində "index" məlumatlarını saxlayan bir lüğət var və bu lüğət "render" ediləcək şablona göndəriləcəkdir. Yəni, bu kodu əlavə etdikdən sonra "index" funksiyası çağırıldığında, "templates_myapp/index.html" adlı şablon "render" ediləcək və bu şablona "context" adlı lüğətdəki "index" məlumatları göndəriləcəkdir. Nəticə olaraq, istifadəçiyə bu məlumatlarla doldurulmuş bir veb səhifəsi göstəriləcəkdir.

#? 13) " def blogs(request): " - Burda neylədik? Bu kod, Python dilində bir funksiya (function) tanımlar. Bu funksiya, Django tətbiqinizdə bir görünüm (view) funksiyası olaraq istifadə ediləcəkdir. "def" açar sözü, bir funksiyanı təyin etmək (yaratmaq) üçün istifadə olunur. blogs isə bu funksiyanın adıdır və çox vaxt ana səhifə və ya başlanğıc səhifəsi üçün istifadə edilir. (request) hissəsi isə bu funksiyanın bir parametr qəbul etdiyini göstərir və bu parametr Django-nun HTTP sorğusunu (request) təmsil edir. Yəni, bu kodu əlavə etdikdən sonra blogs adlı bir funksiya təyin olunmuş olacaq və bu funksiya Django tətbiqinizdə bir view (görünüş) funksiyası kimi istifadə ediləcəkdir.

#? 14) " context = {"blogs": Blog.objects.filter(is_active=True)} " - Burda neylədik? Bu kod, Python dilində bir dəyişən (variable) olan "context" adlı bir lüğət (dictionary) yaradır. Bu lüğət, "blogs" adlı bir açar (key) və ona aid olan bir dəyər (value) ehtiva edir. Bu dəyər, "Blog" modelinin "objects" menecerindən istifadə edilərək əldə edilmiş bir queryset-dir. "filter(is_active=True)" metodu, "Blog" modelindəki qeydləri filtreləyir və yalnız "is_active" sahəsi True olan qeydləri qaytarır. Yəni, bu kodu əlavə etdikdən sonra "context" adlı bir dəyişən yaranacaq və bu dəyişən içərisində "blogs" adlı açara aid olan dəyər, "Blog" modelindəki yalnız aktiv olan qeydləri saxlayan bir queryset olacaqdır.\
    
#? 15) " return render(request, "templates_myapp/blog.html", context) " - Burda neylədik? Bu kod, Django-nun "render" funksiyasını istifadə edərək bir HTTP cavabı (response) yaratır və göndərir. "render" funksiyası üç parametr qəbul edir: request - Bu parametr, Django-nun HTTP sorğusunu (request) təmsil edir. "templates_myapp/blog.html" - Bu parametr, "render" ediləcək şablonun (template) yolunu göstərir. Bu nümunədə, "templates_myapp" adlı bir qovluğun içərisindəki "blog.html" adlı bir şablon "render" ediləcəkdir. context - Bu parametr, "render" ediləcək şablona göndəriləcək məlumatları ehtiva edən bir lüğətdir (dictionary). Bu nümunədə, "context" adlı bir dəyişən içərisində "blog" məlumatlarını saxlayan bir lüğət var və bu lüğət "render" ediləcək şablona göndəriləcəkdir. Yəni, bu kodu əlavə etdikdən sonra "blog" funksiyası çağırıldığında, "templates_myapp/blog.html" adlı şablon "render" ediləcək və bu şablona "context" adlı lüğətdəki "blog" məlumatları göndəriləcəkdir. Nəticə olaraq, istifadəçiyə bu məlumatlarla doldurulmuş bir veb səhifəsi göstəriləcəkdir.

#? 16) " def blog_details(request, id): " - Burda neylədik? Bu kod, Python dilində bir funksiya (function) tanımlar. Bu funksiya, Django tətbiqinizdə bir görünüm (view) funksiyası olaraq istifadə ediləcəkdir. "def" açar sözü, bir funksiyanı təyin etmək (yaratmaq) üçün istifadə olunur. blog_details isə bu funksiyanın adıdır və çox vaxt bir blogun detalları səhifəsi üçün istifadə edilir. (request) hissəsi isə bu funksiyanın bir parametr qəbul etdiyini göstərir və bu parametr Django-nun HTTP sorğusunu (request) təmsil edir. id hissəsi isə bu funksiyanın ikinci bir parametr qəbul etdiyini göstərir və bu parametr URL-dəki dinamik bir hissəni təmsil edir. Yəni, bu kodu əlavə etdikdən sonra blog_details adlı bir funksiya təyin olunmuş olacaq və bu funksiya Django tətbiqinizdə bir view (görünüş) funksiyası kimi istifadə ediləcəkdir. Bu funksiya, URL-dəki dinamik id hissəsini qəbul edəcək və bu id-yə uyğun olan blogun detalları səhifəsini "render" edəcəkdir.

#? 17) " blog = Blog.objects.get(id=id) " - Burda neylədik? Bu kod, Django-nun ORM (Object-Relational Mapping) sistemini istifadə edərək "Blog" modelindəki bir qeydi əldə edir. "Blog.objects.get(id=id)" kodu, "Blog" modelindəki qeydləri süzgəcdən keçirir və yalnız "id" sahəsi parametr olaraq verilən id-yə bərabər olan qeydi qaytarır. Bu o deməkdir ki, bu kodu əlavə etdikdən sonra "blog" adlı bir dəyişən yaranacaq və bu dəyişən içərisində "Blog" modelindəki id sahəsi parametr olaraq verilən id-yə bərabər olan qeyd saxlanacaqdır. Yəni, bu kodu əlavə etdikdən sonra "blog" adlı bir dəyişən yaranacaq və bu dəyişən içərisində id sahəsi parametr olaraq verilən id-yə bərabər olan blogun məlumatları saxlanacaqdır.

#? 18) " return render(request, "templates_myapp/blog-details.html", { "blog": blog })" - Burda neylədik? Bu kod, Django-nun "render" funksiyasını istifadə edərək bir HTTP cavabı (response) yaratır və göndərir. "render" funksiyası üç parametr qəbul edir: request - Bu parametr, Django-nun HTTP sorğusunu (request) təmsil edir. "templates_myapp/blog-details.html" - Bu parametr, "render" ediləcək şablonun (template) yolunu göstərir. Bu nümunədə, "templates_myapp" adlı bir qovluğun içərisindəki "blog-details.html" adlı bir şablon "render" ediləcəkdir. { "blog": blog } - Bu parametr, "render" ediləcək şablona göndəriləcək məlumatları ehtiva edən bir lüğətdir (dictionary). Bu nümunədə, bir lüğət yaradılır və bu lüğətdə "blog" adlı açara aid olan dəyər, əvvəlki kodda əldə edilmiş olan "blog" adlı dəyişəndir. Yəni, bu kodu əlavə etdikdən sonra "blog_details" funksiyası çağırıldığında, "templates_myapp/blog-details.html" adlı şablon "render" ediləcək və bu şablona { "blog": blog } adlı lüğətdəki məlumatlar göndəriləcəkdir. Nəticə olaraq, istifadəçiyə bu məlumatlarla doldurulmuş bir veb səhifəsi göstəriləcəkdir.

#! "views.py" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 3) "_blog.html" adlı faylın içərisində aşağıdakı kodları yazırıq.

# {% load static %}

# <div class="card mb-3">
#     <div class="row">
#         <div class="col-md-3">
#             <img src="/static/images/{{ blog.image }}" alt="{{ blog.title }}" class="img-fluid">
#         </div>
#         <div class="col-md-9">
#             <div class="card-body">
#                 <a href="{% url 'blog details' blog.id %}">
#                 {{ blog.title }}
#                 </a>
#                 <p class="card-text">{{ blog.description }}</p>
#             </div>
#         </div>
#     </div>
# </div>

#? 1) " {% load static %} " - Burda neylədik? Bu kod, Django-nun statik fayllarını (static files) idarə etmək üçün istifadə olunan "static" adlı bir template tag kitabxanasını yükləyir. Bu, şablonunuzda statik faylları (məsələn, CSS, JavaScript, şəkillər) istifadə etmək üçün lazım olan bir addımdır.

#? 2) " <div class="card mb-3"> " - Burda neylədik? Bu kod, HTML-də bir kart (card) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card mb-3"" hissəsi isə bu bölmənin "bootstrap"un "card" sinifinə və "mb-3" sinfinə aid olduğunu göstərir. card sinfi bir kart komponenti yaratmaq üçün istifadə olunur və daxilindəki elementləri xüsusi bir stil (üslub) ilə göstərir. "mb-3" sinfi isə bu blokun (bölmənin) alt hissəsinə 3 vahidlik boşluq (margin-bottom) əlavə edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə xüsusi stilə malik bir kart görünəcək və bu kartın altında 3 vahidlik boşluq buraxılacaqdır.

#? 3) " <div class="row"> " - Burda neylədik? Bu kod, HTML-də bir sıra (row) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="row"" hissəsi isə bu bölmənin "bootstrap"un "row" sinifinə aid olduğunu göstərir. "row" sinifi, içərisindəki sütunların (columns) düzgün hizalanmasını təmin edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki sütunlar düzgün hizalanmış olacaqdır.

#? 4) " <div class="col-md-3"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-3"" hissəsi isə bu bölmənin "bootstrap"un "col-md-3" sinifinə aid olduğunu göstərir. "col-md-3" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 3 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 3 sütun olacaq şəkildə hizalanacaqdır.

#? 5) " <img src="/static/images/{{ blog.image }}" alt="{{ blog.title }}" class="img-fluid"> " - Burda neylədik? Bu kod, HTML-də bir şəkil (image) elementi yaratmaq üçün istifadə olunur. "img" teqi bir şəkil elementi yaratmaq üçün istifadə edilir. src atributu, görüntülənmək istənilən şəklin yolu qeyd olunur və burada /static/images/{{ blog.image }} ifadəsindən istifadə edilərək, Django-nun statik fayl idarəetmə sistemi vasitəsilə şəklin ünvanı (yolu) göstərilmişdir. alt atributu şəkil yüklənmədikdə və ya tapılmadıqda göstəriləcək alternativ mətni təyin edir və burada {{ blog.title }} ifadəsindən istifadə olunaraq şəklin başlığı alternativ mətn kimi qeyd edilmişdir. class="img-fluid" isə bu şəklin Bootstrap-ın "img-fluid" klassına aid olduğunu göstərir; bu klass şəklin eninin yerləşdiyi konteynerin eninə görə avtomatik tənzimlənməsini təmin edir. Yəni, bu kodu əlavə etdikdən sonra veb səhifənizdə {{ blog.image }} dəyişənindəki şəkil göstəriləcək, bu şəkil {{ blog.title }} dəyişənindəki başlıqla alternativ mətn kimi təyin olunacaq və şəkil yerləşdiyi konteynerin ölçüsünə görə avtomatik adaptiv (responsive) olacaqdır.

#? 5) " </div> " - Burda neylədik? "class"ı "col-md-3" olan "div" elementini bağladıq.

#? 6) " <div class="col-md-9"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-9"" hissəsi isə bu bölmənin "bootstrap"un "col-md-9" sinifinə aid olduğunu göstərir. "col-md-9" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 9 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 9 sütun olacaq şəkildə hizalanacaqdır.

#? 7) " <div class="card-body"> " - Burda neylədik? Bu kod, HTML-də bir kartın (card) içərisindəki məzmunu (content) yerləşdirmək üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card-body"" hissəsi isə bu bölmənin "bootstrap"un "card-body" sinifinə aid olduğunu göstərir. "card-body" sinifi, bir kartın içərisindəki məzmunu xüsusi bir stil (üslub) ilə göstərir və kartın əsas hissəsini təşkil edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdəki bu bölmə kartın içərisindəki məzmunu xüsusi bir stil ilə göstərəcəkdir.

#? 8) " <a href="{% url 'blog details' blog.id %}">{{ blog.title }}</a> " - Burda neylədik? Bu kod, HTML-də bir keçid (link) elementi yaratmaq üçün istifadə olunur. <a> teqi bir keçid yaratmaq üçün istifadə edilir. href atributu, keçidin hara yönləndiriləcəyini göstərir və burada Django-nun url şablon teqindən (template tag) istifadə edilərək 'blog details' adlı bir URL patterninə "blog.id" dəyişənini göndərir. {{ blog.title }} hissəsi isə keçidin görünən mətnini təyin edir və burada "blog.title" dəyişənindəki başlıq göstərilir. Yəni, bu kodu əlavə etdikdən sonra veb səhifənizdə "blog.title" dəyişənindəki başlığı göstərən bir keçid olacaq və bu keçid klikləndiyində "blog details" adlı URL patternine "blog.id" dəyişəni göndərilərək yönləndirmə ediləcəkdir.

#? 9) " <p class="card-text">{{ blog.description }}</p> " - Burda neylədik? Bu kod, HTML-də bir paragraf (paragraph) elementi  yaratmaq üçün istifadə olunur. "<p>"" teqi bir paraqraf yaratmaq üçün istifadə edilir. "class="card-text""" hissəsi isə bu paraqrafın Bootstrap-ın "card-text" klasına aid olduğunu göstərir, bu da paraqrafa kart daxilindəki mətn üçün xüsusi bir stil tətbiq edir. "{{ blog.description }}" hissəsi isə paraqrafın görünən mətnini təyin edir və burada "blog.description" dəyişənindəki açıqlama (təsvir) göstərilir. Yəni, bu kodu əlavə etdikdən sonra veb səhifənizdə "blog.description" dəyişənindəki açıqlamanı göstərən bir paraqraf olacaq və bu paraqraf "card-text" klasına aid olduğu üçün kart daxilindəki mətnə xüsusi bir stil tətbiq ediləcəkdir.

#? 10) " </div> " - Burda neylədik? "class"ı "card-body" olan "div" elementini bağladıq.

#? 11) " </div> " - Burda neylədik? "class"ı "col-md-9" olan "div" elementini bağladıq.

#? 12) " </div> " - Burda neylədik? "class"ı "row" olan "div" elementini bağladıq.

#? 13) " </div> " - Burda neylədik? "class"ı "card mb-3" olan "div" elementini bağladıq.

#! "_blog.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 4) "blog-details.html" adlı faylın içərisində aşağıdakı kodları yazırıq.

# {% block content %}

# <div class="container mt-3">
#     <div class="row">
#         <div class="col-3">

#             {% include 'partials/_categories.html' %}

#         </div>

#         <div class="col-9">

#         <div class="card mb-3">
#             <div class="row">
#                 <div class="col-md-3">
#                     <img src="/static/images/{{ blog.image }}" class="img-fluid rounded-start" alt="{{ blog.title }}">
#                 </div>
#                 <div class="col-md-9">
#                     <div class="card-body">
#                         <h5 class="card-title">
#                             {{ blog.title }}
#                         </h5>
#                         <p class="card-text">{{ blog.description }}</p>
#                     </div>
#                 </div>
#             </div>
#         </div>
#         </div>
#     </div>
# </div>

# {% endblock %}

#? 1) " {% block content %} " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir blokun (block) başlanğıcını göstərir. "content" adlı bir blok yaratırıq. Bu blok, alt şablonlarda doldurulacaq və fərqli məzmunlar göstərəcəkdir. Yəni bu kodu əlavə etdikdən sonra "index.html" adlı şablonda "content" adlı bir blokun başlanğıcını göstərmiş oluruq.

#? 2) " <div class="container mt-3"> " - Burda neylədik? Bu kod, HTML-də bir konteyner (container) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="container mt-3"" hissəsi isə bu bölmənin "bootstrap"un "container" sinifinə ve "mt-3" sinifinə aid olduğunu göstərir. "container" sinifi, içərisindəki məzmunu mərkəzləşdirir və genişliyini müəyyən bir maksimuma qədər məhdudlaşdırır. "mt-3" sinifi isə bu bölmənin üstündə 3 vahid boşluq (margin-top) əlavə edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki məzmun mərkəzləşdirilmiş və genişliyi müəyyən bir maksimuma qədər məhdudlaşdırılmış olacaqdır və bu bölmənin üstündə 3 vahid boşluq olacaqdır.

#? 3) " <div class="row"> " - Burda neylədik? Bu kod, HTML-də bir sıra (row) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="row"" hissəsi isə bu bölmənin "bootstrap"un "row" sinifinə aid olduğunu göstərir. "row" sinifi, içərisindəki sütunların (columns) düzgün hizalanmasını təmin edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki sütunlar düzgün hizalanmış olacaqdır.

#? 4) " <div class="col-3"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-3"" hissəsi isə bu bölmənin "bootstrap"un "col-3" sinifinə aid olduğunu göstərir. "col-3" sinifi, bu sütunun genişliyinin 12 sütunlu bir ızgarada (grid) 3 sütun genişliyində olduğunu göstərir. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə, 12 sütunlu bir ızgarada 3 sütun genişliyində olacaqdır.

#? 5) " {% include 'partials/_categories.html' %} " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir şablonu daxil etmək (include) üçün istifadə olunur. "{% include 'partials/_categories.html' %}" hissəsi, "partials" adlı qovluğun içərisindəki "_categories.html" adlı şablonu cari şablona daxil edər. Yəni bu kodu əlavə etdikdən sonra "base.html" adlı şablonda "partials/_categories.html" adlı şablonun içərisindəki kodlar işlənəcək və nəticədə "base.html" adlı şablonda "partials/_categories.html" adlı şablonun içərisindəki kodlar görünəcəkdir.

#? 6) " </div> " - Burda neylədik? "class"ı "col-3" olan "div" elementini bağladıq.

#? 7) " <div class="col-9"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-9"" hissəsi isə bu bölmənin "bootstrap"un "col-9" sinifinə aid olduğunu göstərir. "col-9" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sisteminde 9 sütun genişliyində olduğunu göstərir. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə genişliyi 9 sütun olacaqdır.

#? 8) " <div class="card mb-3"> " - Burda neylədik? Bu kod, HTML-də bir kart (card) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card mb-3"" hissəsi isə bu bölmənin "bootstrap"un "card" sinifinə və "mb-3" sinfinə aid olduğunu göstərir. card sinfi bir kart komponenti yaratmaq üçün istifadə olunur və daxilindəki elementləri xüsusi bir stil (üslub) ilə göstərir. "mb-3" sinfi isə bu blokun (bölmənin) alt hissəsinə 3 vahidlik boşluq (margin-bottom) əlavə edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə xüsusi stilə malik bir kart görünəcək və bu kartın altında 3 vahidlik boşluq buraxılacaqdır.

#? 9) " <div class="row"> " - Burda neylədik? Bu kod, HTML-də bir sıra (row) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="row"" hissəsi isə bu bölmənin "bootstrap"un "row" sinifinə aid olduğunu göstərir. "row" sinifi, içərisindəki sütunların (columns) düzgün hizalanmasını təmin edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki sütunlar düzgün hizalanmış olacaqdır.

#? 10) " <div class="col-md-3"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-3"" hissəsi isə bu bölmənin "bootstrap"un "col-md-3" sinifinə aid olduğunu göstərir. "col-md-3" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 3 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 3 sütun olacaq şəkildə hizalanacaqdır.

#? 11) " <img src="/static/images/{{ blog.image }}" class="img-fluid rounded-start" alt="{{ blog.title }}"> " - Burda neylədik? Bu kod, HTML-də bir şəkil (image) elementi yaratmaq üçün istifadə olunur. <img> teqi bir şəkil elementi yaratmaq üçün istifadə edilir. src atributu nümayiş etdirilmək istənilən şəklin yolunu qeyd edir və burada /static/images/{{ blog.image }} ifadəsindən istifadə edilərək, Django-nun statik fayl idarəetmə sistemi vasitəsilə şəklin ünvanı (yolu) göstərilmişdir. class="img-fluid rounded-start" isə bu şəklin Bootstrap-ın "img-fluid" və "rounded-start" klasslarına aid olduğunu göstərir; "img-fluid" klassı şəklin eninin yerləşdiyi konteynerin eninə görə avtomatik tənzimlənməsini təmin edərkən, "rounded-start" klassı isə şəklin sol tərəfinin yuvarlaqlaşdırılmış kənarlarla görünməsini təmin edir. alt atributu şəkil yüklənmədikdə və ya tapılmadıqda göstəriləcək alternativ mətni təyin edir və burada {{ blog.title }} ifadəsindən istifadə olunaraq şəklin başlığı alternativ mətn kimi qeyd edilmişdir. Yəni, bu kodu əlavə etdikdən sonra veb səhifənizdə {{ blog.image }} dəyişənindəki şəkil göstəriləcək, bu şəkil {{ blog.title }} dəyişənindəki başlıqla alternativ mətn kimi təyin olunacaq, şəkil yerləşdiyi konteynerin ölçüsünə görə avtomatik adaptiv (responsive) olacaq və sol tərəfi yuvarlaqlaşdırılmış kənarlarla görünəcəkdir.

#? 12) " </div> " - Burda neylədik? "class"ı "col-md-3" olan "div" elementini bağladıq.

#? 13) " <div class="col-md-9"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-9"" hissəsi isə bu bölmənin "bootstrap"un "col-md-9" sinifinə aid olduğunu göstərir. "col-md-9" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 9 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 9 sütun olacaq şəkildə hizalanacaqdır.

#? 14) " <div class="card-body"> " - Burda neylədik? Bu kod, HTML-də bir kartın (card) içərisindəki məzmunu (content) yerləşdirmək üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card-body"" hissəsi isə bu bölmənin "bootstrap"un "card-body" sinifinə aid olduğunu göstərir. "card-body" sinifi, bir kartın içərisindəki məzmunu xüsusi bir stil (üslub) ilə göstərir və kartın əsas hissəsini təşkil edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdəki bu bölmə kartın içərisindəki məzmunu xüsusi bir stil ilə göstərəcəkdir.

#? 15) " <h5 class="card-title">{{ blog.title }}</h5> " - Burda neylədik? Bu kod, HTML-də bir başlıq (heading) elementi yaratmaq üçün istifadə olunur. <h5> teqi HTML-də bir başlıq səviyyəsini bildirir və burada card-title klasına sahib bir başlıq yaradılmışdır. {{ blog.title }} ifadəsi isə Django-nun şablon dilində (template language) bir dəyişəni təmsil edir və bu dəyişənin dəyəri blog.title olaraq qeyd olunmuşdur. Yəni, bu kodu əlavə etdikdən sonra veb səhifənizdə blog.title dəyişəninin dəyəri card-title klasına sahib bir başlıq kimi görüntülənəcəkdir.

#? 16) " <p class="card-text">{{ blog.description }}</p> " - Burda neylədik? Bu kod, HTML-də bir paragraf (paragraph) elementi  yaratmaq üçün istifadə olunur. "<p>"" teqi bir paraqraf yaratmaq üçün istifadə edilir. "class="card-text""" hissəsi isə bu paraqrafın Bootstrap-ın "card-text" klasına aid olduğunu göstərir, bu da paraqrafa kart daxilindəki mətn üçün xüsusi bir stil tətbiq edir. "{{ blog.description }}" hissəsi isə paraqrafın görünən mətnini təyin edir və burada "blog.description" dəyişənindəki açıqlama (təsvir) göstərilir. Yəni, bu kodu əlavə etdikdən sonra veb səhifənizdə "blog.description" dəyişənindəki açıqlamanı göstərən bir paraqraf olacaq və bu paraqraf "card-text" klasına aid olduğu üçün kart daxilindəki mətnə xüsusi bir stil tətbiq ediləcəkdir.

#? 17) " </div> " - Burda neylədik? "class"ı "card-body" olan "div" elementini bağladıq.

#? 18) " </div> " - Burda neylədik? "class"ı "col-md-9" olan "div" elementini bağladıq.

#? 19) " </div> " - Burda neylədik? "class"ı "row" olan "div" elementini bağladıq.

#? 20) " </div> " - Burda neylədik? "class"ı "card mb-3" olan "div" elementini bağladıq.

#? 21) " </div> " - Burda neylədik? "class"ı "col-9" olan "div" elementini bağladıq.

#? 22) " </div> " - Burda neylədik? "class"ı "row" olan "div" elementini bağladıq.

#? 23) " </div> " - Burda neylədik? "class"ı "container mt-3" olan "div" elementini bağladıq.

#? 24) " {% endblock %} " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir blokun (block) sonunu göstərir. "content" adlı blokun sonunu göstərmiş oluruq. Yəni bu kodu əlavə etdikdən sonra "index.html" adlı şablonda "content" adlı blokun sonunu göstərmiş oluruq.

#! "blog-details.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 5) Ana səhifədə və "blog" səhifəsində "card"ların hamısı görünməsin deyə "DB Browser (SQLite)" proqramında bəzi kartların "is_active" və "is_home" sahələrini "False" (yanlış) olaraq dəyişdiririk. Yəni "1"dən (doğrudan) çevirib eliyəcəyik "0" (səhv) edirik. Bu o deməkdir ki, bu kartlar ana səhifədə və "blog" səhifəsində görünməyəcəkdir. Yəni, bu kartların "is_active" və "is_home" sahələrini "False" olaraq dəyişdirdikdən sonra, bu kartlar ana səhifədə və "blog" səhifəsində görünməyəcəkdir.

#^ 1) Onun üçün "DB Browser (SQLite)" proqramını açırıq.
#^ 2) "DB Browser (SQLite)" proqramında "Open Database" düyməsinə klikləyirik.
#^ 3) Açılan pəncərədə "myproject" adlı qovluğun içərisində "db.sqlite3" adlı bir fayl var. O faylı seçirik və "Open" düyməsinə klikləyirik.
#^ 5) "myapp_blog" cədvəlində üzərinə gəlib sağ kliklədikdə "Browse Data" seçimini seçirik və bu cədvəldə "id", "title", "image", "description", "is_active" və "is_home" adlı sütunlar görsənəcəkdir və o sütunlar da isə "id"nin altında "1", "title"ın altında "Tam Veb Proqramlaşdırma Kursu", "image"ın altında "all.jpeg", "description"ın altında "Çox gözəl bir kurs", "is_active"ın altında "1" və "is_home"un altında isə "1" yazıldığını görsənəcəkdir. Bu o deməkdir ki, biz uğurla yeni bir qeyd əlavə etmişik və bu qeyd verilənlər bazasında saxlanılmışdır. Bu nümunənin "id" sahəsi avtomatik olaraq 1 olaraq təyin edilmişdir, çünki bu bizim ilk qeydimizdir və Django-nun avtomatik olaraq təyin etdiyi bir sahədir. Bu nümunənin digər sahələri isə bizim təyin etdiyimiz dəyərlərə uyğun gəlir.
#^ 6) Onun üçün "Tam Veb Proqramlaşdırma Kursu" adlı qeydin "is_active" hissəsinin altında yazılan "1"ə klik edirik. O zaman sağ tərəfdə açılan pəncərədə "1" "1" yazılan yerdə ikinci "1" rəqəmini "0" (səhv) edirik və "Apply" düyməsinə klikləyirik. O zaman "is_active" sahəsi "0" (səhv) olaraq dəyişəcəkdir.
#^ 7) Daha sonra "Python kursu" adlı qeydin "is_home" hissəsinin altında yazılan "1"ə klik edirik. O zaman sağ tərəfdə açılan pəncərədə "1" "1" yazılan yerdə ikinci "1" rəqəmini "0" (səhv) edirik və "Apply" düyməsinə klikləyirik. O zaman "is_home" sahəsi "0" (səhv) olaraq dəyişəcəkdir.
#^ 8) Bu dəyişiklikləri yadda saxlamaq üçün yuxarıda yazılan "Write Changes" düyməsinə klikləyirik. O zaman bu dəyişikliklər verilənlər bazasında saxlanacaqdır.


# *******************************


#? 6) Biz bu dəfə "link"in sonuna "admin" əlavə edərək birbaşa "admin" panelinə daxil olacayıq.

#^ 1) Admin panelinə daxil olmaq üçün "link"də belə yazacayıq: 
#* http://127.0.0.1:8000/admin/
#^ Belə yazdıqdan sonra "Enter" düyməsinə kliklədikdə, "admin" panelinə daxil olacağıq və burada istifadəçi adı və şifrə tələb olunacaqdır. 
#^ 2) "shell" ilə istifadəçi adı və şifrə yaradaq. 
#^ 3) Daha sonra "createsuperuser" əmri ilə superuser (yəni admin istifadəçi) yaradaq. Bunun üçün aşağıdakı əmri yazırıq.
#* python manage.py createsuperuser
#^ Belə yazdıqda "Username (leave blank to use 'quliyev'):" çıxacaq və burada istifadəçi adını daxil edirik. Məsələn, "admin" yazırıq və "Enter" düyməsinə klikləyirik. Daha sonra "Email address:" çıxacaq və burada email ünvanını daxil edirik. Məsələn, "vquluyev274@gmail.com" yazırıq və "Enter" düyməsinə klikləyirik. Daha sonra "Password:" çıxacaq və burada şifrəni daxil edirik. Məsələn, "vusal123" yazırıq və "Enter" düyməsinə klikləyirik. Daha sonra "Password (again):" çıxacaq və burada şifrəni təkrar daxil edirik. Məsələn, "vusal123" yazırıq və "Enter" düyməsinə klikləyirik. "Superuser created successfully." mesajı çıxacaq və bu o deməkdir ki, superuser (admin istifadəçi) uğurla yaradılmışdır deməkdir.
#^ 4) Daha sonra səhifəni yeniləyirik və "admin" panelinə daxil olmaq üçün istifadəçi adı və şifrəni daxil edirik. Məsələn, istifadəçi adı "admin" və şifrə "vusal123" yazırıq və "Enter" düyməsinə kliklədikdə, "admin" panelinə daxil olacağıq.

#? 7) "urls.py" adlı faylın içərisində aşağıdakı kodları yazırıq.

# admin.site.site_url = '/user/'

#? 1) " admin.site.site_url = '/user/' " - Burda neylədik? Bu kod, Django-nun admin panelindəki "site_url" atributunu dəyişdirir. "admin.site.site_url" ifadəsi, Django-nun admin panelinin əsas URL'sini təmsil edir. Bu kodu əlavə etdikdən sonra, admin panelindəki "site_url" "/user/" olaraq dəyişəcəkdir. Yəni, bu kodu əlavə etdikdən sonra admin panelindəki "site_url" "/user/" olacaqdır.

#! "urls.py" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#^ 5) Açılan admin səhifəsində "VIEW SITE" adlı bir keçid (link) görsənəcəkdir. Bu keçidə kliklədikdə bizim elədiyimiz proyekt səhifəsi açılacaqdır.
#^ 6) "Users" keçidinə kliklədikdə, "Users" adlı bir səhifə açılacaqdır və burada "admin" adlı istifadəçi görsənəcəkdir. Bu o deməkdir ki, biz uğurla superuser (admin istifadəçi) yaratmışıq və bu istifadəçi admin panelində görsənir.
#^ 7) "ADD USER" deyərək yeni bir istifadəçi əlavə edə bilərik. "ADD USER" keçidinə kliklədikdə, yeni bir səhifə açılacaqdır və burada yeni istifadəçi məlumatlarını daxil edə bilərik. Məsələn, "Username" sahəsinə "Vüsal", "Password" sahəsinə "vusal123", "Password (again)" sahəsinə isə "vusal123" yazırıq və "SAVE" düyməsinə kliklədikdə, yeni bir istifadəçi yaradılacaqdır və bu istifadəçi admin panelində görsənəcəkdir.
#^ 8) Bu dəfə yenidən biz "Users" hissəsinə kliklədikdə, "Vüsal" və "admin" adlı iki istifadəçi görsənəcəkdir. Bu o deməkdir ki, biz uğurla yeni bir istifadəçi əlavə etmişik və bu istifadəçi admin panelində görsənir və "Vüsal" yazılan xananın sonunda "STAFF STATUS" yazısı görsənəcəkdir və o xananın altında "x" işarəsi olacaqdır. Bu o deməkdir ki, "Vüsal" adlı istifadəçi ilə proyektə giriş edə bilərik amma "admin panel"inə daxil ola bilmərik.


# *******************************


#? 9) Onun üçün "myproject" adlı əsas qovluğun içərisində "myapp" adlı qovluğun içərisində olan "admin.py" adlı faylın içərisində aşağıdakı kodları yazırıq.

# from .models import Blog, Category

# admin.site.register(Blog)

# admin.site.register(Category)

#? 1) " from .models import Blog, Category " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir modelin (model) içərisindəki "Blog" və "Category" adlı modelləri cari fayla daxil etmək üçün istifadə olunur. "from .models" ifadəsi, cari faylın yerləşdiyi qovluğun içərisindəki "models.py" adlı fayldan məlumatları daxil etmək üçün istifadə olunur. "import Blog, Category" hissəsi isə "models.py" adlı faylda təyin edilmiş "Blog" və "Category" adlı modelləri cari fayla daxil edir. Yəni bu kodu əlavə etdikdən sonra "admin.py" adlı faylda "Blog" və "Category" adlı modelləri istifadə edə biləcəyik.

#? 2) " admin.site.register(Blog) " - Burda neylədik? Bu kod, Django-nun admin panelində "Blog" modelini qeydiyyatdan keçirmək üçün istifadə olunur. "admin.site.register(Blog)" ifadəsi, "Blog" modelini admin panelində görünən və idarə olunan bir model halına gətirir. Yəni bu kodu əlavə etdikdən sonra admin panelində "Blog" modeli görsənəcəkdir və bu modeli idarə edə biləcəyik.

#? 3) " admin.site.register(Category) " - Burda neylədik? Bu kod, Django-nun admin panelində "Category" modelini qeydiyyatdan keçirmək üçün istifadə olunur. "admin.site.register(Category)" ifadəsi, "Category" modelini admin panelində görünən və idarə olunan bir model halına gətirir. Yəni bu kodu əlavə etdikdən sonra admin panelində "Category" modeli görsənəcəkdir və bu modeli idarə edə biləcəyik.

#^ Bunları yazdıqdan sonra "admin" panelinə daxil olduğumuzda "Blog" və "Category" adlı modellərin görsənəcəyini görəcəyik. Bu o deməkdir ki, biz uğurla "Blog" və "Category" modellərini admin panelinə əlavə etmişik və bu modelləri idarə edə biləcəyik. 
#^ 8) "admin panel"inə daxil olmaq üçün "link"də belə yazırıq:
#* http://127.0.0.1:8000/admin/
#^ Belə yazdıqdan sonra "Enter" düyməsinə kliklədikdə, "admin" panelinə daxil olacağıq və burada biz "Blog" və "Category" modellərinin görsənəcəyini görəcəyik. Bu o deməkdir ki, biz uğurla "Blog" və "Category" modellərini admin panelinə əlavə etmişik və bu modelləri idarə edə biləcəyik.


# *******************************


#& 26) İndi isə "admin" panelində "Blog" modelinə daxil olaraq yeni bir qeyd əlavə edək. Yəni özəlləşdirilmiş bir "class" sinif əlavə edib, təməl "class"ı sinifi istifadə edib üzərinə ekstra elemetlər əlavə edək. Həmçinin "list_display" sahəsi əlavə edək ki, "admin" panelində "Blog" modelindəki qeydlərin hansı sahələrinin görsənəcəyini təyin edək. Əlavə olaraq "list_editable" sahəsi əlavə edək ki, "admin" panelində "Blog" modelindəki qeydlərin hansı sahələrinin redaktə edilə biləcəyini təyin edək. Son olaraq isə "search_fields" sahəsi əlavə edək ki, "admin" panelində "Blog" modelindəki qeydlərin hansı sahələrinə görə axtarış edilə biləcəyini təyin edək.

#? 10) Onun üçün "myproject" adlı əsas qovluğun içərisində "myapp" adlı qovluğun içərisində olan "admin.py" adlı faylın içərisində aşağıdakı kodları yazırıq.

# from .models import Blog, Category

# class BlogAdmin(admin.ModelAdmin):
#     list_display = ("title", "is_active", "is_home",)
#     list_editable = ("is_active", "is_home",) 
#     search_fields = ("title", "description",)

# admin.site.register(Blog, BlogAdmin)

# admin.site.register(Category)

#? 1) " from .models import Blog, Category " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir modelin (model) içərisindəki "Blog" və "Category" adlı modelləri cari fayla daxil etmək üçün istifadə olunur. "from .models" ifadəsi, cari faylın yerləşdiyi qovluğun içərisindəki "models.py" adlı fayldan məlumatları daxil etmək üçün istifadə olunur. "import Blog, Category" hissəsi isə "models.py" adlı faylda təyin edilmiş "Blog" və "Category" adlı modelləri cari fayla daxil edir. Yəni bu kodu əlavə etdikdən sonra "admin.py" adlı faylda "Blog" və "Category" adlı modelləri istifadə edə biləcəyik.

#? 2) " class BlogAdmin(admin.ModelAdmin): " - Burda neylədik? Bu kod, Django-nun admin panelində "Blog" modelini özəlləşdirmək üçün bir sinif (class) yaratmaq üçün istifadə olunur. "class BlogAdmin(admin.ModelAdmin):" ifadəsi, "BlogAdmin" adlı bir sinif yaradır və bu sinif "admin.ModelAdmin" sinifindən miras alır. Bu o deməkdir ki, "BlogAdmin" sinifi "admin.ModelAdmin" sinifinin bütün xüsusiyyətlərini və metodlarını əldə edir və biz bu sinifi istifadə edərək "Blog" modelini admin panelində özəlləşdirə bilərik. Yəni bu kodu əlavə etdikdən sonra "BlogAdmin" adlı bir sinif yaradılmış olacaqdır və bu sinifi istifadə edərək "Blog" modelini admin panelində özəlləşdirə biləcəyik.

#? 3) " list_display = ("title", "is_active", "is_home",) " - Burda neylədik? Bu kod, Django-nun admin panelində "Blog" modelindəki qeydlərin hansı sahələrinin görsənəcəyini təyin etmək üçün istifadə olunur. "list_display" atributu, admin panelindəki siyahıda (list) hansı sahələrin göstəriləcəyini təyin edir. Burada "title", "is_active" və "is_home" sahələri göstərilmişdir, yəni admin panelinde "Blog" modelindeki qeydlərin siyahısında bu sahələr görsənəcəkdir. Yəni bu kodu əlavə etdikdən sonra admin panelinde "Blog" modelindeki qeydlərin siyahısında "title", "is_active" və "is_home" saheleri görsənəcəkdir.

#? 4) " list_editable = ("is_active", "is_home",) " - Burda neylədik? Bu kod, Django-nun admin panelində "Blog" modelindəki qeydlərin hansı sahələrinin redaktə edilə biləcəyini təyin etmək üçün istifadə olunur. "list_editable" atributu, admin panelinde siyahıda (list) hansı sahələrin redaktə edilə bilən (dəyişdirilə bilən) olduğunu təyin edir. Burada is_active və is_home sahələri qeyd olunmuşdur, yəni admin panelində "Blog" modelindəki qeydlərin siyahısında bu sahələr birbaşa redaktə edilə biləcəkdir. Yəni bu kodu əlavə etdikdən sonra admin panelində "Blog" modelindəki qeydlərin siyahısında is_active və is_home sahələri birbaşa dəyişdirilə bilən olacaqdır.

#? 5) " search_fields = ("title", "description",) " - Burda neylədik? Bu kod, Django-nun admin panelində "Blog" modelindəki qeydlərin hansı sahələrinə görə axtarış edilə biləcəyini təyin etmək üçün istifadə olunur. "search_fields" atributu, admin panelində siyahıda (list) hansı sahələrə görə axtarış edilə biləcəyini təyin edir. Burada title və description sahələri qeyd olunmuşdur, yəni admin panelində "Blog" modelindəki qeydlərin siyahısında bu sahələrə görə axtarış etmək mümkün olacaqdır. Yəni bu kodu əlavə etdikdən sonra admin panelində "Blog" modelindəki qeydlərin siyahısında title və description sahələrinə görə axtarış edilə biləcəkdir.

#? 6) " admin.site.register(Blog, BlogAdmin) " - Burda neylədik? Bu kod, Django-nun admin panelində "Blog" modelini "BlogAdmin" adlı özəlləşdirilmiş bir siniflə qeydiyyatdan keçirmək üçün istifadə olunur. "admin.site.register(Blog, BlogAdmin)" ifadəsi, "Blog" modelini admin panelində görünən və idarə olunan bir model halına gətirir və bu modeli "BlogAdmin" adlı siniflə özəlləşdirir. Yəni bu kodu əlavə etdikdən sonra admin panelinde "Blog" modeli görsənəcəkdir və bu modeli "BlogAdmin" adlı siniflə özəlləşdirilmiş şəkildə idarə edə biləcəyik.

#? 7) " admin.site.register(Category) " - Burda neylədik? Bu kod, Django-nun admin panelində "Category" modelini qeydiyyatdan keçirmək üçün istifadə olunur. "admin.site.register(Category)" ifadəsi, "Category" modelini admin panelində görünən və idarə olunan bir model halına gətirir. Yəni bu kodu əlavə etdikdən sonra admin panelinde "Category" modeli görsənəcəkdir və bu modeli idarə edə biləcəyik.


#! "admin.py" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#^ Bunları yazdıqdan sonra "admin" panelinə daxil olduğumuzda "Blog" modelindəki qeydlərin siyahısında "title", "is_active" və "is_home" sahələrinin görsənəcəyini görəcəyik. Həmçinin bu sahələrin birbaşa redaktə edilə biləcəyini görəcəyik və bu sahələrə görə axtarış edə biləcəyimizi görəcəyik. Bu o deməkdir ki, biz uğurla "Blog" modelini admin panelində özəlləşdirmişik və bu modeli idarə edə biləcəyik.
#^ 9) "admin panel"inə daxil olmaq üçün "link"də belə yazırıq:
#* http://127.0.0.1:8000/admin/
#^ Belə yazdıqdan sonra "Enter" düyməsinə kliklədikdə, "admin" panelinə daxil olacağıq və burada biz "Blog" və "Category" modellərinin görsənəcəyini görəcəyik. Bu o deməkdir ki, biz uğurla "Blog" və "Category" modellərini admin panelinə əlavə etmişik və bu modelləri idarə edə biləcəyik.
#^ 10) "Blog" modelinə daxil olduğumuzda, "title", "is_active" və "is_home" sahələrinin görsənəcəyini görəcəyik. Həmçinin bu sahələrin birbaşa redaktə edilə biləcəyini görəcəyik və bu sahələrə görə axtarış edə biləcəyimizi görəcəyik. Bu o deməkdir ki, biz uğurla "Blog" modelini admin panelində özəlləşdirmişik və bu modeli idarə edə biləcəyik.


# *******************************


#& 27) Blog SlugField

#? 1) Ana qovluq olan "myproject" adlı qovluğun içərisində "myapp" adlı qovluğun içərisində olan "models.py" adlı bir fayla aşağıdakı kodları yazırıq.

# class Blog(models.Model):
#     title = models.CharField(max_length=200)
#     image = models.ImageField(max_length=50)
#     description = models.TextField()
#     is_active = models.BooleanField(default=False)
#     is_home = models.BooleanField(default=False)
#     slug = models.SlugField(null=True, unique=True, db_index=True)

# class Category(models.Model):
#     name = models.CharField(max_length=150)    

#? 1) " class Blog(models.Model): " - Burda neylədik? Bu kod, Django-nun model (model) sinifini istifadə edərək bir "Blog" adlı model yaratmaq üçün istifadə olunur. "models.Model" sinifi, Django-nun model sinifidir və bu sinifi miras alaraq yeni bir model yaradırıq. Yəni bu kodu əlavə etdikdən sonra "Blog" adlı bir model yaradılmış olacaqdır.

#? 2) " title = models.CharField(max_length=200) " - Burda neylədik? Bu kod, "Blog" modelinə "title" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.CharField" sinifi,Django-nun simvol sahəsi (character field) klasıdır və bu klasdan istifadə edərək bir simvol sahəsi yaradırıq. "max_length=200" parametri isə bu simvol sahəsininin maksimum uzunluğunu 200 simvol olaraq təyin edir. Yəni bu kodu əlavə etdikdən sonra Blog modelinə title adlı bir simvol sahəsi əlavə olunmuş olacaq və bu sahənin maksimum uzunluğu 200 simvol təşkil edəcəkdir.

#? 3) " image = models.ImageField(max_lenght=50) " - Burda neylədik? Bu kod, "Blog" modelinə "image" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.ImageField" sinifi, Django-nun şəkil sahəsi (image field) klasıdır və bu klasdan istifadə edərək bir şəkil sahəsi yaradırıq. "max_length=50" parametri isə bu şəkil sahəsininin maksimum uzunluğunu 50 simvol olaraq təyin edər. Yəni bu kodu əlavə etdikdən sonra Blog modelinə image adlı bir şəkil sahəsi əlavə olunmuş olacaq və bu sahənin maksimum uzunluğu 50 simvol təşkil edəcəkdir.

#? 4) " description = models.TextField() " - Burda neylədik? Bu kod, "Blog" modelinə "description" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.TextField" sinifi, Django-nun mətn sahəsi (text field) klasıdır və bu klasdan istifadə edərək bir mətn sahəsi yaradırıq. Yani bu kodu əlavə etdikdən sonra Blog modeline description adlı bir mətn sahəsi əlavə etmiş olacaq və bu sahənin uzunluğu hədsiz olacaqtır.

#? 5) " is_active = models.BooleanField(default=False) " - Burda neylədik? Bu kod, "Blog" modelinə "is_active" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.BooleanField" sinifi, Django-nun boolean sahəsi (boolean field) klasıdır və bu klasdan istifadə edərək bir boolean sahəsi yaradırıq. "default=False" parametri isə bu boolean sahəsininin varsayılan (default) dəyərini "False" olaraq təyin edər. Yəni bu kodu əlavə etdikdən sonra Blog modeline "is_active" adlı bir boolean sahəsi əlavə etmiş olacaq və bu sahənin varsayılan dəyəri "False" olacaqdır.

#? 6) " is_home = models.BooleanField(default=False) " - Burda neylədik? Bu kod, "Blog" modelinə "is_home" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.BooleanField" sinifi, Django-nun boolean sahəsi (boolean field) klasıdır və bu klasdan istifadə edərək bir boolean sahəsi yaradırıq. "default=False" parametri isə bu boolean sahəsininin varsayılan (default) dəyərini "False" olaraq təyin edər. Yəni bu kodu əlavə etdikdən sonra Blog modeline "is_home" adlı bir boolean sahəsi əlavə etmiş olacaq və bu sahənin varsayılan dəyəri "False" olacaqdır.

#? 7) " slug = models.SlugField(null=True, unique=True, db_index=True) " - Burda neylədik? Bu kod, "Blog" modelinə "slug" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.SlugField" sinifi, Django-nun slug sahəsi (slug field) klasıdır və bu klasdan istifadə edərək bir slug sahəsi yaradırıq. "null=True" parametri isə bu sahənin boş (null) ola biləcəyini təyin edir. "unique=True" parametri isə bu sahənin unikal (təkrarsız) olmalı olduğunu bildirir. "db_index=True" parametri isə bu sahənin verilənlər bazasında indekslənməli olduğunu göstərir. Yəni bu kodu əlavə etdikdən sonra Blog modelinə slug adlı bir slug sahəsi əlavə edilmiş olacaq və bu sahənin boş ola biləcəyi, unikal olması və verilənlər bazasında indekslənməli olduğu təyin edilmiş olacaqdır.

#? 8) " class Category(models.Model): " - Burda neylədik? Bu kod, Django-nun model (model) sinifini istifadə edərək bir "Category" adlı model yaratmaq üçün istifadə olunur. "models.Model" sinifi, Django-nun model sinifidir və bu sinifi miras alaraq yeni bir model yaradırıq. Yəni bu kodu əlavə etdikdən sonra "Category" adlı bir model yaradılmış olacaqdır.

#? 9) " name = models.CharField(max_length=150) " - Burda neylədik? Bu kod, "Category" modelinə "name" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.CharField" sinifi,Django-nun simvol sahəsi (character field) klasıdır və bu klasdan istifadə edərək bir simvol sahəsi yaradırıq. "max_length=150" parametri isə bu simvol sahəsininin maksimum uzunluğunu 150 simvol olaraq təyin edir. Yəni bu kodu əlavə etdikdən sonra Category modeline name adlı bir simvol sahəsi əlavə olunmuş olacaq və bu sahənin maksimum uzunluğu 150 simvol təşkil edəcəkdir.

#! "models.py" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#^ 11) Bunu yazdıqdan sonra yeni bir miqrasiya (migration) faylı yaradacağıq. Onun üçün terminalda aşağıdakı əmri yazırıq:
#* python manage.py makemigrations
#^ Bu əmri işlətdikdə "Migrations for 'myapp':", "myapp/migrations/0002_blog_slug.py", "+ Add field slug to blog" kimi mesajlar görsənəcəkdir. Bu mesajlar, yeni bir miqrasiya faylı yaradıldığını və bu miqrasiya faylında "Blog" modelinə "slug" adlı bir sahənin əlavə edildiyini göstərir. Yəni bu əmri işlətdikdən sonra yeni bir miqrasiya faylı yaradılmış olacaqdır və bu miqrasiya faylında "Blog" modelinə "slug" adlı bir sahənin əlavə edildiyi təyin edilmiş olacaqdır. Həmçinin ana qovluq olan "myproject"in içərisində də "migrations" adlı bir qovluq yaradılacaq və o qovluğun içində "0002_blog_slug.py" adlı bir fayl yaradılacaqdır. Bu o deməkdir ki, yeni bir miqrasiya faylı yaradılmışdır və bu miqrasiya faylında "Blog" modelinə "slug" adlı bir sahənin əlavə edildiyi təyin edilmişdir.
#^ 12) Daha sonra bu miqrasiyanı tətbiq etmək üçün aşağıdakı əmri yazırıq:
#* python manage.py migrate
#^ Bu əmri işlətdikdə "Applying myapp.0002_blog_slug... OK" kimi mesaj görsənəcəkdir. Bu mesaj, Django-nun bu miqrasiyanı uğurla tətbiq etdiyini göstərir. Yəni bu əmri işlətdikdən sonra bu miqrasiya tətbiq edilmiş olacaqdır və "Blog" modelinə "slug" adlı bir sahə əlavə edilmiş olacaqdır. Həmçinin verilənlər bazasında "Blog" modelinə "slug" adlı bir sahə əlavə edilmiş olacaqdır. Bu o deməkdir ki, yeni bir sahə əlavə edilmişdir və bu sahə verilənlər bazasında da əlavə edilmişdir.
#^ 13) Daha sonra "DB Browser (SQLite)" proqramını açırıq.
#^ 14) "DB Browser (SQLite)" proqramında "Open Database" düyməsinə klikləyirik.
#^ 15) Açılan pəncərədə "myproject" adlı qovluğun içərisində "db.sqlite3" adlı bir fayl var. O faylı seçirik və "Open" düyməsinə klikləyirik.
#^ 16) "myapp_blog" cədvəlində üzərinə gəlib sağ kliklədikdə "Browse Data" seçimini seçirik və bu cədvəldə "id", "title", "image", "description", "is_active" və "is_home" adlı sütunlar görsənəcəkdir. Əlavə olaraq "slug" adlı bir sütun da görsənəcəkdir və o sütunun altındakı xanalara klik etdikdə "NULL" yazıldığını görsənəcəkdir. Bu o deməkdir ki, "Blog" modelinə "slug" adlı bir sahə əlavə edilmişdir və bu sahənin dəyəri boş (null) olaraq təyin edilmişdir. Yəni bu o deməkdir ki, yeni bir sahə əlavə edilmişdir və bu sahənin dəyəri boş olaraq təyin edilmişdir.


#& 28) "NULL" dəyərlərini doldurmaq.

#^ 17) Öncə "shell"ə daxil olmaq üçün terminalda aşağıdakı əmri yazırıq.
#* python manage.py shell
#^ Bu əmri işlətdikdə terminalda ython 3.13.5 (tags/v3.13.5:6cb20a2, Jun 11 2025, 16:15:46) [MSC v.1943 64 bit (AMD64)] on win32 Type "help", "copyright", "credits" or "license" for more information." kimi mesajlar görsənəcəkdir. Bu mesajlar, Python-un interaktiv mühitinə daxil olduğumuzu göstərir. Bu o deməkdir ki, artıq biz Python kodlarını birbaşa terminalda yaza və işlədə bilərik.
#^ 18) Daha sonra "slugify" funksiyasını daxil etmək üçün aşağıdakı kodu yazırıq.
#* from django.utils.text import slugify
#^ Bu əmr "slugify" funksiyasını Django-nun "utils.text" modulundan daxil edir. "slugify" funksiyası, verilən bir mətnin slug formatına çevrilməsini təmin edir. Yəni bu kodu əlavə etdikdən sonra "slugify" funksiyasını istifadə edə biləcəyik və bu funksiya ilə mətnləri slug formatına çevirə biləcəyik.
#^ 19) İndi isə "slugify" funksiyasını istifadə edərək bir mətn göndərərək onun slug formatına çevrilməsini görək. Bunun üçün aşağıdakı kodu yazırıq.
#* slugify("Tam Veb Proqramlaşdırma Kursu")
#^ 20) Daha sonra "shell" modundan çıxırıq. Bunun üçün aşağıdakı kodu yazırıq.
#* quit() 
#^ Bu kodu yazdıqda biz artıq "shell" modundan çıxmış olacağıq və terminala geri dönəcəyik. Bu o deməkdir ki, artıq biz Python kodlarını birbaşa terminalda yaza və işlədə bilməyəcəyik, çünki biz artıq Python-un interaktiv mühitindən çıxmışıq. Bu o deməkdir ki, biz artıq terminalda normal əmrləri yazaraq layihəmizi idarə edə biləcəyik.

#? 1) Ana qovluq olan "myproject" adlı qovluğun içərisində "myapp" adlı qovluğun içərisində olan "models.py" adlı bir fayla aşağıdakı kodları yazırıq.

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

#? 1) " from django.utils.text import slugify " - Burda neylədik? Bu kod, Django-nun "utils.text" modulundan "slugify" funksiyasını daxil etmək üçün istifadə olunur. "slugify" funksiyası, verilən bir mətnin slug formatına çevrilməsini təmin edir. Yəni bu kodu əlavə etdikdən sonra "slugify" funksiyasını istifadə edə biləcəyik və bu funksiya ilə mətnləri slug formatına çevirə biləcəyik.

#? 2) " class Blog(models.Model): " - Burda neylədik? Bu kod, Django-nun model (model) sinifini istifadə edərək bir "Blog" adlı model yaratmaq üçün istifadə olunur. "models.Model" sinifi, Django-nun model sinifidir və bu sinifi miras alaraq yeni bir model yaradırıq. Yəni bu kodu əlavə etdikdən sonra "Blog" adlı bir model yaradılmış olacaqdır.

#? 3) " title = models.CharField(max_length=200) " - Burda neylədik? Bu kod, "Blog" modelinə "title" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.CharField" sinifi,Django-nun simvol sahəsi (character field) klasıdır və bu klasdan istifadə edərək bir simvol sahəsi yaradırıq. "max_length=200" parametri isə bu simvol sahəsininin maksimum uzunluğunu 200 simvol olaraq təyin edir. Yəni bu kodu əlavə etdikdən sonra Blog modelinə title adlı bir simvol sahəsi əlavə olunmuş olacaq və bu sahənin maksimum uzunluğu 200 simvol təşkil edəcəkdir.

#? 4) " image = models.ImageField(max_lenght=50) " - Burda neylədik? Bu kod, "Blog" modelinə "image" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.ImageField" sinifi, Django-nun şəkil sahəsi (image field) klasıdır və bu klasdan istifadə edərək bir şəkil sahəsi yaradırıq. "max_length=50" parametri isə bu şəkil sahəsininin maksimum uzunluğunu 50 simvol olaraq təyin edər. Yəni bu kodu əlavə etdikdən sonra Blog modelinə image adlı bir şəkil sahəsi əlavə olunmuş olacaq və bu sahənin maksimum uzunluğu 50 simvol təşkil edəcəkdir.

#? 5) " description = models.TextField() " - Burda neylədik? Bu kod, "Blog" modelinə "description" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.TextField" sinifi, Django-nun mətn sahəsi (text field) klasıdır və bu klasdan istifadə edərək bir mətn sahəsi yaradırıq. Yani bu kodu əlavə etdikdən sonra Blog modeline description adlı bir mətn sahəsi əlavə etmiş olacaq və bu sahənin uzunluğu hədsiz olacaqtır.

#? 6) " is_active = models.BooleanField(default=False) " - Burda neylədik? Bu kod, "Blog" modelinə "is_active" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.BooleanField" sinifi, Django-nun boolean sahəsi (boolean field) klasıdır və bu klasdan istifadə edərək bir boolean sahəsi yaradırıq. "default=False" parametri isə bu boolean sahəsininin varsayılan (default) dəyərini "False" olaraq təyin edər. Yəni bu kodu əlavə etdikdən sonra Blog modeline "is_active" adlı bir boolean sahəsi əlavə etmiş olacaq və bu sahənin varsayılan dəyəri "False" olacaqdır.

#? 7) " is_home = models.BooleanField(default=False) " - Burda neylədik? Bu kod, "Blog" modelinə "is_home" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.BooleanField" sinifi, Django-nun boolean sahəsi (boolean field) klasıdır və bu klasdan istifadə edərək bir boolean sahəsi yaradırıq. "default=False" parametri isə bu boolean sahəsininin varsayılan (default) dəyərini "False" olaraq təyin edər. Yəni bu kodu əlavə etdikdən sonra Blog modeline "is_home" adlı bir boolean sahəsi əlavə etmiş olacaq və bu sahənin varsayılan dəyəri "False" olacaqdır.

#? 8) " slug = models.SlugField(null=True, blank=True, unique=True, db_index=True) " - Burda neylədik? Bu kod, "Blog" modelinə "slug" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.SlugField" sinifi, Django-nun slug sahəsi (slug field) klasıdır və bu klasdan istifadə edərək bir slug sahəsi yaradırıq. "null=True" parametri isə bu sahənin boş (null) ola biləcəyini təyin edir. "blank=True" parametri isə bu sahənin formda boş buraxıla biləcəyini təyin eder. "unique=True" parametri ise bu sahənin unikal (təkrarsız) olmalı olduğunu bildirir. "db_index=True" parametri ise bu sahənin verilənlər bazasında indekslənməli olduğunu göstərir. Yəni bu kodu əlavə etdikdən sonra Blog modelinə slug adlı bir slug sahəsi əlavə edilmiş olacaq və bu sahənin boş ola biləcəyi, formda boş buraxıla biləcəyini, unikal olması ve verilənler bazasında indekslənməsi təyin edilmiş olacaqdır.

#? 9) " def __str__(self): " - Burda neylədik? Bu kod, Django-nun model sinifində "__str__" adlı bir metod (method) təyin etmək üçün istifadə olunur. "__str__" metodu, bir modelin nümunəsinin (instance) string (mətn) olaraq necə görsənəcəyini təyin edir. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri string olaraq "self.name" sahəsini göstərəcəkdir. Bu o deməkdir ki, "Category" modelinin nümunələri string olaraq "name" sahəsini göstərəcəkdir.

#? 10) " return f"{self.title}" " - Burda neylədik? Bu kod, "__str__" metodunun geri dönüş (return) dəyərini təyin etmək üçün istifadə olunur. "f"{self.title}"" ifadəsi, Python-un f-string formatlama (formatting) sintaksisidir və bu sintaksis ilə "self.title" sahəsinin dəyərini string olaraq geri döndürür. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri string olarak "title" sahəsinin dəyərini göstərəcəkdir.

#? 11) " def save(self, *args, **kwargs): " - Burda neylədik? Bu kod, Django-nun model sinifində "save" adlı bir metod (method) təyin etmək üçün istifadə olunur. "save" metodu, bir modelin nümunəsinin verilənlər bazasına qeyd edilməsi (saved) prosesini idarə edir. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri qeyd edilmədən öncə bu "save" metodu çalışacaq və bu metod içində göstərilən əməliyyatlar icra ediləcəkdir.

#? 12) " self.slug = slugify(self.title) " - Burda neylədik? Bu kod, "save" metodunun içərisində "self.slug" sahəsinin dəyərini təyin etmək üçün istifadə olunur. "slugify(self.title)" ifadəsi, "self.title" sahəsinin dəyərini slug formatına çevirir və bu dəyəri "self.slug" sahəsinə təyin edər. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri (obyektləri) yaddaşa verilməzdən (qeyd edilməzdən) əvvəl slug sahəsi title sahəsinin slug formatına çevrilmiş dəyərini alacaqdır.

#? 13) " super().save(*args, **kwargs) " - Burda neylədik? Bu kod, "save" metodunun içərisində Django-nun model sinifinin orijinal (original) "save" metodunu çağırmaq (call) üçün istifadə olunur. super() ifadəsi Django-nun model sinfinin orijinal save metodunu əldə etməyə imkan verir və bu metodu çağıraraq modelin nümunəsinin (obyektinin) verilənlər bazasına qeyd edilməsini təmin edir. *args və kwargs ifadələri isə bu metodu çağırarkən ötürülən bütün arqumentləri (arguments) və açar sözü arqumentlərini (keyword arguments) orijinal save metoduna ötürməyə yarayır. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri (obyektləri) yaddaşa verilməzdən əvvəl slug sahəsi title sahəsinin slug formatına çevrilmiş dəyərini alacaq və daha sonra modelin nümunəsi verilənlər bazasına qeyd ediləcəkdir.

#? 14) " class Category(models.Model) " - Burda neylədik? Bu kod, Django-nun model (model) sinifini istifadə edərək bir "Category" adlı model yaratmaq üçün istifadə olunur. "models.Model" sinifi, Django-nun model sinifidir və bu sinifi miras alaraq yeni bir model yaradırıq. Yəni bu kodu əlavə etdikdən sonra "Category" adlı bir model yaradılmış olacaqdır.
        
#? 15) " name = models.CharField(max_length=150) " - Burda neylədik? Bu kod, "Category" modelinə "name" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.CharField" sinifi, Django-nun simvol sahəsi (character field) klasıdır və bu klasdan istifadə edərək bir simvol sahəsi yaradırıq. "max_length=150" parametri isə bu simvol sahəsininin maksimum uzunluğunu 150 simvol olaraq təyin edir. Yəni bu kodu əlavə etdikdən sonra Category modeline name adlı bir simvol sahəsi əlavə olunmuş olacaq və bu sahənin maksimum uzunluğu 150 simvol təşkil edəcəkdir.

#? 16) " def __str__(self): " - Burda neylədik? Bu kod, Django-nun model sinifində "__str__" adlı bir metod (method) təyin etmək üçün istifadə olunur. "__str__" metodu, bir modelin nümunəsinin (instance) string (mətn) olaraq necə görsənəcəyini təyin edir. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri string olarak "self.name" sahəsini göstərəcəkdir. Bu o deməkdir ki, "Category" modelinin nümunələri string olarak "name" sahəsini göstərəcəkdir.
   
#? 17) " return self.name " - Burda neylədik? Bu kod, "__str__" metodunun geri dönüş (return) dəyərini təyin etmək üçün istifadə olunur. "self.name" ifadəsi, "name" sahəsinin dəyərini geri döndürür. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümuneleri string olarak "name" sahəsinin dəyərini göstərəcəkdir.

#! "models.py" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#^ Bunları yazdıqdan sonra "admin" panelinə daxil olaraq məlumatları "save" edərkən "slug" sahəsinin avtomatik olaraq "title" sahəsinin slug formatına çevrildiyini görəcəyik. Bu o deməkdir ki, biz uğurla "save" metodunu özəlləşdirmişik və bu metodun içərisində "slugify" funksiyasını istifadə edərək "slug" sahəsinin dəyərini təyin etmişik.
#^ 21) "admin panel"inə daxil olmaq üçün "link"də belə yazırıq:
#* http://127.0.0.1:8000/admin/
#^ Belə yazdıqdan sonra "Enter" düyməsinə kliklədikdə, "admin" panelinə daxil olacağıq və burada biz "Blog" və "Category" modellərinin görsənəcəyini görəcəyik. Bu o deməkdir ki, biz uğurla "Blog" və "Category" modellərini admin panelinə əlavə etmişik və bu modelləri idarə edə biləcəyik.
#^ 22) "Blog" modelinə daxil olduğumuzda, "title", "is_active" və "is_home" sahələrinin görsənəcəyini görəcəyik. Həmçinin bu sahələrin birbaşa redaktə edilə biləcəyini görəcəyik və bu sahələrə görə axtarış edə biləcəyimizi görəcəyik. Bu o deməkdir ki, biz uğurla "Blog" modelini admin panelində özəlləşdirmişik və bu modeli idarə edə biləcəyik.
#^ 23) Daha sonra "Blog"da olanları bir - bir "save" edəcəyik. İlk olaraq birinci olan "JavaScript kursu"ndan başlayaq.
#^ 24) Onun üçün "JavaScript kursu" adlı qeydin üzərinə klikləyirik və açılan pəncərədə "title" sahəsində "JavaScript kursu" yazıldığını görəcəyik. "slug" sahəsi isə boş (null) olacaqdır. Bu o deməkdir ki, bu qeydin slug sahəsinin dəyəri təyin edilməmişdir. Daha sonra biz "SAVE" düyməsinə klikləyirik və bu qeydi yaddaşa veririk. Yaddaşa verdikdən sonra yəni "SAVE" düyməsinə kliklədikdən sonra hər ehtimal öncəki səhifəyə qayıdaq və yenidən "JavaScript kursu" adlı qeydin üzərinə klikləyək. Bu dəfə "slug" sahəsində "javascript-kursu" yazıldığını görəcəyik. Bu o deməkdir ki, bu qeydin slug sahəsinin dəyəri təyin edilmişdir və bu dəyər "title" sahəsinin slug formatına çevrilmiş halıdır. Yəni bu o deməkdir ki, biz uğurla "save" metodunu özəlləşdirmişik və bu metodun içərisində "slugify" funksiyasını istifadə edərək "slug" sahəsinin dəyərini təyin etmişik.
#^ 25) Daha sonra ikinci qeyd olan "Python kursu" adlı qeydin üzərinə klikləyirik və açılan pəncərədə "title" sahəsində "Python kursu" yazıldığını görəcəyik. "slug" sahəsi isə boş (null) olacaqdır. Bu o deməkdir ki, bu qeydin slug sahəsinin dəyəri təyin edilməmişdir. Daha sonra biz "SAVE" düyməsinə klikləyirik və bu qeydi yaddaşa veririk. Yaddaşa verdikdən sonra yəni "SAVE" düyməsinə kliklədikdən sonra hər ehtimal öncəki səhifəyə qayıdaq və yenidən "Python kursu" adlı qeydin üzərinə klikləyək. Bu dəfə "slug" sahəsində "python-kursu" yazıldığını görəcəyik. Bu o deməkdir ki, bu qeydin slug sahəsinin dəyəri təyin edilmişdir və bu dəyər "title" sahəsinin slug formatına çevrilmiş halıdır. Yəni bu o deməkdir ki, biz uğurla "save" metodunu özəlləşdirmişik və bu metodun içərisində "slugify" funksiyasını istifadə edərək "slug" sahəsinin dəyərini təyin etmişik.
#^ 26) Son olaraq isə "Tam Veb Proqramlaşdırma Kursu - Telimi" adlı qeydin üzərinə klikləyirik və açılan pəncərədə "title" sahəsində "Tam Veb Proqramlaşdırma Kursu - Telimi" yazıldığını görəcəyik. "slug" sahəsi isə boş (null) olacaqdır. Bu o deməkdir ki, bu qeydin slug sahəsinin dəyəri təyin edilməmişdir. Daha sonra biz "SAVE" düyməsinə klikləyirik və bu qeydi yaddaşa veririk. Yaddaşa verdikdən sonra yəni "SAVE" düyməsinə kliklədikdən sonra hər ehtimal öncəki səhifəyə qayıdaq və yenidən "Tam Veb Proqramlaşdırma Kursu - Telimi" adlı qeydin üzərinə klikləyək. Bu dəfə "slug" sahəsində "tam-veb-proqramlasdirma-kursu-telimi" yazıldığını görəcəyik. Bu o deməkdir ki, bu qeydin slug sahəsinin dəyəri təyin edilmişdir və bu dəyər "title" sahəsinin slug formatına çevrilmiş halıdır. Yəni bu o deməkdir ki, biz uğurla "save" metodunu özəlləşdirmişik və bu metodun içərisində "slugify" funksiyasını istifadə edərək "slug" sahəsinin dəyərini təyin etmişik.
#^ 27) Daha sonra "DB Browser (SQLite)" proqramını açırıq.
#^ 28) "DB Browser (SQLite)" proqramında "Open Database" düyməsinə klikləyirik.
#^ 29) Açılan pəncərədə "myproject" adlı qovluğun içərisində "db.sqlite3" adlı bir fayl var. O faylı seçirik və "Open" düyməsinə klikləyirik.
#^ 30) "myapp_blog" cədvəlində üzərinə gəlib sağ kliklədikdə "Browse Data" seçimini seçirik və bu cədvəldə "id", "title", "image", "description", "is_active" və "is_home" adlı sütunlar görsənəcəkdir. Əlavə olaraq "slug" adlı bir sütun da görsənəcəkdir və o sütunun altındakı xanalara klik etdikdə "NULL" yazılmadığını görəvəyik. Yəni məlumat bazasında ilk olan "Tam Veb Proqramlaşdırma Kursu - Telimi" adlı qeydin slug sahəsinin dəyəri "tam-veb-proqramlasdirma-kursu-telimi", ikinci olan "Python kursu" adlı qeydin slug sahəsinin dəyəri "python-kursu" və üçüncü olan "JavaScript kursu" adlı qeydin slug sahəsinin dəyəri isə "javascript-kursu" olduğunu görəcəyik. Bu o deməkdir ki, məlumat bazasında "Blog" modelinə "slug" adlı bir sahə əlavə edilmişdir və bu sahənin dəyəri boş (null) olaraq təyin edilməmişdir, əksinə bu sahənin dəyəri "title" sahəsinin slug formatına çevrilmiş halıdır. Yəni bu o deməkdir ki, yeni bir sahə əlavə edilmişdir və bu sahənin dəyəri boş olaraq təyin edilməmişdir, əksinə bu sahənin dəyəri "title" sahəsinin slug formatına çevrilmiş halıdır.


#& 29) Yeni bir "migration" yaradaq və yeni kurslar əlavə edək. Həmçinin "NULL" dəyərlərini "yalnız oxuna bilən" (read-only) edək.

#? 1) Ana qovluq olan "myproject" adlı qovluğun içərisində "myapp" adlı qovluğun içərisində olan "models.py" adlı bir fayla aşağıdakı kodları yazırıq.

# from django.utils.text import slugify

# class Blog(models.Model):
#     title = models.CharField(max_length=200)
#     image = models.ImageField(max_length=50)
#     description = models.TextField()
#     is_active = models.BooleanField(default=False)
#     is_home = models.BooleanField(default=False)
#     slug = models.SlugField(null=False, blank=True, unique=True, db_index=True, editable=False)
    
#     def __str__(self):
#         return f"{self.title}"
    
#     def save(self, *args, **kwargs):
#         self.slug = slugify(self.title)
#         super().save(*args, **kwargs)
        
    
# class Category(models.Model):
#     name = models.CharField(max_length=150)
    
#     def __str__(self):
#         return self.name

#? 1) " from django.utils.text import slugify " - Burda neylədik? Bu kod, Django-nun "utils.text" modulundan "slugify" funksiyasını daxil etmək üçün istifadə olunur. "slugify" funksiyası, verilən bir mətnin slug formatına çevrilməsini təmin edir. Yəni bu kodu əlavə etdikdən sonra "slugify" funksiyasını istifadə edə biləcəyik və bu funksiya ilə mətnləri slug formatına çevirə biləcəyik.

#? 2) " class Blog(models.Model): " - Burda neylədik? Bu kod, Django-nun model (model) sinifini istifadə edərək bir "Blog" adlı model yaratmaq üçün istifadə olunur. "models.Model" sinifi, Django-nun model sinifidir və bu sinifi miras alaraq yeni bir model yaradırıq. Yəni bu kodu əlavə etdikdən sonra "Blog" adlı bir model yaradılmış olacaqdır.

#? 3) " title = models.CharField(max_length=200) " - Burda neylədik? Bu kod, "Blog" modelinə "title" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.CharField" sinifi,Django-nun simvol sahəsi (character field) klasıdır və bu klasdan istifadə edərək bir simvol sahəsi yaradırıq. "max_length=200" parametri isə bu simvol sahəsininin maksimum uzunluğunu 200 simvol olaraq təyin edir. Yəni bu kodu əlavə etdikdən sonra Blog modelinə title adlı bir simvol sahəsi əlavə olunmuş olacaq və bu sahənin maksimum uzunluğu 200 simvol təşkil edəcəkdir.

#? 4) " image = models.ImageField(max_lenght=50) " - Burda neylədik? Bu kod, "Blog" modelinə "image" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.ImageField" sinifi, Django-nun şəkil sahəsi (image field) klasıdır və bu klasdan istifadə edərək bir şəkil sahəsi yaradırıq. "max_length=50" parametri isə bu şəkil sahəsininin maksimum uzunluğunu 50 simvol olaraq təyin edər. Yəni bu kodu əlavə etdikdən sonra Blog modelinə image adlı bir şəkil sahəsi əlavə olunmuş olacaq və bu sahənin maksimum uzunluğu 50 simvol təşkil edəcəkdir.

#? 5) " description = models.TextField() " - Burda neylədik? Bu kod, "Blog" modelinə "description" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.TextField" sinifi, Django-nun mətn sahəsi (text field) klasıdır və bu klasdan istifadə edərək bir mətn sahəsi yaradırıq. Yani bu kodu əlavə etdikdən sonra Blog modeline description adlı bir mətn sahəsi əlavə etmiş olacaq və bu sahənin uzunluğu hədsiz olacaqtır.

#? 6) " is_active = models.BooleanField(default=False) " - Burda neylədik? Bu kod, "Blog" modelinə "is_active" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.BooleanField" sinifi, Django-nun boolean sahəsi (boolean field) klasıdır və bu klasdan istifadə edərək bir boolean sahəsi yaradırıq. "default=False" parametri isə bu boolean sahəsininin varsayılan (default) dəyərini "False" olaraq təyin edər. Yəni bu kodu əlavə etdikdən sonra Blog modeline "is_active" adlı bir boolean sahəsi əlavə etmiş olacaq və bu sahənin varsayılan dəyəri "False" olacaqdır.

#? 7) " is_home = models.BooleanField(default=False) " - Burda neylədik? Bu kod, "Blog" modelinə "is_home" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.BooleanField" sinifi, Django-nun boolean sahəsi (boolean field) klasıdır və bu klasdan istifadə edərək bir boolean sahəsi yaradırıq. "default=False" parametri isə bu boolean sahəsininin varsayılan (default) dəyərini "False" olaraq təyin edər. Yəni bu kodu əlavə etdikdən sonra Blog modeline "is_home" adlı bir boolean sahəsi əlavə etmiş olacaq və bu sahənin varsayılan dəyəri "False" olacaqdır.

#? 8) " slug = models.SlugField(null=False, blank=True, unique=True, db_index=True, editable=False) " - Burda neylədik? Bu kod, "Blog" modelinə "slug" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.SlugField" sinifi, Django-nun slug sahəsi (slug field) klasıdır və bu klasdan istifadə edərək bir slug sahəsi yaradırıq. "null=False" parametri isə bu sahənin boş (null) ola bilməyəcəyini təyin edir. "blank=True" parametri isə bu sahənin formda boş buraxıla biləcəyini təyin edər. "unique=True" parametri isə bu sahənin unikal (təkrarsız) olmalı olduğunu bildirir. "db_index=True" parametri isə bu sahənin verilənlər bazasında indekslənməli olduğunu göstərir. "editable=False" parametri isə bu sahənin admin panelinde redaktə edilə bilməyəcəyini göstərir. Yəni bu kodu əlavə etdikdən sonra Blog modelinə slug adlı bir slug sahəsi əlavə edilmiş olacaq və bu sahənin boş olamayacağı, formda boş buraxıla biləcəyi, unikal olması, verilənlər bazasında indekslənməsi və admin panelində redaktə ediləməyəcəyi təyin edilmiş olacaqdır.

#? 9) " def __str__(self): " - Burda neylədik? Bu kod, Django-nun model sinifində "__str__" adlı bir metod (method) təyin etmək üçün istifadə olunur. "__str__" metodu, bir modelin nümunəsinin (instance) string (mətn) olaraq necə görsənəcəyini təyin edir. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri string olaraq "self.name" sahəsini göstərəcəkdir. Bu o deməkdir ki, "Category" modelinin nümunələri string olaraq "name" sahəsini göstərəcəkdir.

#? 10) " return f"{self.title}" " - Burda neylədik? Bu kod, "__str__" metodunun geri dönüş (return) dəyərini təyin etmək üçün istifadə olunur. "f"{self.title}"" ifadəsi, Python-un f-string formatlama (formatting) sintaksisidir və bu sintaksis ilə "self.title" sahəsinin dəyərini string olaraq geri döndürür. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri string olarak "title" sahəsinin dəyərini göstərəcəkdir.

#? 11) " def save(self, *args, **kwargs): " - Burda neylədik? Bu kod, Django-nun model sinifində "save" adlı bir metod (method) təyin etmək üçün istifadə olunur. "save" metodu, bir modelin nümunəsinin verilənlər bazasına qeyd edilməsi (saved) prosesini idarə edir. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri qeyd edilmədən öncə bu "save" metodu çalışacaq və bu metod içində göstərilən əməliyyatlar icra ediləcəkdir.

#? 12) " self.slug = slugify(self.title) " - Burda neylədik? Bu kod, "save" metodunun içərisində "self.slug" sahəsinin dəyərini təyin etmək üçün istifadə olunur. "slugify(self.title)" ifadəsi, "self.title" sahəsinin dəyərini slug formatına çevirir və bu dəyəri "self.slug" sahəsinə təyin edər. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri (obyektləri) yaddaşa verilməzdən (qeyd edilməzdən) əvvəl slug sahəsi title sahəsinin slug formatına çevrilmiş dəyərini alacaqdır.

#? 13) " super().save(*args, **kwargs) " - Burda neylədik? Bu kod, "save" metodunun içərisində Django-nun model sinifinin orijinal (original) "save" metodunu çağırmaq (call) üçün istifadə olunur. super() ifadəsi Django-nun model sinfinin orijinal save metodunu əldə etməyə imkan verir və bu metodu çağıraraq modelin nümunəsinin (obyektinin) verilənlər bazasına qeyd edilməsini təmin edir. *args və kwargs ifadələri isə bu metodu çağırarkən ötürülən bütün arqumentləri (arguments) və açar sözü arqumentlərini (keyword arguments) orijinal save metoduna ötürməyə yarayır. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri (obyektləri) yaddaşa verilməzdən əvvəl slug sahəsi title sahəsinin slug formatına çevrilmiş dəyərini alacaq və daha sonra modelin nümunəsi verilənlər bazasına qeyd ediləcəkdir.

#? 14) " class Category(models.Model) " - Burda neylədik? Bu kod, Django-nun model (model) sinifini istifadə edərək bir "Category" adlı model yaratmaq üçün istifadə olunur. "models.Model" sinifi, Django-nun model sinifidir və bu sinifi miras alaraq yeni bir model yaradırıq. Yəni bu kodu əlavə etdikdən sonra "Category" adlı bir model yaradılmış olacaqdır.
        
#? 15) " name = models.CharField(max_length=150) " - Burda neylədik? Bu kod, "Category" modelinə "name" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.CharField" sinifi, Django-nun simvol sahəsi (character field) klasıdır və bu klasdan istifadə edərək bir simvol sahəsi yaradırıq. "max_length=150" parametri isə bu simvol sahəsininin maksimum uzunluğunu 150 simvol olaraq təyin edir. Yəni bu kodu əlavə etdikdən sonra Category modeline name adlı bir simvol sahəsi əlavə olunmuş olacaq və bu sahənin maksimum uzunluğu 150 simvol təşkil edəcəkdir.

#? 16) " def __str__(self): " - Burda neylədik? Bu kod, Django-nun model sinifində "__str__" adlı bir metod (method) təyin etmək üçün istifadə olunur. "__str__" metodu, bir modelin nümunəsinin (instance) string (mətn) olaraq necə görsənəcəyini təyin edir. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri string olarak "self.name" sahəsini göstərəcəkdir. Bu o deməkdir ki, "Category" modelinin nümunələri string olarak "name" sahəsini göstərəcəkdir.
   
#? 17) " return self.name " - Burda neylədik? Bu kod, "__str__" metodunun geri dönüş (return) dəyərini təyin etmək üçün istifadə olunur. "self.name" ifadəsi, "name" sahəsinin dəyərini geri döndürür. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümuneleri string olarak "name" sahəsinin dəyərini göstərəcəkdir.

#! "models.py" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 2) Daha sonra "myproject" adlı əsas qovluğun içərisində "myapp" adlı qovluğun içərisində olan "admin.py" adlı faylın içərisində aşağıdakı kodları yazırıq.

# from .models import Blog, Category

# class BlogAdmin(admin.ModelAdmin):
#     list_display = ("title", "is_active", "is_home", "slug")
#     list_editable = ("is_active", "is_home",) 
#     search_fields = ("title", "description",)
#     readonly_fields = ("slug",)

# admin.site.register(Blog, BlogAdmin)

# admin.site.register(Category)

#? 1) " from .models import Blog, Category " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir modelin (model) içərisindəki "Blog" və "Category" adlı modelləri cari fayla daxil etmək üçün istifadə olunur. "from .models" ifadəsi, cari faylın yerləşdiyi qovluğun içərisindəki "models.py" adlı fayldan məlumatları daxil etmək üçün istifadə olunur. "import Blog, Category" hissəsi isə "models.py" adlı faylda təyin edilmiş "Blog" və "Category" adlı modelləri cari fayla daxil edir. Yəni bu kodu əlavə etdikdən sonra "admin.py" adlı faylda "Blog" və "Category" adlı modelləri istifadə edə biləcəyik.

#? 2) " class BlogAdmin(admin.ModelAdmin): " - Burda neylədik? Bu kod, Django-nun admin panelində "Blog" modelini özəlləşdirmək üçün bir sinif (class) yaratmaq üçün istifadə olunur. "class BlogAdmin(admin.ModelAdmin):" ifadəsi, "BlogAdmin" adlı bir sinif yaradır və bu sinif "admin.ModelAdmin" sinifindən miras alır. Bu o deməkdir ki, "BlogAdmin" sinifi "admin.ModelAdmin" sinifinin bütün xüsusiyyətlərini və metodlarını əldə edir və biz bu sinifi istifadə edərək "Blog" modelini admin panelində özəlləşdirə bilərik. Yəni bu kodu əlavə etdikdən sonra "BlogAdmin" adlı bir sinif yaradılmış olacaqdır və bu sinifi istifadə edərək "Blog" modelini admin panelində özəlləşdirə biləcəyik.

#? 3) " list_display = ("title", "is_active", "is_home", "slug") " - Burda neylədik? Bu kod, Django-nun admin panelində "Blog" modelindəki qeydlərin siyahısında (list) hansı sahələrin görsənəcəyini təyin etmək üçün istifadə olunur. "list_display" atributu, admin panelinde siyahıda (list) hansı sahələrin görsənəcəyini təyin edir. Burada "title", "is_active", "is_home" və "slug" sahələri qeyd olunmuşdur, yəni admin panelində "Blog" modelindəki qeydlərin siyahısında bu sahələr görsənəcəkdir. Yəni bu kodu əlavə etdikdən sonra admin panelinde "Blog" modelindəki qeydlərin siyahısında "title", "is_active", "is_home" və "slug" sahələri görsənəcəkdir.

#? 4) " list_editable = ("is_active", "is_home",) " - Burda neylədik? Bu kod, Django-nun admin panelində "Blog" modelindəki qeydlərin hansı sahələrinin redaktə edilə biləcəyini təyin etmək üçün istifadə olunur. "list_editable" atributu, admin panelinde siyahıda (list) hansı sahələrin redaktə edilə bilən (dəyişdirilə bilən) olduğunu təyin edir. Burada is_active və is_home sahələri qeyd olunmuşdur, yəni admin panelində "Blog" modelindəki qeydlərin siyahısında bu sahələr birbaşa redaktə edilə biləcəkdir. Yəni bu kodu əlavə etdikdən sonra admin panelində "Blog" modelindəki qeydlərin siyahısında is_active və is_home sahələri birbaşa dəyişdirilə bilən olacaqdır.

#? 5) " search_fields = ("title", "description",) " - Burda neylədik? Bu kod, Django-nun admin panelində "Blog" modelindəki qeydlərin hansı sahələrinə görə axtarış edilə biləcəyini təyin etmək üçün istifadə olunur. "search_fields" atributu, admin panelində siyahıda (list) hansı sahələrə görə axtarış edilə biləcəyini təyin edir. Burada title və description sahələri qeyd olunmuşdur, yəni admin panelində "Blog" modelindəki qeydlərin siyahısında bu sahələrə görə axtarış etmək mümkün olacaqdır. Yəni bu kodu əlavə etdikdən sonra admin panelində "Blog" modelindəki qeydlərin siyahısında title və description sahələrinə görə axtarış edilə biləcəkdir.

#? 6) " readonly_fields = ("slug",) " - Burda neylədik? Bu kod, Django-nun admin panelində "Blog" modelindəki slug sahəsinin redaktə edilə bilən (dəyişdirilə bilən) olmadığını təyin etmək üçün istifadə olunur. readonly_fields atributu admin panelində hansı sahələrin yalnız oxuna bilən (read-only) olduğunu təyin edir. Burada slug sahəsi qeyd olunmuşdur, yəni admin panelində "Blog" modelindəki slug sahəsi redaktə edilə bilməyəcək və sadəcə oxunaqlı olacaqdır. Yəni bu kodu əlavə etdikdən sonra admin panelində "Blog" modelindəki slug sahəsi redaktə edilə bilməyəcək və sadəcə yalnız oxunabilən olacaqdır.

#? 7) " admin.site.register(Blog, BlogAdmin) " - Burda neylədik? Bu kod, Django-nun admin panelində "Blog" modelini "BlogAdmin" adlı özəlləşdirilmiş bir siniflə qeydiyyatdan keçirmək üçün istifadə olunur. "admin.site.register(Blog, BlogAdmin)" ifadəsi, "Blog" modelini admin panelində görünən və idarə olunan bir model halına gətirir və bu modeli "BlogAdmin" adlı siniflə özəlləşdirir. Yəni bu kodu əlavə etdikdən sonra admin panelinde "Blog" modeli görsənəcəkdir və bu modeli "BlogAdmin" adlı siniflə özəlləşdirilmiş şəkildə idarə edə biləcəyik.

#? 8) " admin.site.register(Category) " - Burda neylədik? Bu kod, Django-nun admin panelində "Category" modelini qeydiyyatdan keçirmək üçün istifadə olunur. "admin.site.register(Category)" ifadəsi, "Category" modelini admin panelində görünən və idarə olunan bir model halına gətirir. Yəni bu kodu əlavə etdikdən sonra admin panelinde "Category" modeli görsənəcəkdir və bu modeli idarə edə biləcəyik.

#! "admin.py" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#^ 31) Bunu yazdıqdan sonra yeni bir miqrasiya (migration) faylı yaradacağıq. Onun üçün terminalda aşağıdakı əmri yazırıq:
#* python manage.py makemigrations
#^ Bu əmri işlətdikdə "models.py" faylında "null=False" yazdığımıza görə "It is impossible to change a nullable field 'slug' on blog to non-nullable without providing a default. This is because the database needs something to populate existing rows. Please select a fix: 1) Provide a one-off default now (will be set on all existing rows with a null value for this column) 2) Ignore for now. Existing rows that contain NULL values will have to be handled manually, for example with a RunPython or RunSQL operation. 3) Quit and manually define a default value in models.py. Select an option: " kimi seçimlər olacaqdır. Biz burda "2" nömrəli seçimi seçirik və "Enter" düyməsinə klikləyirik. Bu o deməkdir ki, biz bu miqrasiyanı yaratarkən "slug" sahəsinin boş (null) ola biləcəyini təyin etmişik və bu sahənin dəyəri boş olan mövcud qeydlərin (rows) əl ilə idarə edilməsini seçmişik. "2" yazıb "Enter" düyməsinə kliklədikdən sonra "Migrations for 'myapp':", "myapp\migrations\0003_alter_blog_slug.py", "~ Alter field slug on blog" kimi mesajlar görsənəcəkdir. Bu mesajlar, yeni bir miqrasiya faylı yaradıldığını və bu miqrasiya faylında "Blog" modelinin "slug" sahəsinin dəyişdirildiyini göstərir. Yəni bu əmri işlətdikdən sonra yeni bir miqrasiya faylı yaradılmış olacaqdır və bu miqrasiya faylında "Blog" modelinin "slug" sahəsinin dəyişdirildiyi təyin edilmiş olacaqdır. Həmçinin ana qovluq olan "myproject"in içərisində də "migrations" adlı bir qovluq yaradılacaq və o qovluğun içində "0003_alter_blog_slug.py" adlı bir fayl yaradılacaqdır. Bu o deməkdir ki, yeni bir miqrasiya faylı yaradılmışdır və bu miqrasiya faylında "Blog" modelinin "slug" sahəsinin dəyişdirildiyi təyin edilmişdir.
#^ 32) Daha sonra bu miqrasiyanı tətbiq etmək üçün aşağıdakı əmri yazırıq:
#* python manage.py migrate
#^ Bu əmri işlətdikdə "Applying myapp.0003_alter_blog_slug... OK" kimi mesaj görsənəcəkdir. Bu mesaj, Django-nun bu miqrasiyanı uğurla tətbiq etdiyini göstərir. Yəni bu əmri işlətdikdən sonra bu miqrasiya tətbiq edilmiş olacaqdır və "Blog" modelinin "slug" sahəsi boş (null) ola biləcək şəkildə dəyişdirilmiş olacaqdır. Həmçinin verilənlər bazasında "Blog" modelinin "slug" sahəsi boş (null) ola biləcək şəkildə dəyişdirilmiş olacaqdır. Bu o deməkdir ki, yeni bir sahə əlavə edilmişdir və bu sahənin dəyəri boş olaraq təyin edilmişdir.

#^ 33) Bunları yazdıqdan sonra "admin" panelinə daxil olaraq yeni bir kurs əlavə edək. 
#* http://127.0.0.1:8000/admin/
#^ Belə yazdıqdan sonra "Enter" düyməsinə kliklədikdə, "admin" panelinə daxil olacağıq və burada biz "Blog" və "Category" modellərinin görsənəcəyini görəcəyik. Bu o deməkdir ki, biz uğurla "Blog" və "Category" modellərini admin panelinə əlavə etmişik və bu modelləri idarə edə biləcəyik.
#^ 34) Sağ tərəfdə olan "ADD BLOG +" düyməsinə klikləyirik və açılan pəncərədə "title" sahəsinə "jquery-kursu" yazırıq. "image" sahəsinə isə klik edib olduğumuz qovluğun içərisində olan "static" qovluğunun içərisində olan "juqery.jpg" adlı şəkil faylını seçirik. "description" sahəsinə isə "Çox gözəl bir kurs" yazırıq. "is_active" sahəsini seçib (aktiv edib) işarələyirik. Daha sonra "SAVE" düyməsinə klikləyirik və bu qeydi yaddaşa veririk. Yaddaşa verdikdən sonra yəni "SAVE" düyməsinə kliklədikdən sonra hər ehtimal öncəki səhifəyə qayıdaq və yenidən "Jquery kursu" adlı qeydin üzərinə klikləyək. Bu dəfə "slug" sahəsində "jquery-kursu" yazıldığını görəcəyik. Bu o deməkdir ki, bu qeydin slug sahəsinin dəyəri təyin edilmişdir və bu dəyər "title" sahəsinin slug formatına çevrilmiş halıdır. Yəni bu o deməkdir ki, biz uğurla "save" metodunu özəlləşdirmişik və bu metodun içərisində "slugify" funksiyasını istifadə edərək "slug" sahəsinin dəyərini təyin etmişik. Həmçinin "jquery-kursu" olanın "slog" hissəsinə klik etdikdə bunun bir "yalnız oxuna bilən" (read-only) olduğunu görəcəyik. Bu o deməkdir ki, "slug" sahəsi yalnız oxuna bilən (read-only) olaraq təyin edilmişdir və bu sahənin dəyəri redaktə edilə bilməz. Əlavə olaraq "DB Browser (SQLite)" proqramında "myapp_blog" cədvəlində "Jquery" adlı qeydin slug sahəsinin dəyərinin "jquery-kursu" olduğunu görəcəyik. Bu o deməkdir ki, məlumat bazasında "Blog" modelinə "slug" adlı bir sahə əlavə edilmişdir və bu sahənin dəyəri boş (null) olaraq təyin edilməmişdir, əksinə bu sahənin dəyəri "title" sahəsinin slug formatına çevrilmiş halıdır. Yəni bu o deməkdir ki, yeni bir sahə əlavə edilmişdir və bu sahənin dəyəri boş olaraq təyin edilməmişdir, əksinə bu sahənin dəyəri "title" sahəsinin slug formatına çevrilmiş halıdır.
#^ 35) Daha sonra "http://127.0.0.1:8000/user/blogs" ünvanına daxil olduqda yəni "blogs" səhifəsinə daxil olduqda artıq orda 2 "card" yox 3 "card" görəcəyik və 3-cü "card" isə əlavə etdiyimiz "Jquery kursu" adlı kurs olacaqdır. Bu o deməkdir ki, biz uğurla yeni bir kurs əlavə etmişik və bu kurs "blogs" səhifəsində görsənəcəkdir. Həmçinin "slug" sahəsinin dəyərinin "title" sahəsinin slug formatına çevrilmiş hal olduğunu görəcəyik. Bu o deməkdir ki, biz uğurla "save" metodunu özəlləşdirmişik və bu metodun içərisində "slugify" funksiyasını istifadə edərək "slug" sahəsinin dəyərini təyin etmişik.


#* Bu dərsimizdə isə biz "Blog SlugField" ilə tanış olduq. "SlugField" sahəsinin nə olduğunu, necə istifadə edildiyini və bu sahənin dəyərinin necə təyin edildiyini öyrəndik. Həmçinin "NULL" dəyərlərini dolduraraq boş (null) olmayan bir sahə yaratmağı öyrəndik. Son olaraq isə yeni bir "migration" yaradıb və yeni kurslar əlavə etdik və "NULL" dəyərlərini "yalnız oxuna bilən" (read-only) etdik. Və bütün bunlardan əlavə olaraq biz "blogs" səhifəmizə daxil olduqda artıq orda 2 "card" yox 3 "card" görəcəyik və 3-cü "card" isə əlavə etdiyimiz "Jquery kursu" adlı kurs olacaqdır. Bu o deməkdir ki, biz uğurla yeni bir kurs əlavə etmişik və bu kurs "blogs" səhifəsində görsənəcəkdir. Həmçinin "slug" sahəsinin dəyərinin "title" sahəsinin slug formatına çevrilmiş hal olduğunu görəcəyik. Bu o deməkdir ki, biz uğurla "save" metodunu özəlləşdirmişik və bu metodun içərisində "slugify" funksiyasını istifadə edərək "slug" sahəsinin dəyərini təyin etmişik.


# *******************************


#& 30) Category SlugField

#? 1) Ana qovluq olan "myproject" adlı qovluğun içərisində "myapp" adlı qovluğun içərisində olan "models.py" adlı bir fayla aşağıdakı kodları yazırıq.

# class Category(models.Model):
#     name = models.CharField(max_length=150)
    
#     slug = models.SlugField(null=False, blank=True, unique=True, db_index=True, editable=False)
    
#     def save(self, *args, **kwargs):
#         self.slug = slugify(self.name)
#         super().save(*args, **kwargs)
        
    
#     def __str__(self):
#      return self.name     

#? 1) " class Category(models.Model): " - Burda neylədik? Bu kod, Django-nun model (model) sinifini istifadə edərək bir "Category" adlı model yaratmaq üçün istifadə olunur. "models.Model" sinifi, Django-nun model sinifidir və bu sinifi miras alaraq yeni bir model yaradırıq. Yəni bu kodu əlavə etdikdən sonra "Category" adlı bir model yaradılmış olacaqdır.

#? 2) " name = models.CharField(max_length=150) " - Burda neylədik? Bu kod, "Category" modelinə "name" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.CharField" sinifi, Django-nun simvol sahəsi (character field) klasıdır və bu klasdan istifadə edərək bir simvol sahəsi yaradırıq. "max_length=150" parametri isə bu simvol sahəsininin maksimum uzunluğunu 150 simvol olaraq təyin edir. Yəni bu kodu əlavə etdikdən sonra Category modeline name adlı bir simvol sahəsi əlavə olunmuş olacaq və bu sahənin maksimum uzunluğu 150 simvol təşkil edəcəkdir.

#? 3) " slug = models.SlugField(null=True, blank=True, unique=True, db_index=True, editable=False) " - Burda neylədik? Bu kod, "Category" modelinə "slug" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.SlugField" sinifi, Django-nun slug sahəsi (slug field) klasıdır və bu klasdan istifadə edərək bir slug sahəsi yaradırıq. "null=True" parametri isə bu sahənin boş (null) olabileceğini təyin edir. "blank=True" parametri isə bu sahənin formda boş buraxıla biləcəyini təyin edər. "unique=True" parametri isə bu sahənin unikal (təkrarsız) olmalı olduğunu bildirir. "db_index=True" parametri isə bu sahənin verilənlər bazasında indekslənməli olduğunu göstərir. "editable=False" parametri isə bu sahənin admin panelinde redaktə edilə bilməyəcəyini göstərir. Yəni bu kodu əlavə etdikdən sonra Category modeline slug adlı bir slug sahəsi əlavə edilmiş olacaq və bu sahənin boş olabiləcəyi, formda boş buraxıla biləcəyi, unikal olması, verilənler bazasında indekslenməsi və admin panelində redakte ediləməyəcəyi təyin edilmiş olacaqdır.

#? 4) " def save(self, *args, **kwargs): " - Burda neylədik? Bu kod, Django-nun model sinifində "save" adlı bir metod (method) təyin etmək üçün istifadə olunur. "save" metodu, bir modelin nümunəsinin (instance) verilənlər bazasına qeyd edilməsi (saved) prosesini idarə edir. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri (obyektləri) yaddaşa verilmədən öncə bu "save" metodu çalışacaq və bu metod içində göstərilən əməliyyatlar icra ediləcəkdir.

#? 5) " self.slug = slugify(self.name) " - Burda neylədik? Bu kod, "save" metodunun içərisində "self.slug" sahəsinin dəyərini təyin etmək üçün istifadə olunur. "slugify(self.name)" ifadəsi, "self.name" sahəsinin dəyərini slug formatına çevirir və bu dəyəri "self.slug" sahəsinə təyin edər. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri (obyektləri) yaddaşa verilməzdən (qeyd edilməzdən) əvvəl slug sahəsi name sahəsinin slug formatına çevrilmiş dəyərini alacaqdır.

#? 6) " super().save(*args, **kwargs) " - Burda neylədik? Bu kod, "save" metodunun içərisində Django-nun model sinifinin orijinal (original) "save" metodunu çağırmaq (call) üçün istifadə olunur. super() ifadəsi Django-nun model sinfinin orijinal save metodunu əldə etməyə imkan verir və bu metodu çağıraraq modelin nümunəsinin (obyektinin) verilənlər bazasına qeyd edilmesini təmin edir. "*args" və "kwargs" ifadələri isə bu metodu çağırarkən ötürülən bütün arqumentleri (arguments) və açar sözü arqumentlerini (keyword arguments) orijinal save metoduna ötürməyə yarayır. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri (obyektleri) yaddaşa verilməzdən əvvəl slug sahəsi name sahəsinin slug formatına çevrilmiş dəyərini alacaq və daha sonra modelin nümunesi verilənler bazasına qeyd ediləcəkdir.

#? 7) " def __str__(self): " - Burda neylədik? Bu kod, Django-nun model sinifində "__str__" adlı bir metod (method) təyin etmək üçün istifadə olunur. "__str__" metodu, bir modelin nümunəsinin (instance) string (mətn) olaraq necə görsənəcəyini təyin edir. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri string olaraq "self.name" sahəsini göstərəcəkdir. Bu o deməkdir ki, "Category" modelinin nümunələri string olaraq "name" sahəsini göstərəcəkdir. 

#? 8) " return self.name " - Burda neylədik? Bu kod, "__str__" metodunun geri dönüş (return) dəyərini təyin etmək üçün istifadə olunur. "self.name" ifadəsi, "name" sahəsinin dəyərini geri döndürür. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri string olaraq "name" sahəsinin dəyərini göstərəcəkdir. 

#! "models.py" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#^ 36) Bunları yazdıqdan sonra "admin" panelinə daxil olaraq yeni bir kurs əlavə edək. 
#* http://127.0.0.1:8000/admin/
#^ Belə yazdıqdan sonra "Enter" düyməsinə kliklədikdə, "admin" panelinə daxil olacağıq və burada biz "Blog" və "Category" modellərinin görsənəcəyini görəcəyik. Bu o deməkdir ki, biz uğurla "Blog" və "Category" modellərini admin panelinə əlavə etmişik və bu modelləri idarə edə biləcəyik.
#^ 37) Sağ tərəfdə olan "ADD CATEGORY +" düyməsinə klikləyirik və açılan pəncərədə "name" sahəsinə "Proqramlaşdırma" yazırıq. Daha sonra "SAVE" düyməsinə klikləyirik və bu qeydi yaddaşa veririk. Sonra ikinci bir "Category" əlavə edək. Yəni yenidən "ADD CATEGORY +" düyməsinə klikləyirik və açılan pəncərədə "name" sahəsinə "Veb Proqramlaşdırma" yazırıq. Daha sonra "SAVE" düyməsinə klikləyirik və bu qeydi yaddaşa veririk. Son olaraq üçüncü bir "Category" əlavə edək. Yəni yenidən "ADD CATEGORY +" düyməsinə klikləyirik və açılan pəncərədə "name" sahəsinə "Mobil Proqramlaşdırma" yazırıq. Daha sonra "SAVE" düyməsinə klikləyirik və bu qeydi yaddaşa veririk. Bu o deməkdir ki, biz uğurla 3 yeni kateqoriya əlavə etmişik və bu kateqoriyalar admin panelində görsənəcəkdir. Həmçinin "slug" sahəsinin dəyərinin "name" sahəsinin slug formatına çevrilmiş hal olduğunu görəcəyik. Bu o deməkdir ki, biz uğurla "save" metodunu özəlləşdirmişik və bu metodun içərisində "slugify" funksiyasını istifadə edərək "slug" sahəsinin dəyərini təyin etmişik.

#^ 38) Bunu yazdıqdan sonra yeni bir miqrasiya (migration) faylı yaradacağıq. Onun üçün terminalda aşağıdakı əmri yazırıq:
#* python manage.py makemigrations
#^ Bu əmri işlətdikdə "Migrations for 'myapp':", "myapp\migrations\0004_category_slug_alter_blog_slug.py", "+ Add field slug to category", "~ Alter field slug on blog" kimi mesajlar görsənəcəkdir. Bu mesajlar, yeni bir miqrasiya faylı yaradıldığını və bu miqrasiya faylında "Category" modelinə "slug" adlı bir sahənin əlavə edildiyini göstərir. Yəni bu əmri işlətdikdən sonra yeni bir miqrasiya faylı yaradılmış olacaqdır və bu miqrasiya faylında "Category" modelinə "slug" adlı bir sahənin əlavə edildiyi təyin edilmiş olacaqdır. Həmçinin ana qovluq olan "myproject"in içərisində də "migrations" adlı bir qovluq yaradılacaq və o qovluğun içində "0004_category_slug_alter_blog_slug.py" adlı bir fayl yaradılacaqdır. Bu o deməkdir ki, yeni bir miqrasiya faylı yaradılmışdır və bu miqrasiya faylında "Blog" modelinə "slug" adlı bir sahənin əlavə edildiyi təyin edilmişdir.
#^ 39) Daha sonra bu miqrasiyanı tətbiq etmək üçün aşağıdakı əmri yazırıq:
#* python manage.py migrate
#^ Bu əmri işlətdikdə "Applying myapp.0004_category_slug_alter_blog_slug... OK" kimi mesaj görsənəcəkdir. Bu mesaj, Django-nun bu miqrasiyanı uğurla tətbiq etdiyini göstərir. Yəni bu əmri işlətdikdən sonra bu miqrasiya tətbiq edilmiş olacaqdır və "Category" modelinə "slug" adlı bir sahə əlavə edilmiş olacaqdır. Həmçinin verilənlər bazasında "Category" modelinə "slug" adlı bir sahə əlavə edilmiş olacaqdır. Bu o deməkdir ki, yeni bir sahə əlavə edilmişdir və bu sahə verilənlər bazasında da əlavə edilmişdir.
#^ 40) Daha sonra "DB Browser (SQLite)" proqramını açırıq.
#^ 41) "DB Browser (SQLite)" proqramında "Open Database" düyməsinə klikləyirik.
#^ 42) Açılan pəncərədə "myproject" adlı qovluğun içərisində "db.sqlite3" adlı bir fayl var. O faylı seçirik və "Open" düyməsinə klikləyirik.
#^ 43) "myapp_category" cədvəlində üzərinə gəlib sağ kliklədikdə "Browse Data" seçimini seçirik və bu cədvəldə "id", "title", "image", "description", "is_active" və "is_home" adlı sütunlar görsənəcəkdir. Əlavə olaraq "slug" adlı bir sütun da görsənəcəkdir və o sütunun altındakı xanalara klik etdikdə "NULL" yazılmadığını görəcəyik. Yəni məlumat bazasında ilk olan "Proqramlaşdırma" adlı qeydin slug sahəsinin dəyəri "proqramlaşdırma", ikinci olan "Veb Proqramlaşdırma" adlı qeydin slug sahəsinin dəyəri "veb-proqramlaşdırma" və üçüncü olan "Mobil Proqramlaşdırma" adlı qeydin slug sahəsinin dəyəri isə "mobil-proqramlaşdırma" olduğunu görəcəyik. Bu o deməkdir ki, məlumat bazasında "Category" modelinə "slug" adlı bir sahə əlavə edilmişdir və bu sahənin dəyəri boş (null) olaraq təyin edilməmişdir, əksinə bu sahənin dəyəri "name" sahəsinin slug formatına çevrilmiş halıdır. Yəni bu o deməkdir ki, yeni bir sahə əlavə edilmişdir və bu sahənin dəyəri boş olaraq təyin edilməmişdir, əksinə bu sahənin dəyəri "name" sahəsinin slug formatına çevrilmiş halıdır.


#& 31) Yeni bir "migration" yaradaq və yeni kurslar əlavə edək. 

#? 1) Ana qovluq olan "myproject" adlı qovluğun içərisində "myapp" adlı qovluğun içərisində olan "models.py" adlı bir fayla aşağıdakı kodları yazırıq.

# class Category(models.Model):
#     name = models.CharField(max_length=150)
    
#     slug = models.SlugField(null=False, blank=True, unique=True, db_index=True, editable=False)  # "null=True"dan "False" çevirdik.
    
#     def save(self, *args, **kwargs):
#         self.slug = slugify(self.name)
#         super().save(*args, **kwargs)
        
    
#     def __str__(self):
#      return self.name

#? 1) " class Category(models.Model): " - Burda neylədik? Bu kod, Django-nun model (model) sinifini istifadə edərək bir "Category" adlı model yaratmaq üçün istifadə olunur. "models.Model" sinifi, Django-nun model sinifidir və bu sinifi miras alaraq yeni bir model yaradırıq. Yəni bu kodu əlavə etdikdən sonra "Category" adlı bir model yaradılmış olacaqdır.

#? 2) " name = models.CharField(max_length=150) " - Burda neylədik? Bu kod, "Category" modelinə "name" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.CharField" sinifi, Django-nun simvol sahəsi (character field) klasıdır və bu klasdan istifadə edərək bir simvol sahəsi yaradırıq. "max_length=150" parametri isə bu simvol sahəsininin maksimum uzunluğunu 150 simvol olaraq təyin edir. Yəni bu kodu əlavə etdikdən sonra Category modeline name adlı bir simvol sahəsi əlavə olunmuş olacaq və bu sahənin maksimum uzunluğu 150 simvol təşkil edəcəkdir.

#? 3) " slug = models.SlugField(null=False, blank=True, unique=True, db_index=True, editable=False) " - Burda neylədik? Bu kod, "Category" modelinə "slug" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.SlugField" sinifi, Django-nun slug sahəsi (slug field) klasıdır və bu klasdan istifadə edərək bir slug sahəsi yaradırıq. "null=False" parametri isə bu sahənin boş (null) olamayacağını təyin edir. "blank=True" parametri isə bu sahənin formda boş buraxıla biləcəyini təyin edər. "unique=True" parametri isə bu sahənin unikal (təkrarsız) olmalı olduğunu bildirir. "db_index=True" parametri isə bu sahənin verilənlər bazasında indekslənməli olduğunu göstərir. "editable=False" parametri isə bu sahənin admin panelinde redaktə edilə bilməyəcəyini göstərir. Yəni bu kodu əlavə etdikdən sonra Category modeline slug adlı bir slug sahəsi əlavə edilmiş olacaq və bu sahənin boş olamayacağı, formda boş buraxıla biləcəyi, unikal olması, verilənler bazasında indekslənməsi və admin panelində redaktə ediləməyəcəyi təyin edilmiş olacaqdır.

#? 4) " def save(self, *args, **kwargs): " - Burda neylədik? Bu kod, Django-nun model sinifində "save" adlı bir metod (method) təyin etmək üçün istifadə olunur. "save" metodu, bir modelin nümunəsinin (instance) verilənlər bazasına qeyd edilməsi (saved) prosesini idarə edir. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri (obyektləri) yaddaşa verilmədən öncə bu "save" metodu çalışacaq və bu metod içində göstərilən əməliyyatlar icra ediləcəkdir.

#? 5) " self.slug = slugify(self.name) " - Burda neylədik? Bu kod, "save" metodunun içərisində "self.slug" sahəsinin dəyərini təyin etmək üçün istifadə olunur. "slugify(self.name)" ifadəsi, "self.name" sahəsinin dəyərini slug formatına çevirir və bu dəyəri "self.slug" sahəsinə təyin edər. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri (obyektləri) yaddaşa verilməzdən (qeyd edilməzdən) əvvəl slug sahəsi name sahəsinin slug formatına çevrilmiş dəyərini alacaqdır.

#? 6) " super().save(*args, **kwargs) " - Burda neylədik? Bu kod, "save" metodunun içərisində Django-nun model sinifinin orijinal (original) "save" metodunu çağırmaq (call) üçün istifadə olunur. super() ifadəsi Django-nun model sinfinin orijinal save metodunu əldə etməyə imkan verir və bu metodu çağıraraq modelin nümunəsinin (obyektinin) verilənlər bazasına qeyd edilmesini təmin edir. "*args" və "kwargs" ifadələri isə bu metodu çağırarkən ötürülən bütün arqumentleri (arguments) və açar sözü arqumentlerini (keyword arguments) orijinal save metoduna ötürməyə yarayır. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri (obyektleri) yaddaşa verilməzdən əvvəl slug sahəsi name sahəsinin slug formatına çevrilmiş dəyərini alacaq və daha sonra modelin nümunesi verilənler bazasına qeyd ediləcəkdir.

#? 7) " def __str__(self): " - Burda neylədik? Bu kod, Django-nun model sinifində "__str__" adlı bir metod (method) təyin etmək üçün istifadə olunur. "__str__" metodu, bir modelin nümunəsinin (instance) string (mətn) olaraq necə görsənəcəyini təyin edir. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri string olaraq "self.name" sahəsini göstərəcəkdir. Bu o deməkdir ki, "Category" modelinin nümunələri string olaraq "name" sahəsini göstərəcəkdir. 

#? 8) " return self.name " - Burda neylədik? Bu kod, "__str__" metodunun geri dönüş (return) dəyərini təyin etmək üçün istifadə olunur. "self.name" ifadəsi, "name" sahəsinin dəyərini geri döndürür. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri string olaraq "name" sahəsinin dəyərini göstərəcəkdir. 

#! "models.py" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#^ 44) Bunu yazdıqdan sonra yeni bir miqrasiya (migration) faylı yaradacağıq. Onun üçün terminalda aşağıdakı əmri yazırıq:
#* python manage.py makemigrations
#^ Bu əmri işlətdikdə "models.py" faylında "null=False" yazdığımıza görə "It is impossible to change a nullable field 'slug' on blog to non-nullable without providing a default. This is because the database needs something to populate existing rows. Please select a fix: 1) Provide a one-off default now (will be set on all existing rows with a null value for this column) 2) Ignore for now. Existing rows that contain NULL values will have to be handled manually, for example with a RunPython or RunSQL operation. 3) Quit and manually define a default value in models.py. Select an option: " kimi seçimlər olacaqdır. Biz burda "2" nömrəli seçimi seçirik və "Enter" düyməsinə klikləyirik. Bu o deməkdir ki, biz bu miqrasiyanı yaratarkən "slug" sahəsinin boş (null) ola biləcəyini təyin etmişik və bu sahənin dəyəri boş olan mövcud qeydlərin (rows) əl ilə idarə edilməsini seçmişik. "2" yazıb "Enter" düyməsinə kliklədikdən sonra "Migrations for 'myapp':", "myapp\migrations\0005_alter_category_slug.py", "~ Alter field slug on category" kimi mesajlar görsənəcəkdir. Bu mesajlar, yeni bir miqrasiya faylı yaradıldığını və bu miqrasiya faylında "Category" modelinin "slug" sahəsinin dəyişdirildiyini göstərir. Yəni bu əmri işlətdikdən sonra yeni bir miqrasiya faylı yaradılmış olacaqdır və bu miqrasiya faylında "Category" modelinin "slug" sahəsinin dəyişdirildiyi təyin edilmiş olacaqdır. Həmçinin ana qovluq olan "myproject"in içərisində də "migrations" adlı bir qovluq yaradılacaq və o qovluğun içində "0003_alter_blog_slug.py" adlı bir fayl yaradılacaqdır. Bu o deməkdir ki, yeni bir miqrasiya faylı yaradılmışdır və bu miqrasiya faylında "Category" modelinin "slug" sahəsinin dəyişdirildiyi təyin edilmişdir.
#^ 45) Daha sonra bu miqrasiyanı tətbiq etmək üçün aşağıdakı əmri yazırıq:
#* python manage.py migrate
#^ Bu əmri işlətdikdə "Applying myapp.0005_alter_category_slug... OK" kimi mesaj görsənəcəkdir. Bu mesaj, Django-nun bu miqrasiyanı uğurla tətbiq etdiyini göstərir. Yəni bu əmri işlətdikdən sonra bu miqrasiya tətbiq edilmiş olacaqdır və "Category" modelinin "slug" sahəsi boş (null) ola biləcək şəkildə dəyişdirilmiş olacaqdır. Həmçinin verilənlər bazasında "Category" modelinin "slug" sahəsi boş (null) ola biləcək şəkildə dəyişdirilmiş olacaqdır. Bu o deməkdir ki, yeni bir sahə əlavə edilmişdir və bu sahənin dəyəri boş olaraq təyin edilmişdir.


#* Bu dərsimizdə isə biz "Category SlugField" ilə tanış olduq. "SlugField" sahəsinin nə olduğunu, necə istifadə edildiyini və bu sahənin dəyərinin necə təyin edildiyini öyrəndik. Həmçinin "NULL" dəyərlərini dolduraraq boş (null) olmayan bir sahə yaratmağı öyrəndik. Son olaraq isə yeni bir "migration" yaradıb və yeni kurslar əlavə etdik.


# *******************************


#& 32) Slug ilə Blog Detalının Alınması.

#? 1) Öncə "urls.py" adlı faylın içərisində aşağıdakı kodu yazırıq:

# from django.urls import path

# from . import views

# # http://127.0.0.1:8000/blogs => blogs

# urlpatterns = [
#     path('', views.index, name='home'),
#     path('index', views.index, name='home'),
#     path('blogs', views.blogs, name='blogs'),
#     path('blogs/<slug:slug>', views.blog_details, name='blog details'),
# ]

#? 1) " from django.urls import path " - Burda neylədik? "path" adlı bir funksiyanı "django.urls" modulundan idxal etdik. Bu funksiya, URL-ləri müəyyən etmək və onlara uyğun görünüşləri (views) təyin etmək üçün istifadə olunur. "path" funksiyası, URL nümunələrini və onlara uyğun görünüşləri təyin etmək üçün istifadə olunur. Bu, Django proyektinizin URL-lərini idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir.

#? 2) " from . import views " - Burda neylədik? "views" adlı bir modulu cari qovluqdan (yəni "myapp" adlı tətbiqin içərisindən) idxal etdik. Bu modul, URL-lərə uyğun görünüşləri (views) təyin etmək üçün istifadə olunur. "views" modulu, Django proyektinizin görünüşlərini (views) ehtiva edir və bu görünüşlər, URL-lərə uyğun olaraq istifadəçilərə göstəriləcək səhifələri təyin edir. Bu, Django proyektinizin URL-lərini idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir.

#? 3) " urlpatterns = [path('', views.index, name='home page'),]" - Burda neylədik? "urlpatterns" adlı bir siyahı yaratdıq və bu siyahıya "path" funksiyasını istifadə edərək bir URL nümunəsi əlavə etdik. Bu nümunə, boş URL (yəni "http://127.0.0.1:8000/") üçün "views.index" adlı bir görünüşü təyin edir və bu görünüşə "home page" adını verir. Bu, Django proyektinizin URL-lərini idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. Bu nümunə, istifadəçilərin "http://127.0.0.1:8000/" URL-ə daxil olduqda "views.index" adlı görünüşün göstəriləcəyini təyin edir. "name='home page'" hissəsi isə bu URL nümunəsinə "home page" adını verir, bu da URL-ləri daha asan idarə etməyə və onlara istinad etməyə kömək edir.

#? 4) " path('index', views.index, name='home page')," - Burda neylədik? "path" funksiyasını istifadə edərək bir URL nümunəsi əlavə etdik. Bu nümunə, "index" URL-i (yəni "http://127.0.0.1:8000/index") üçün "views.index" adlı bir görünüşü təyin edir və bu görünüşə "home page" adını verir. Bu, Django proyektinizin URL-lərini idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. Bu nümunə, istifadəçilərin "http://127.0.0.1:8000/index" URL-ə daxil olduqda "views.index" adlı görünüşün göstəriləcəyini təyin edir. "name='home page'" hissəsi isə bu URL nümunəsinə "home page" adını verir, bu da URL-ləri daha asan idarə etməyə və onlara istinad etməyə kömək edir. Bu nümunə, istifadəçilərin həm "http://127.0.0.1:8000/" həm də "http://127.0.0.1:8000/index" URL-lərinə daxil olduqda eyni görünüşün göstəriləcəyini təmin edir.

#? 5) " path('blogs', views.blogs, name='blogs'), " - Burda neylədik? "path" funksiyasını istifadə edərək bir URL nümunəsi əlavə etdik. Bu nümunə, "blogs" URL-i (yəni "http://127.0.0.1:8000/blogs") üçün "views.blogs" adlı bir görünüşü təyin edir və bu görünüşə "blogs" adını verir. Bu, Django proyektinizin URL-lərini idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. Bu nümunə, istifadəçilərin "http://127.0.0.1:8000/blogs" URL-ə daxil olduqda "views.blogs" adlı görünüşün göstəriləcəyini təyin edir. "name='blogs'" hissəsi isə bu URL nümunəsinə "blogs" adını verir, bu da URL-ləri daha asan idarə etməyə və onlara istinad etməyə kömək edir.

#? 6) " path('blogs/<slug:slug>', views.blog_details, name='blog details'), " - Burda neylədik? "path" funksiyasını istifadə edərək bir URL nümunəsi əlavə etdik. Bu nümunə, "blogs/<slug:slug>" URL-i (yəni "http://127.0.0.1:8000/blogs/1", "http://127.0.0.1:8000/blogs/5" və s.) üçün "views.blog_details" adlı bir görünüşü təyin edir və bu görünüşə "blog details" adını verir. "<slug:slug>" hissəsi, URL-də bir slug dəyərinin olacağını göstərir ve bu slug dəyəri "views.blog_details" görünüşüne "slug" adlı bir arqument olaraq ötürüləcəkdir. Bu, Django proyektinizin URL-lərini idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. Bu nümunə, istifadəçilərin "http://127.0.0.1:8000/blogs/1", "http://127.0.0.1:8000/blogs/5" və s.) URL-lərinə daxil olduqda "views.blog_details" adlı görünüşün göstəriləcəyini təyin edir. "name='blog details'" hissəsi isə bu URL nümunəsinə "blog details" adını verir, bu da URL-ləri daha asan idarə etməyə və onlara istinad etməyə kömək edir. Bu nümunə, istifadəçilərin "http://127.0.0.1:8000/blogs/1", "http://127.0.0.1:8000/blogs/5" və s.) URL-lərinə daxil olduqda "views.blog_details" adlı görünüşün göstəriləcəyini təmin edir və bu görünüşə slug adlı bir arqument olaraq slug dəyərinin ötürülməsini təmin edir.

#! "urls.py" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 2) Sonra "views.py" adlı faylın içərisində aşağıdakı kodu yazırıq:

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
    
#? 1) " from django.http.response import HttpResponse " - Burda neylədik? Bu kod, Django-nun "HTTP" cavablarını (HTTP responses) idarə etmək üçün istifadə olunan "HttpResponse" sinifini import edir. "HttpResponse" sinifi, bir "HTTP" cavabı yaratmaq və göndərmək üçün istifadə olunur. Bu sinifi import edərək, Django tətbiqinizdə "HTTP" cavabları yaratmaq və göndərmək üçün bu sinifi istifadə edə bilərsiniz. Yəni, bu kodu əlavə etdikdən sonra Django tətbiqinizdə "HTTP" cavabları yaratmaq və göndərmək üçün "HttpResponse" sinifini istifadə edə biləcəksiniz.

#? 2) " from django.shortcuts import render " - Burda neylədik? Bu kod, Django-nun şablonları (templates) "render" etmək üçün istifadə olunan "render" funksiyasını import edir. "render" funksiyası, bir "HTTP" cavabı yaratmaq və göndərmək üçün istifadə olunur və çox vaxt bir şablonu (template) "render" etmək üçün istifadə edilir. Bu funksiyanı import edərək, Django tətbiqinizdə şablonları "render" etmək və "HTTP" cavabları (responses) yaratmaq üçün ondan istifadə edə bilərsiniz. Yəni, bu kodu əlavə etdikdən sonra Django tətbiqinizdə şablonları "render" etmək və "HTTP" cavabları formalaşdırmaq üçün "render" funksiyasından istifadə edə biləcəksiniz.

#? 3) " from myapp.models import Blog " - Burda neylədik? Bu kod, "myapp" adlı Django tətbiqinizin "models.py" adlı faylında yaradılmış olan "Blog" modelini import edir. "Blog" modeli, Django-nun "models" sistemində yaradılmış bir sinifdir və bu sinif, verilənlər bazasında bir cədvəl (table) kimi təmsil olunur. Bu modeli import edərək, Django tətbiqinizdə "Blog" modelini istifadə edə bilərsiniz. Yəni, bu kodu əlavə etdikdən sonra Django tətbiqinizdə "Blog" modelini istifadə edərək verilənlər bazasından məlumatları əldə edə və ya yeni məlumatlar əlavə edə biləcəksiniz.

#? 4) " data = { " - Burda neylədik? Bu kod, Python dilində bir dəyişən (variable) olan "data" adlı bir lüğət (dictionary) yaradır. Bu lüğət, "blogs" adlı bir açar (key) və ona aid olan bir siyahı (list) dəyəri (value) ehtiva edir. Bu siyahı, hər biri bir blogu təmsil edən bir neçə lüğətdən ibarətdir. Hər blog lüğəti, "id", "title", "image", "is_active", "is_home" və "description" kimi açarlara və onlara aid olan dəyərlərə malikdir. Yəni, bu kodu əlavə etdikdən sonra "data" adlı bir dəyişən yaranacaq və bu dəyişən içərisində bloglara aid məlumatları saxlayan bir lüğət olacaqdır.

#? 5) " {"id": 1, "title": "Tam Veb Proqramlaşdırma Kursu", "image": "images/all.jpeg", "is_active": True, "is_home": False,"description": "Çox gözəl bir kurs"}," - Burda neylədik? Bu kod, Python dilində bir lüğət (dictionary) yaradır. Bu lüğət, bir blogu təmsil edir və aşağıdakı açar-dəyər cütlərini ehtiva edir: "id": 1 - Bu açar, blogun unikal identifikatorunu (ID) təyin edir və dəyəri 1-dir. "title": "Tam Veb Proqramlaşdırma Kursu" - Bu açar, blogun başlığını (title) təyin edir və dəyəri "Tam Veb Proqramlaşdırma Kursu"dur. "image": "images/all.jpeg" - Bu açar, bloga aid olan şəkil yolunu (image path) təyin edir və dəyəri "images/all.jpeg"dir. "is_active": True - Bu açar, blogun aktiv olub olmadığını təyin edir və dəyəri True (doğru) olaraq təyin edilmişdir. "is_home": False - Bu açar, blogun ana səhifədə (home page) göstərilib göstərilməyəcəyini təyin edir və dəyəri False (yanlış) olaraq təyin edilmişdir. "description": "Çox gözəl bir kurs" - Bu açar, blog haqqında bir təsvir (description) təyin edir və dəyəri "Çox gözəl bir kurs"dur. Yəni, bu kodu əlavə etdikdən sonra bir blogu təmsil edən bir lüğət yaranacaq və bu lüğət içərisində blogun ID-si, başlığı, şəkil yolu, aktivlik vəziyyəti, ana səhifədə göstərilmə vəziyyəti və təsviri kimi məlumatlar saxlanacaqdır.

#? 6) " {"id": 2, "title": "Python kursu", "image": "images/python.jpeg", "is_active": True, "is_home": True, "description": "Çox gözəl bir kurs"}," - Burda neylədik? Bu kod, Python dilində bir lüğət (dictionary) yaradır. Bu lüğət, bir blogu təmsil edir və aşağıdakı açar-dəyər cütlərini ehtiva edir: "id": 2 - Bu açar, blogun unikal identifikatorunu (ID) təyin edir və dəyəri 1-dir. "title": "Python kursu" - Bu açar, blogun başlığını (title) təyin edir və dəyəri "Python kursu"dur. "image": "iimages/python.jpeg" - Bu açar, bloga aid olan şəkil yolunu (image path) təyin edir və dəyəri "images/python.jpeg"dir. "is_active": True - Bu açar, blogun aktiv olub olmadığını təyin edir və dəyəri True (doğru) olaraq təyin edilmişdir. "is_home": True - Bu açar, blogun ana səhifədə (home page) göstərilib göstərilməyəcəyini təyin edir və dəyəri True (doğru) olaraq təyin edilmişdir. "description": "Çox gözəl bir kurs" - Bu açar, blog haqqında bir təsvir (description) təyin edir və dəyəri "Çox gözəl bir kurs"dur. Yəni, bu kodu əlavə etdikdən sonra bir blogu təmsil edən bir lüğət yaranacaq və bu lüğət içərisində blogun ID-si, başlığı, şəkil yolu, aktivlik vəziyyəti, ana səhifədə göstərilmə vəziyyəti və təsviri kimi məlumatlar saxlanacaqdır.

#? 7) " {"id": 3, "title": "JavaScript kursu", "image": "images/javascript.jpeg", "is_active": False, "is_home": True,"description": "Çox gözəl bir kurs"} - Burda neylədik? Bu kod, Python dilində bir lüğət (dictionary) yaradır. Bu lüğət, bir blogu təmsil edir və aşağıdakı açar-dəyər cütlərini ehtiva edir: "id": 3 - Bu açar, blogun unikal identifikatorunu (ID) təyin edir və dəyəri 1-dir. "title": "JavaScript Kursu" - Bu açar, blogun başlığını (title) təyin edir və dəyəri "JavaScript Kursu"dur. "image": "images/javascript.jpeg" - Bu açar, bloga aid olan şəkil yolunu (image path) təyin edir və dəyəri "images/javascript.jpeg"dir. "is_active": False - Bu açar, blogun aktiv olub olmadığını təyin edir və dəyəri False (yanlış) olaraq təyin edilmişdir. "is_home": True - Bu açar, blogun ana səhifədə (home page) göstərilib göstərilməyəcəyini təyin edir və dəyəri True (doğru) olaraq təyin edilmişdir. "description": "Çox gözəl bir kurs" - Bu açar, blog haqqında bir təsvir (description) təyin edir və dəyəri "Çox gözəl bir kurs"dur. Yəni, bu kodu əlavə etdikdən sonra bir blogu təmsil edən bir lüğət yaranacaq və bu lüğət içərisində blogun ID-si, başlığı, şəkil yolu, aktivlik vəziyyəti, ana səhifədə göstərilmə vəziyyəti və təsviri kimi məlumatlar saxlanacaqdır.

#? 8) " ] " - Burda neylədik? Bu kod, Python dilində bir siyahının (list) sonunu təyin edir. Bu siyahı, "blogs" adlı bir açara aid olan dəyərdir və bu siyahının içərisində bir neçə lüğət (dictionary) var. Hər lüğət bir blogu təmsil edir və blogun ID-si, başlığı, şəkil yolu, aktivlik vəziyyəti, ana səhifədə göstərilmə vəziyyəti və təsviri kimi məlumatları ehtiva edir. Yəni, bu kodu əlavə etdikdən sonra "blogs" adlı açara aid olan siyahının sonu təyin edilmiş olacaqdır.

#? 9) " } " - Burda neylədik? Bu kod, Python dilində bir lüğətin (dictionary) sonunu təyin edir. Bu lüğət, "data" adlı bir dəyişənə təyin edilmişdir və bu lüğətin içərisində "blogs" adlı bir açar və ona aid olan bir siyahı dəyəri var. Bu siyahı, hər biri bir blogu təmsil edən bir neçə lüğətdən ibarətdir. Hər blog lüğəti, "id", "title", "image", "is_active", "is_home" və "description" kimi açarlara və onlara aid olan dəyərlərə malikdir. Yəni, bu kodu əlavə etdikdən sonra "data" adlı bir dəyişən yaranacaq və bu dəyişən içərisində bloglara aid məlumatları saxlayan bir lüğət olacaqdır.

#? 10) " def index(request): " - Burda neylədik? Bu kod, Python dilində bir funksiya (function) tanımlar. Bu funksiya, Django tətbiqinizdə bir görünüm (view) funksiyası olaraq istifadə ediləcəkdir. "def" açar sözü, bir funksiyanı təyin etmək (yaratmaq) üçün istifadə olunur. index isə bu funksiyanın adıdır və çox vaxt ana səhifə və ya başlanğıc səhifəsi üçün istifadə edilir. (request) hissəsi isə bu funksiyanın bir parametr qəbul etdiyini göstərir və bu parametr Django-nun HTTP sorğusunu (request) təmsil edir. Yəni, bu kodu əlavə etdikdən sonra index adlı bir funksiya təyin olunmuş olacaq və bu funksiya Django tətbiqinizdə bir view (görünüş) funksiyası kimi istifadə ediləcəkdir.

#? 11) " context = {"blogs": Blog.objects.filter(is_active=True, is_home=True)} " - Burda neylədik? Bu kod, Python dilində bir dəyişən (variable) olan "context" adlı bir lüğət (dictionary) yaradır. Bu lüğət, "blogs" adlı bir açar (key) və ona aid olan bir dəyər (value) ehtiva edir. Bu dəyər, "Blog" modelindəki qeydləri süzgəcdən keçirərək əldə edilir. "Blog.objects.filter(is_active=True, is_home=True)" kodu, "Blog" modelindəki qeydləri süzgəcdən keçirir və yalnız "is_active" sahəsi True (doğru) və "is_home" sahəsi True (doğru) olan qeydləri seçər. Bu o deməkdir ki, "context" adlı lüğətin içərisində "blogs" adlı açara aid olan dəyər, "Blog" modelindəki yalnız aktiv və ana səhifədə göstərilməli olan qeydləri ehtiva edən bir queryset olacaqdır. Yəni, bu kodu əlavə etdikdən sonra "context" adlı bir dəyişən yaranacaq və bu dəyişən içərisində yalnız aktiv və ana səhifədə göstərilməli olan bloglara aid məlumatları saxlayan bir lüğət olacaqdır.

#? 12) " return render(request, "templates_myapp/index.html", context) " - Burda neylədik? Bu kod, Django-nun "render" funksiyasını istifadə edərək bir HTTP cavabı (response) yaratır və göndərir. "render" funksiyası üç parametr qəbul edir: request - Bu parametr, Django-nun HTTP sorğusunu (request) təmsil edir. "templates_myapp/index.html" - Bu parametr, "render" ediləcək şablonun (template) yolunu göstərir. Bu nümunədə, "templates_myapp" adlı bir qovluğun içərisindəki "index.html" adlı bir şablon "render" ediləcəkdir. context - Bu parametr, "render" ediləcək şablona göndəriləcək məlumatları ehtiva edən bir lüğətdir (dictionary). Bu nümunədə, "context" adlı bir dəyişən içərisində "index" məlumatlarını saxlayan bir lüğət var və bu lüğət "render" ediləcək şablona göndəriləcəkdir. Yəni, bu kodu əlavə etdikdən sonra "index" funksiyası çağırıldığında, "templates_myapp/index.html" adlı şablon "render" ediləcək və bu şablona "context" adlı lüğətdəki "index" məlumatları göndəriləcəkdir. Nəticə olaraq, istifadəçiyə bu məlumatlarla doldurulmuş bir veb səhifəsi göstəriləcəkdir.

#? 13) " def blogs(request): " - Burda neylədik? Bu kod, Python dilində bir funksiya (function) tanımlar. Bu funksiya, Django tətbiqinizdə bir görünüm (view) funksiyası olaraq istifadə ediləcəkdir. "def" açar sözü, bir funksiyanı təyin etmək (yaratmaq) üçün istifadə olunur. blogs isə bu funksiyanın adıdır və çox vaxt ana səhifə və ya başlanğıc səhifəsi üçün istifadə edilir. (request) hissəsi isə bu funksiyanın bir parametr qəbul etdiyini göstərir və bu parametr Django-nun HTTP sorğusunu (request) təmsil edir. Yəni, bu kodu əlavə etdikdən sonra blogs adlı bir funksiya təyin olunmuş olacaq və bu funksiya Django tətbiqinizdə bir view (görünüş) funksiyası kimi istifadə ediləcəkdir.

#? 14) " context = {"blogs": Blog.objects.filter(is_active=True)} " - Burda neylədik? Bu kod, Python dilində bir dəyişən (variable) olan "context" adlı bir lüğət (dictionary) yaradır. Bu lüğət, "blogs" adlı bir açar (key) və ona aid olan bir dəyər (value) ehtiva edir. Bu dəyər, "Blog" modelinin "objects" menecerindən istifadə edilərək əldə edilmiş bir queryset-dir. "filter(is_active=True)" metodu, "Blog" modelindəki qeydləri filtreləyir və yalnız "is_active" sahəsi True olan qeydləri qaytarır. Yəni, bu kodu əlavə etdikdən sonra "context" adlı bir dəyişən yaranacaq və bu dəyişən içərisində "blogs" adlı açara aid olan dəyər, "Blog" modelindəki yalnız aktiv olan qeydləri saxlayan bir queryset olacaqdır.\
    
#? 15) " return render(request, "templates_myapp/blog.html", context) " - Burda neylədik? Bu kod, Django-nun "render" funksiyasını istifadə edərək bir HTTP cavabı (response) yaratır və göndərir. "render" funksiyası üç parametr qəbul edir: request - Bu parametr, Django-nun HTTP sorğusunu (request) təmsil edir. "templates_myapp/blog.html" - Bu parametr, "render" ediləcək şablonun (template) yolunu göstərir. Bu nümunədə, "templates_myapp" adlı bir qovluğun içərisindəki "blog.html" adlı bir şablon "render" ediləcəkdir. context - Bu parametr, "render" ediləcək şablona göndəriləcək məlumatları ehtiva edən bir lüğətdir (dictionary). Bu nümunədə, "context" adlı bir dəyişən içərisində "blog" məlumatlarını saxlayan bir lüğət var və bu lüğət "render" ediləcək şablona göndəriləcəkdir. Yəni, bu kodu əlavə etdikdən sonra "blog" funksiyası çağırıldığında, "templates_myapp/blog.html" adlı şablon "render" ediləcək və bu şablona "context" adlı lüğətdəki "blog" məlumatları göndəriləcəkdir. Nəticə olaraq, istifadəçiyə bu məlumatlarla doldurulmuş bir veb səhifəsi göstəriləcəkdir.

#? 16) " def blog_details(request, slug): " - Burda neylədik? Bu kod, Python dilində bir funksiya (function) tanımlar. Bu funksiya, Django tətbiqinizdə bir görünüm (view) funksiyası olaraq istifadə ediləcəkdir. "def" açar sözü, bir funksiyanı təyin etmək (yaratmaq) üçün istifadə olunur. blog_details isə bu funksiyanın adıdır və çox vaxt bir blogun detalları səhifəsi üçün istifadə edilir. (request, slug) hissəsi isə bu funksiyanın iki parametr qəbul etdiyini göstərir: request - Bu parametr, Django-nun HTTP sorğusunu (request) təmsil edir. slug - Bu parametr, URL-də bir slug dəyərinin olacağını göstərir ve bu slug dəyəri "views.blog_details" görünüşüne "slug" adlı bir arqument olaraq ötürüləcəkdir. Yəni, bu kodu əlavə etdikdən sonra blog_details adlı bir funksiya təyin olunmuş olacaq və bu funksiya Django tətbiqinizdə bir view (görünüş) funksiyası kimi istifadə ediləcəkdir.

#? 17) " blog = Blog.objects.get(slug=slug) " - Burda neylədik? Bu kod, "Blog" modelinin "objects" menecerindən istifadə edilərək bir blogu əldə etmək üçün istifadə olunur. "get(slug=slug)" metodu, "Blog" modelindəki qeydləri süzgəcdən keçirir və "slug" sahəsi "slug" adlı arqumentə bərabər olan qeydi qaytarır. Bu o deməkdir ki, bu kodu əlavə etdikdən sonra "blog" adlı bir dəyişən yaranacaq və bu dəyişən içərisində "Blog" modelindəki "slug" sahəsi "slug" adlı arqumentə bərabər olan bir blogun məlumatları saxlanacaqdır. Yəni, bu kodu əlavə etdikdən sonra "blog_details" funksiyası çağırıldığında, URL-dəki slug dəyərinə uyğun olan bir blogun məlumatları "blog" adlı bir dəyişəndə saxlanacaqdır.

#? 18) " return render(request, "templates_myapp/blog-details.html", { "blog": blog })" - Burda neylədik? Bu kod, Django-nun "render" funksiyasını istifadə edərək bir HTTP cavabı (response) yaratır və göndərir. "render" funksiyası üç parametr qəbul edir: request - Bu parametr, Django-nun HTTP sorğusunu (request) təmsil edir. "templates_myapp/blog-details.html" - Bu parametr, "render" ediləcək şablonun (template) yolunu göstərir. Bu nümunədə, "templates_myapp" adlı bir qovluğun içərisindəki "blog-details.html" adlı bir şablon "render" ediləcəkdir. { "blog": blog } - Bu parametr, "render" ediləcək şablona göndəriləcək məlumatları ehtiva edən bir lüğətdir (dictionary). Bu nümunədə, bir lüğət yaradılır və bu lüğətdə "blog" adlı açara aid olan dəyər, əvvəlki kodda əldə edilmiş olan "blog" adlı dəyişəndir. Yəni, bu kodu əlavə etdikdən sonra "blog_details" funksiyası çağırıldığında, "templates_myapp/blog-details.html" adlı şablon "render" ediləcək və bu şablona { "blog": blog } adlı lüğətdəki məlumatlar göndəriləcəkdir. Nəticə olaraq, istifadəçiyə bu məlumatlarla doldurulmuş bir veb səhifəsi göstəriləcəkdir.

#! "views.py" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.    


#? 3) "_blog.html" adlı faylın içərisində aşağıdakı kodları yazırıq.

# {% load static %}

# <div class="card mb-3">
#     <div class="row">
#         <div class="col-md-3">
#             <img src="/static/images/{{ blog.image }}" alt="{{ blog.title }}" class="img-fluid">
#         </div>
#         <div class="col-md-9">
#             <div class="card-body">
#                 <a href="{% url 'blog details' blog.id %}">
#                 {{ blog.title }}
#                 </a>
#                 <p class="card-text">{{ blog.description }}</p>
#             </div>
#         </div>
#     </div>
# </div>

#? 1) " {% load static %} " - Burda neylədik? Bu kod, Django-nun statik fayllarını (static files) idarə etmək üçün istifadə olunan "static" adlı bir template tag kitabxanasını yükləyir. Bu, şablonunuzda statik faylları (məsələn, CSS, JavaScript, şəkillər) istifadə etmək üçün lazım olan bir addımdır.

#? 2) " <div class="card mb-3"> " - Burda neylədik? Bu kod, HTML-də bir kart (card) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card mb-3"" hissəsi isə bu bölmənin "bootstrap"un "card" sinifinə və "mb-3" sinfinə aid olduğunu göstərir. card sinfi bir kart komponenti yaratmaq üçün istifadə olunur və daxilindəki elementləri xüsusi bir stil (üslub) ilə göstərir. "mb-3" sinfi isə bu blokun (bölmənin) alt hissəsinə 3 vahidlik boşluq (margin-bottom) əlavə edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə xüsusi stilə malik bir kart görünəcək və bu kartın altında 3 vahidlik boşluq buraxılacaqdır.

#? 3) " <div class="row"> " - Burda neylədik? Bu kod, HTML-də bir sıra (row) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="row"" hissəsi isə bu bölmənin "bootstrap"un "row" sinifinə aid olduğunu göstərir. "row" sinifi, içərisindəki sütunların (columns) düzgün hizalanmasını təmin edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki sütunlar düzgün hizalanmış olacaqdır.

#? 4) " <div class="col-md-3"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-3"" hissəsi isə bu bölmənin "bootstrap"un "col-md-3" sinifinə aid olduğunu göstərir. "col-md-3" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 3 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 3 sütun olacaq şəkildə hizalanacaqdır.

#? 5) " <img src="/static/images/{{ blog.image }}" alt="{{ blog.title }}" class="img-fluid"> " - Burda neylədik? Bu kod, HTML-də bir şəkil (image) elementi yaratmaq üçün istifadə olunur. "img" teqi bir şəkil elementi yaratmaq üçün istifadə edilir. src atributu, görüntülənmək istənilən şəklin yolu qeyd olunur və burada /static/images/{{ blog.image }} ifadəsindən istifadə edilərək, Django-nun statik fayl idarəetmə sistemi vasitəsilə şəklin ünvanı (yolu) göstərilmişdir. alt atributu şəkil yüklənmədikdə və ya tapılmadıqda göstəriləcək alternativ mətni təyin edir və burada {{ blog.title }} ifadəsindən istifadə olunaraq şəklin başlığı alternativ mətn kimi qeyd edilmişdir. class="img-fluid" isə bu şəklin Bootstrap-ın "img-fluid" klassına aid olduğunu göstərir; bu klass şəklin eninin yerləşdiyi konteynerin eninə görə avtomatik tənzimlənməsini təmin edir. Yəni, bu kodu əlavə etdikdən sonra veb səhifənizdə {{ blog.image }} dəyişənindəki şəkil göstəriləcək, bu şəkil {{ blog.title }} dəyişənindəki başlıqla alternativ mətn kimi təyin olunacaq və şəkil yerləşdiyi konteynerin ölçüsünə görə avtomatik adaptiv (responsive) olacaqdır.

#? 5) " </div> " - Burda neylədik? "class"ı "col-md-3" olan "div" elementini bağladıq.

#? 6) " <div class="col-md-9"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-9"" hissəsi isə bu bölmənin "bootstrap"un "col-md-9" sinifinə aid olduğunu göstərir. "col-md-9" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 9 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 9 sütun olacaq şəkildə hizalanacaqdır.

#? 7) " <div class="card-body"> " - Burda neylədik? Bu kod, HTML-də bir kartın (card) içərisindəki məzmunu (content) yerləşdirmək üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card-body"" hissəsi isə bu bölmənin "bootstrap"un "card-body" sinifinə aid olduğunu göstərir. "card-body" sinifi, bir kartın içərisindəki məzmunu xüsusi bir stil (üslub) ilə göstərir və kartın əsas hissəsini təşkil edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdəki bu bölmə kartın içərisindəki məzmunu xüsusi bir stil ilə göstərəcəkdir.

#? 8) " <a href="{% url 'blog details' blog.slug %}">{{ blog.title }}</a> " - Burda neylədik? Bu kod, HTML-də bir keçid (link) elementi yaratmaq üçün istifadə olunur. "a" teqi bir keçid elementi yaratmaq üçün istifadə edilir. href atributu, keçidin yönləndiriləcəyi URL-i təyin edir və burada {% url 'blog details' blog.slug %} ifadəsindən istifadə edilərək, Django-nun URL yönləndirmə sistemi vasitəsilə "blog details" adlı URL nümunəsinə (pattern) blog.slug arqumenti ötürülməklə yaradılan URL qeyd olunmuşdur. {{ blog.title }} isə bu keçidin görünən mətnini müəyyən edir və burada blog.title dəyişənindəki başlıq (title) göstərilir. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdə {{ blog.title }} dəyişənindəki başlığı göstərən bir keçid (link) olacaq və bu keçidə kliklədikdə {% url 'blog details' blog.slug %} ifadəsi ilə yaradılan URL-ə yönləndiriləcəksiniz. Bu URL "blog details" adlı URL nümunəsinə blog.slug parametri ilə ötürülən dəyərə əsasən formalaşacaq və bu da adətən bir bloqun ətraflı (detal) səhifəsinə yönləndirəcəkdir.

#? 9) " <p class="card-text">{{ blog.description }}</p> " - Burda neylədik? Bu kod, HTML-də bir paragraf (paragraph) elementi  yaratmaq üçün istifadə olunur. "<p>"" teqi bir paraqraf yaratmaq üçün istifadə edilir. "class="card-text""" hissəsi isə bu paraqrafın Bootstrap-ın "card-text" klasına aid olduğunu göstərir, bu da paraqrafa kart daxilindəki mətn üçün xüsusi bir stil tətbiq edir. "{{ blog.description }}" hissəsi isə paraqrafın görünən mətnini təyin edir və burada "blog.description" dəyişənindəki açıqlama (təsvir) göstərilir. Yəni, bu kodu əlavə etdikdən sonra veb səhifənizdə "blog.description" dəyişənindəki açıqlamanı göstərən bir paraqraf olacaq və bu paraqraf "card-text" klasına aid olduğu üçün kart daxilindəki mətnə xüsusi bir stil tətbiq ediləcəkdir.

#? 10) " </div> " - Burda neylədik? "class"ı "card-body" olan "div" elementini bağladıq.

#? 11) " </div> " - Burda neylədik? "class"ı "col-md-9" olan "div" elementini bağladıq.

#? 12) " </div> " - Burda neylədik? "class"ı "row" olan "div" elementini bağladıq.

#? 13) " </div> " - Burda neylədik? "class"ı "card mb-3" olan "div" elementini bağladıq.

#! "_blog.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#* Bunları yazıqdan sonra biz məsələn "ana səhifədə" olan "JavaScript kursu"na klik etdikdə o kurs açılan zaman link də "http://127.0.0.1:8000/user/blogs/javascript-kursu" dəyişib belə olacaqdır. Yaxud "blogs" səhifəsində olan "Python kursu"na klik etdikdə o kurs açılan zaman link də "http://127.0.0.1:8000/user/blogs/python-kursu" olacaqdır. Yəni, biz burda "slug" adlı bir arqumentdən istifadə edərək URL-ləri daha oxunaqlı və SEO dostu hala gətirmiş olduq. Bu, istifadəçilərin və axtarış motorlarının URL-ləri daha asan başa düşməsinə və yadda saxlamasına kömək edir.


# *******************************


#& 33) İmage Uploads.

#? 1) "models.py" adlı faylın içərisində aşağıdakı kodu yazırıq:

# from django.utils.text import slugify

# class Blog(models.Model):
#     title = models.CharField(max_length=200)
#     image = models.ImageField(upload_to="blogs/", max_length=50)
#     description = models.TextField()
#     is_active = models.BooleanField(default=False)
#     is_home = models.BooleanField(default=False)
#     slug = models.SlugField(null=False, blank=True, unique=True, db_index=True, editable=False) # "null=True"dan "False" çevirdik və "editable=False" əlavə etdik.
    
#     def __str__(self):
#         return f"{self.title}"
    
#     def save(self, *args, **kwargs):
#         self.slug = slugify(self.title)
#         super().save(*args, **kwargs)
        
#? 1) " from django.utils.text import slugify " - Burda neylədik? Bu kod, Django-nun "utils.text" modulundan "slugify" funksiyasını daxil etmək üçün istifadə olunur. "slugify" funksiyası, verilən bir mətnin slug formatına çevrilməsini təmin edir. Yəni bu kodu əlavə etdikdən sonra "slugify" funksiyasını istifadə edə biləcəyik və bu funksiya ilə mətnləri slug formatına çevirə biləcəyik.

#? 2) " class Blog(models.Model): " - Burda neylədik? Bu kod, Django-nun model (model) sinifini istifadə edərək bir "Blog" adlı model yaratmaq üçün istifadə olunur. "models.Model" sinifi, Django-nun model sinifidir və bu sinifi miras alaraq yeni bir model yaradırıq. Yəni bu kodu əlavə etdikdən sonra "Blog" adlı bir model yaradılmış olacaqdır.

#? 3) " title = models.CharField(max_length=200) " - Burda neylədik? Bu kod, "Blog" modelinə "title" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.CharField" sinifi,Django-nun simvol sahəsi (character field) klasıdır və bu klasdan istifadə edərək bir simvol sahəsi yaradırıq. "max_length=200" parametri isə bu simvol sahəsininin maksimum uzunluğunu 200 simvol olaraq təyin edir. Yəni bu kodu əlavə etdikdən sonra Blog modelinə title adlı bir simvol sahəsi əlavə olunmuş olacaq və bu sahənin maksimum uzunluğu 200 simvol təşkil edəcəkdir.

#? 4) " image = models.ImageField(upload_to="blogs/", max_length=50) " - Burda neylədik? Bu kod, "Blog" modelinə "image" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.ImageField" sinifi, Django-nun şəkil sahəsi (image field) klasıdır və bu klasdan istifadə edərək bir şəkil sahəsi yaradırıq. "upload_to="blogs/"" parametri isə bu şəkil sahəsininin yüklənmiş şəkillərin "blogs/" adlı bir qovluğa yüklənməsini təmin eder. "max_length=50" parametri isə bu şəkil sahəsininin maksimum uzunluğunu 50 simvol olaraq təyin eder. Yəni bu kodu əlavə etdikdən sonra Blog modeline image adlı bir şəkil sahəsi əlavə olunmuş olacaq və bu sahənin yüklənmiş şəkillərin "blogs/" adlı bir qovluğa yüklənməsini təmin edəcək və maksimum uzunluğu 50 simvol olacaq şəkildə təyin edilmiş olacaqdır.

#? 5) " description = models.TextField() " - Burda neylədik? Bu kod, "Blog" modelinə "description" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.TextField" sinifi, Django-nun mətn sahəsi (text field) klasıdır və bu klasdan istifadə edərək bir mətn sahəsi yaradırıq. Yani bu kodu əlavə etdikdən sonra Blog modeline description adlı bir mətn sahəsi əlavə etmiş olacaq və bu sahənin uzunluğu hədsiz olacaqtır.

#? 6) " is_active = models.BooleanField(default=False) " - Burda neylədik? Bu kod, "Blog" modelinə "is_active" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.BooleanField" sinifi, Django-nun boolean sahəsi (boolean field) klasıdır və bu klasdan istifadə edərək bir boolean sahəsi yaradırıq. "default=False" parametri isə bu boolean sahəsininin varsayılan (default) dəyərini "False" olaraq təyin edər. Yəni bu kodu əlavə etdikdən sonra Blog modeline "is_active" adlı bir boolean sahəsi əlavə etmiş olacaq və bu sahənin varsayılan dəyəri "False" olacaqdır.

#? 7) " is_home = models.BooleanField(default=False) " - Burda neylədik? Bu kod, "Blog" modelinə "is_home" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.BooleanField" sinifi, Django-nun boolean sahəsi (boolean field) klasıdır və bu klasdan istifadə edərək bir boolean sahəsi yaradırıq. "default=False" parametri isə bu boolean sahəsininin varsayılan (default) dəyərini "False" olaraq təyin edər. Yəni bu kodu əlavə etdikdən sonra Blog modeline "is_home" adlı bir boolean sahəsi əlavə etmiş olacaq və bu sahənin varsayılan dəyəri "False" olacaqdır.

#? 8) " slug = models.SlugField(null=False, blank=True, unique=True, db_index=True, editable=False) " - Burda neylədik? Bu kod, "Blog" modelinə "slug" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.SlugField" sinifi, Django-nun slug sahəsi (slug field) klasıdır və bu klasdan istifadə edərək bir slug sahəsi yaradırıq. "null=False" parametri isə bu sahənin boş (null) ola bilməyəcəyini təyin edir. "blank=True" parametri isə bu sahənin formda boş buraxıla biləcəyini təyin edər. "unique=True" parametri isə bu sahənin unikal (təkrarsız) olmalı olduğunu bildirir. "db_index=True" parametri isə bu sahənin verilənlər bazasında indekslənməli olduğunu göstərir. "editable=False" parametri isə bu sahənin admin panelinde redaktə edilə bilməyəcəyini göstərir. Yəni bu kodu əlavə etdikdən sonra Blog modelinə slug adlı bir slug sahəsi əlavə edilmiş olacaq və bu sahənin boş olamayacağı, formda boş buraxıla biləcəyi, unikal olması, verilənlər bazasında indekslənməsi və admin panelində redaktə ediləməyəcəyi təyin edilmiş olacaqdır.

#? 9) " def __str__(self): " - Burda neylədik? Bu kod, Django-nun model sinifində "__str__" adlı bir metod (method) təyin etmək üçün istifadə olunur. "__str__" metodu, bir modelin nümunəsinin (instance) string (mətn) olaraq necə görsənəcəyini təyin edir. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri string olaraq "self.name" sahəsini göstərəcəkdir. Bu o deməkdir ki, "Category" modelinin nümunələri string olaraq "name" sahəsini göstərəcəkdir.

#? 10) " return f"{self.title}" " - Burda neylədik? Bu kod, "__str__" metodunun geri dönüş (return) dəyərini təyin etmək üçün istifadə olunur. "f"{self.title}"" ifadəsi, Python-un f-string formatlama (formatting) sintaksisidir və bu sintaksis ilə "self.title" sahəsinin dəyərini string olaraq geri döndürür. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri string olarak "title" sahəsinin dəyərini göstərəcəkdir.

#? 11) " def save(self, *args, **kwargs): " - Burda neylədik? Bu kod, Django-nun model sinifində "save" adlı bir metod (method) təyin etmək üçün istifadə olunur. "save" metodu, bir modelin nümunəsinin verilənlər bazasına qeyd edilməsi (saved) prosesini idarə edir. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri qeyd edilmədən öncə bu "save" metodu çalışacaq və bu metod içində göstərilən əməliyyatlar icra ediləcəkdir.

#? 12) " self.slug = slugify(self.title) " - Burda neylədik? Bu kod, "save" metodunun içərisində "self.slug" sahəsinin dəyərini təyin etmək üçün istifadə olunur. "slugify(self.title)" ifadəsi, "self.title" sahəsinin dəyərini slug formatına çevirir və bu dəyəri "self.slug" sahəsinə təyin edər. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri (obyektləri) yaddaşa verilməzdən (qeyd edilməzdən) əvvəl slug sahəsi title sahəsinin slug formatına çevrilmiş dəyərini alacaqdır.

#? 13) " super().save(*args, **kwargs) " - Burda neylədik? Bu kod, "save" metodunun içərisində Django-nun model sinifinin orijinal (original) "save" metodunu çağırmaq (call) üçün istifadə olunur. super() ifadəsi Django-nun model sinfinin orijinal save metodunu əldə etməyə imkan verir və bu metodu çağıraraq modelin nümunəsinin (obyektinin) verilənlər bazasına qeyd edilməsini təmin edir. *args və kwargs ifadələri isə bu metodu çağırarkən ötürülən bütün arqumentləri (arguments) və açar sözü arqumentlərini (keyword arguments) orijinal save metoduna ötürməyə yarayır. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri (obyektləri) yaddaşa verilməzdən əvvəl slug sahəsi title sahəsinin slug formatına çevrilmiş dəyərini alacaq və daha sonra modelin nümunəsi verilənlər bazasına qeyd ediləcəkdir.

#! "models.py" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.        


#? 2) Daha sonra baş ana qovluğun içərisində "uploads" adlı bir qovluq yaradırıq.

#? 3) "settings.py" adlı faylın içərisində aşağıdakı kodu yazırıq:

# MEDIA_ROOT = BASE_DIR / "uploads"

# MEDIA_URL = "/images/"

#? 1) " MEDIA_ROOT = BASE_DIR / "uploads" " - Burda neylədik? Bu kod, Django-nun media fayllarının (media files) saxlanacağı kök (root) qovluğunu təyin etmək üçün istifadə olunur. "BASE_DIR" dəyişəni, Django layihəsinin əsas (base) qovluğunu təmsil edir və "uploads" adlı bir qovluq bu əsas qovluğun içərisində yaradılacaqdır. Yəni bu kodu əlavə etdikdən sonra media fayllarınız "uploads" adlı bir qovluqda saxlanacaqdır.

#? 2) " MEDIA_URL = "/images/" " - Burda neylədik? Bu kod, Django-nun media fayllarına (media files) URL vasitəsilə necə daxil olunacağını təyin etmək üçün istifadə olunur. "MEDIA_URL" dəyişəni, media fayllarına daxil olmaq üçün istifadə olunan URL yolunu göstərir. Bu nümunədə, media fayllarına "/images/" URL-i vasitəsilə daxil olunacaqdır. Yəni bu kodu əlavə etdikdən sonra media fayllarınıza "/images/" URL-i vasitəsilə daxil ola biləcəksiniz. Məsələn, bir media faylına "/images/filename.jpg" kimi bir URL ilə daxil ola bilərsiniz.

#! "settings.py" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verər deyə, hər ehtimal bura əlavə etdim.


#^ 45) Bunu yazdıqdan sonra yeni bir miqrasiya (migration) faylı yaradacağıq. Onun üçün terminalda aşağıdakı əmri yazırıq:
#* python manage.py makemigrations
#^ Bu əmri işlətdikdə "Migrations for 'myapp\migrations\0006_alter_blog_image.py", "~ Alter field image on blog" kimi mesajlar görsənəcəkdir. Bu mesajlar, yeni bir miqrasiya faylı yaradıldığını və bu miqrasiya faylında "Blog" modelindəki "image" sahəsinin dəyişdirildiyini göstərir. Yəni bu əmri işlətdikdən sonra yeni bir miqrasiya faylı yaradılmış olacaqdır və bu miqrasiya faylında "Blog" modelindeki "image" sahəsinin dəyişdirildiyi qeyd edilmiş olacaqdır. Həmçinin ana qovluq olan "myproject"in içərisində də "migrations" adlı bir qovluq yaradılacaq və o qovluğun içində "0006_alter_blog_image.py" adlı bir fayl yaradılacaqdır. 
#^ 46) Daha sonra bu miqrasiyanı tətbiq etmək üçün aşağıdakı əmri yazırıq:
#* python manage.py migrate
#^ Bu əmri işlətdikdə "Applying myapp.0006_alter_blog_image... OK" kimi mesaj görsənəcəkdir. Bu mesaj, Django-nun bu miqrasiyanı uğurla tətbiq etdiyini göstərir. Yəni bu əmri işlətdikdən sonra bu miqrasiya tətbiq edilmiş olacaqdır və "Blog" modelindeki "image" sahəsi yeni tərifinə uyğun olaraq dəyişdirilmiş olacaqdır.
#^ 47) Bunları yazdıqdan sonra "admin" panelinə daxil olaraq yeni bir kurs əlavə edək. 
#* http://127.0.0.1:8000/admin/
#^ Belə yazdıqdan sonra "Enter" düyməsinə kliklədikdə, "admin" panelinə daxil olacağıq və burada biz "Blog" və "Category" modellərinin görsənəcəyini görəcəyik. Bu o deməkdir ki, biz uğurla "Blog" və "Category" modellərini admin panelinə əlavə etmişik və bu modelləri idarə edə biləcəyik.
#^ 48) "admin paneli"ndə ilk olan "jquery kursu"na klik edirik. Açılan siyahıda "Image:" hissəsində "Choose File" düyməsinə klik edirik və qovluğumuzun içərisində "jqeury"ə aid olan şəkli seçirik. Seçdikdən sonra "Save" düyməsinə klik edirik və beləliklə "jquery kursu"na aid olan şəkil yüklənmiş olacaqdır. O zaman "Currently" hissəsində də şəkil yolu "Currently: blogs/jquery.jpg" bu formada göstəriləcəkdir. Yəni bu əmri işlətdikdən sonra "jquery kursu"na aid olan şəkil yüklənmiş olacaqdır və "Currently" hissəsində bu şəkilin yolu göstərilmiş olacaqdır və biz daha sonra "visual studio code"a daxil olduqda sol tərəfdə olan qovluqlar siyahısında yaratdığımız "uploads" adlı qovluğun içərisində "blogs" adlı bir qovluğun yarandığını və bu qovluğun içərisində "jquery.jpg" adlı bir şəkil faylının olduğunu görəcəyik. Bu o deməkdir ki, biz uğurla "jquery kursu"na aid olan şəkili yükləmişik və bu şəkil "uploads/blogs/jquery.jpg" yolunda saxlanmış olacaqdır. Yəni bu əmri işlətdikdən sonra "jquery kursu"na aid olan şəkil yüklənmiş olacaqdır və bu şəkil "uploads/blogs/jquery.jpg" yolunda saxlanmış olacaqdır.
#^ 49) Daha sonra ikinci olan "JavaScript kursu"na  Açılan siyahıda "Image:" hissəsində "Choose File" düyməsinə klik edirik və qovluğumuzun içərisində "javascriptə"ə aid olan şəkli seçirik. Seçdikdən sonra "Save" düyməsinə klik edirik və beləliklə "javascript kursu"na aid olan şəkil yüklənmiş olacaqdır. O zaman "Currently" hissəsində də şəkil yolu "Currently: blogs/javascript.jpeg" bu formada göstəriləcəkdir. Yəni bu əmri işlətdikdən sonra "javascript kursu"na aid olan şəkil yüklənmiş olacaqdır və "Currently" hissəsində bu şəkilin yolu göstərilmiş olacaqdır və biz daha sonra "visual studio code"a daxil olduqda sol tərəfdə olan qovluqlar siyahısında yaratdığımız "uploads" adlı qovluğun içərisində "blogs" adlı bir qovluğun yarandığını və bu qovluğun içərisində "javascript.jpeg" adlı bir şəkil faylının olduğunu görəcəyik. Bu o deməkdir ki, biz uğurla "javascript kursu"na aid olan şəkili yükləmişik və bu şəkil "uploads/blogs/javascript.jpeg" yolunda saxlanmış olacaqdır. Yəni bu əmri işlətdikdən sonra "javascript kursu"na aid olan şəkil yüklənmiş olacaqdır və bu şəkil "uploads/blogs/javascript.jpeg" yolunda saxlanmış olacaqdır.
#^ 50) Ardınca üçüncü olan "Python kursu"na  Açılan siyahıda "Image:" hissəsində "Choose File" düyməsinə klik edirik və qovluğumuzun içərisində "python"a aid olan şəkli seçirik. Seçdikdən sonra "Save" düyməsinə klik edirik və beləliklə "python kursu"na aid olan şəkil yüklənmiş olacaqdır. O zaman "Currently" hissəsində də şəkil yolu "Currently: blogs/python.jpeg" bu formada göstəriləcəkdir. Yəni bu əmri işlətdikdən sonra "python kursu"na aid olan şəkil yüklənmiş olacaqdır və "Currently" hissəsində bu şəkilin yolu göstərilmiş olacaqdır və biz daha sonra "visual studio code"a daxil olduqda sol tərəfdə olan qovluqlar siyahısında yaratdığımız "uploads" adlı qovluğun içərisində "blogs" adlı bir qovluğun yarandığını və bu qovluğun içərisində "python.jpeg" adlı bir şəkil faylının olduğunu görəcəyik. Bu o deməkdir ki, biz uğurla "python kursu"na aid olan şəkili yükləmişik və bu şəkil "uploads/blogs/python.jpeg" yolunda saxlanmış olacaqdır. Yəni bu əmri işlətdikdən sonra "python kursu"na aid olan şəkil yüklənmiş olacaqdır və bu şəkil "uploads/blogs/python.jpeg" yolunda saxlanmış olacaqdır.
#^ 51) Sonuncu olan "Tam Veb Proqramlaşdırma Kursu - Telimi"nə  Açılan siyahıda "Image:" hissəsində "Choose File" düyməsinə klik edirik və qovluğumuzun içərisində "Tam Veb Proqramlaşdırma Kursu - Telimi"na aid olan şəkli seçirik. Seçdikdən sonra "Save" düyməsinə klik edirik və beləliklə "Tam Veb Proqramlaşdırma Kursu - Telimi"nə aid olan şəkil yüklənmiş olacaqdır. O zaman "Currently" hissəsində də şəkil yolu "Currently: blogs/all.jpeg" bu formada göstəriləcəkdir. Yəni bu əmri işlətdikdən sonra "Tam Veb Proqramlaşdırma Kursu - Telimi"nə aid olan şəkil yüklənmiş olacaqdır və "Currently" hissəsində bu şəkilin yolu göstərilmiş olacaqdır və biz daha sonra "visual studio code"a daxil olduqda sol tərəfdə olan qovluqlar siyahısında yaratdığımız "uploads" adlı qovluğun içərisində "blogs" adlı bir qovluğun yarandığını və bu qovluğun içərisində "all.jpeg" adlı bir şəkil faylının olduğunu görəcəyik. Bu o deməkdir ki, biz uğurla "Tam Veb Proqramlaşdırma Kursu - Telimi"nə aid olan şəkili yükləmişik və bu şəkil "uploads/blogs/all.jpeg" yolunda saxlanmış olacaqdır. Yəni bu əmri işlətdikdən sonra "Tam Veb Proqramlaşdırma Kursu - Telimi"nə aid olan şəkil yüklənmiş olacaqdır və bu şəkil "uploads/blogs/all.jpeg" yolunda saxlanmış olacaqdır.

#^ 52) Daha sonra "DB Browser (SQLite)" proqramını açırıq.
#^ 53) "DB Browser (SQLite)" proqramında "Open Database" düyməsinə klikləyirik.
#^ 54) Açılan pəncərədə "myproject" adlı qovluğun içərisində "db.sqlite3" adlı bir fayl var. O faylı seçirik və "Open" düyməsinə klikləyirik.
#^ 55) "myapp_blog" cədvəlində üzərinə gəlib sağ kliklədikdə "Browse Data" seçimini seçirik və bu cədvəldə "id", "title", "image", "description", "is_active", "is_home", "slug" və "image" kimi sütunların olduğunu görürük. "image" sütunun altında isə yüklədiyimiz şəkillərin yollarının olduğunu görürük. Məsələn, "Tam Veb Proqramlaşdırma Kursu - Telimi"nə aid olan şəkilin yolu "blogs/all.jpeg", "Python kursu"na aid olan şəkilin yolu "blogs/python.jpeg", "javascript kursu"na aid olan şəkilin yolu "blogs/javascript.jpeg" və "jquery kursu"na aid olan şəkilin yolu "blogs/jquery.jpg" kimi göstərilmiş olacaqdır. Yəni bu əmri işlətdikdən sonra "myapp_blog" cədvəlində yüklədiyimiz şəkillərin yollarını görmüş olacayıq. Bu o deməkdir ki, biz uğurla şəkil yükləmişik və bu şəkillərin yolları verilənlər bazasında qeyd edilmiş olacaqdır.


#? 4) Bunları yazdıqdan sonra səhifəmizdə olan "card"larda olan şəkillər görünməyəcək. Onu görünən hala gətirmək üçün "urls.py" adlı faylın içərisində aşağıdakı kodu yazırıq:

# from django.urls import path, include

# from django.conf.urls.static import static

# from django.conf import settings

# urlpatterns = [
#     path('admin/', admin.site.urls),
    
#     path('user/', include('myapp.urls')),
# ] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

#? 1) " from django.urls import path, include " - Burda neylədik? Bu kod, Django-nun URL yönləndirmə (URL routing) sistemində istifadə olunan "path" və "include" funksiyalarını daxil etmək üçün istifadə olunur. "path" funksiyası, URL nümunələrini (patterns) təyin etmək üçün istifadə olunur, "include" funksiyası isə digər URL konfiqurasiyalarını daxil etmək üçün istifadə olunur. Yəni bu kodu əlavə etdikdən sonra "path" və "include" funksiyalarını istifadə edərək URL nümunələri təyin edə biləcəyik və digər URL konfiqurasiyalarını daxil edə biləcəyik.

#? 2) " from django.conf.urls.static import static " - Burda neylədik? Bu kod, Django-nun statik və media fayllarının URL-lərini təmin etmək üçün istifadə olunan "static" funksiyasını daxil etmək üçün istifadə olunur. "static" funksiyası, statik və media fayllarının URL-lərini təmin etmək üçün istifadə olunur. Yəni bu kodu əlavə etdikdən sonra "static" funksiyasını istifadə ederek statik ve media fayllarının URL-lərini təmin edə biləcəyik.

#? 3) " from django.conf import settings " - Burda neylədik? Bu kod, Django-nun konfiqurasiya (configuration) sistemində istifadə olunan "settings" modulunu daxil etmək üçün istifadə olunur. "settings" modulu, Django layihəsinin konfiqurasiya ayarlarını (configuration settings) ehtiva edir və bu modulu daxil edərək bu ayarlara daxil ola bilərik. Yəni bu kodu əlavə etdikdən sonra settings modulundan istifadə edərək Django layihəsinin konfiqurasiya ayarlara (tənzimləmələrinə) daxil ola bilərik.

#? 4) " urlpatterns = [ path('admin/', admin.site.urls), path('user/', include('myapp.urls')), ] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) " - Burda neylədik? Bu kod, Django-nun URL yönləndirmə (URL routing) sistemində URL nümunələrini (patterns) təyin etmək və media fayllarının URL-lərini təmin etmək üçün istifadə olunur. "urlpatterns" adlı bir siyahı (list) yaradılır və bu siyahıya iki URL nümunəsi əlavə edilir: "admin/" URL nümunəsi admin panelinə yönləndirir və "user/" URL nümunəsi isə "myapp" adlı bir tətbiqin (app) URL konfiqurasiyasını daxil edir. Daha sonra "+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)" ifadəsi əlavə edilərək media fayllarının URL-lərinin təmin edilməsi (əlçatan olması) təmin edilir. Yəni bu kodu əlavə etdikdən sonra admin panelinə və myapp tətbiqinə (app) yönləndirmə funksiyası işləyəcək, həmçinin media fayllarının URL-ləri aktivləşmiş (təmin edilmiş) olacaqdır.

#! "urls.py" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 5) "_blog.html" adlı faylın içərisində aşağıdakı kodları yazırıq.

# {% load static %}

# <div class="card mb-3">
#     <div class="row">
#         <div class="col-md-3">
#             <img src="{{ blog.image.url }}" alt="{{ blog.title }}" class="img-fluid">
#         </div>
#         <div class="col-md-9">
#             <div class="card-body">
#                 <a href="{% url 'blog details' blog.slug %}">
#                 {{ blog.title }}
#                 </a>
#                 <p class="card-text">{{ blog.description }}</p>
#             </div>
#         </div>
#     </div>
# </div>

#? 1) " {% load static %} " - Burda neylədik? Bu kod, Django-nun statik fayllarını (static files) idarə etmək üçün istifadə olunan "static" adlı bir template tag kitabxanasını yükləyir. Bu, şablonunuzda statik faylları (məsələn, CSS, JavaScript, şəkillər) istifadə etmək üçün lazım olan bir addımdır.

#? 2) " <div class="card mb-3"> " - Burda neylədik? Bu kod, HTML-də bir kart (card) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card mb-3"" hissəsi isə bu bölmənin "bootstrap"un "card" sinifinə və "mb-3" sinfinə aid olduğunu göstərir. card sinfi bir kart komponenti yaratmaq üçün istifadə olunur və daxilindəki elementləri xüsusi bir stil (üslub) ilə göstərir. "mb-3" sinfi isə bu blokun (bölmənin) alt hissəsinə 3 vahidlik boşluq (margin-bottom) əlavə edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə xüsusi stilə malik bir kart görünəcək və bu kartın altında 3 vahidlik boşluq buraxılacaqdır.

#? 3) " <div class="row"> " - Burda neylədik? Bu kod, HTML-də bir sıra (row) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="row"" hissəsi isə bu bölmənin "bootstrap"un "row" sinifinə aid olduğunu göstərir. "row" sinifi, içərisindəki sütunların (columns) düzgün hizalanmasını təmin edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki sütunlar düzgün hizalanmış olacaqdır.

#? 4) " <div class="col-md-3"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-3"" hissəsi isə bu bölmənin "bootstrap"un "col-md-3" sinifinə aid olduğunu göstərir. "col-md-3" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 3 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 3 sütun olacaq şəkildə hizalanacaqdır.

#? 5) " <img src="{{ blog.image.url }}" alt="{{ blog.title }}" class="img-fluid"> " - Burda neylədik? Bu kod, HTML-də bir şəkil (image) elementi yaratmaq üçün istifadə olunur. "img" teqi bir şəkil elementi yaratmaq üçün istifadə olunur. src atributu göstəriləcək şəklin URL-ni müəyyən edir və burada {{ blog.image.url }} ifadəsi Django-nun template (şablon) dilində "blog" obyektinin "image" sahəsinin (field) URL-ni ifadə edir. alt atributu şəkil yüklənmədikdə və ya əlçatan olmadıqda göstəriləcək alternativ mətni müəyyən edir və burada {{ blog.title }} ifadəsi "blog" obyektinin "title" sahəsini təmsil edir. class="img-fluid" hissəsi isə bu şəklin Bootstrap-ın "img-fluid" klasına aid olduğunu göstərir, bu da şəklin responsiv (həssas) olmasını təmin edir və ekran ölçüsünə görə avtomatik olaraq miqyaslanmasını (uyğunlaşmasını) təmin edir. 

#? 5) " </div> " - Burda neylədik? "class"ı "col-md-3" olan "div" elementini bağladıq.

#? 6) " <div class="col-md-9"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-9"" hissəsi isə bu bölmənin "bootstrap"un "col-md-9" sinifinə aid olduğunu göstərir. "col-md-9" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 9 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 9 sütun olacaq şəkildə hizalanacaqdır.

#? 7) " <div class="card-body"> " - Burda neylədik? Bu kod, HTML-də bir kartın (card) içərisindəki məzmunu (content) yerləşdirmək üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card-body"" hissəsi isə bu bölmənin "bootstrap"un "card-body" sinifinə aid olduğunu göstərir. "card-body" sinifi, bir kartın içərisindəki məzmunu xüsusi bir stil (üslub) ilə göstərir və kartın əsas hissəsini təşkil edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdəki bu bölmə kartın içərisindəki məzmunu xüsusi bir stil ilə göstərəcəkdir.

#? 8) " <a href="{% url 'blog details' blog.slug %}">{{ blog.title }}</a> " - Burda neylədik? Bu kod, HTML-də bir keçid (link) elementi yaratmaq üçün istifadə olunur. "a" teqi bir keçid elementi yaratmaq üçün istifadə edilir. href atributu, keçidin yönləndiriləcəyi URL-i təyin edir və burada {% url 'blog details' blog.slug %} ifadəsindən istifadə edilərək, Django-nun URL yönləndirmə sistemi vasitəsilə "blog details" adlı URL nümunəsinə (pattern) blog.slug arqumenti ötürülməklə yaradılan URL qeyd olunmuşdur. {{ blog.title }} isə bu keçidin görünən mətnini müəyyən edir və burada blog.title dəyişənindəki başlıq (title) göstərilir. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdə {{ blog.title }} dəyişənindəki başlığı göstərən bir keçid (link) olacaq və bu keçidə kliklədikdə {% url 'blog details' blog.slug %} ifadəsi ilə yaradılan URL-ə yönləndiriləcəksiniz. Bu URL "blog details" adlı URL nümunəsinə blog.slug parametri ilə ötürülən dəyərə əsasən formalaşacaq və bu da adətən bir bloqun ətraflı (detal) səhifəsinə yönləndirəcəkdir.

#? 9) " <p class="card-text">{{ blog.description }}</p> " - Burda neylədik? Bu kod, HTML-də bir paragraf (paragraph) elementi  yaratmaq üçün istifadə olunur. "<p>"" teqi bir paraqraf yaratmaq üçün istifadə edilir. "class="card-text""" hissəsi isə bu paraqrafın Bootstrap-ın "card-text" klasına aid olduğunu göstərir, bu da paraqrafa kart daxilindəki mətn üçün xüsusi bir stil tətbiq edir. "{{ blog.description }}" hissəsi isə paraqrafın görünən mətnini təyin edir və burada "blog.description" dəyişənindəki açıqlama (təsvir) göstərilir. Yəni, bu kodu əlavə etdikdən sonra veb səhifənizdə "blog.description" dəyişənindəki açıqlamanı göstərən bir paraqraf olacaq və bu paraqraf "card-text" klasına aid olduğu üçün kart daxilindəki mətnə xüsusi bir stil tətbiq ediləcəkdir.

#? 10) " </div> " - Burda neylədik? "class"ı "card-body" olan "div" elementini bağladıq.

#? 11) " </div> " - Burda neylədik? "class"ı "col-md-9" olan "div" elementini bağladıq.

#? 12) " </div> " - Burda neylədik? "class"ı "row" olan "div" elementini bağladıq.

#? 13) " </div> " - Burda neylədik? "class"ı "card mb-3" olan "div" elementini bağladıq.

#! "_blog.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 6) "blog-details.html" adlı faylın içərisində aşağıdakı kodları yazırıq.

# {% block content %}

# <div class="container mt-3">
#     <div class="row">
#         <div class="col-3">

#             {% include 'partials/_categories.html' %}

#         </div>

#         <div class="col-9">

#         <div class="card mb-3">
#             <div class="row">
#                 <div class="col-md-3">
#                     <img src="{{ blog.image.url }}" class="img-fluid rounded-start" alt="{{ blog.title }}">
#                 </div>
#                 <div class="col-md-9">
#                     <div class="card-body">
#                         <h5 class="card-title">
#                             {{ blog.title }}
#                         </h5>
#                         <p class="card-text">{{ blog.description }}</p>
#                     </div>
#                 </div>
#             </div>
#         </div>
#         </div>
#     </div>
# </div>

# {% endblock %}

#? 1) " {% block content %} " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir blokun (block) başlanğıcını göstərir. "content" adlı bir blok yaratırıq. Bu blok, alt şablonlarda doldurulacaq və fərqli məzmunlar göstərəcəkdir. Yəni bu kodu əlavə etdikdən sonra "index.html" adlı şablonda "content" adlı bir blokun başlanğıcını göstərmiş oluruq.

#? 2) " <div class="container mt-3"> " - Burda neylədik? Bu kod, HTML-də bir konteyner (container) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="container mt-3"" hissəsi isə bu bölmənin "bootstrap"un "container" sinifinə ve "mt-3" sinifinə aid olduğunu göstərir. "container" sinifi, içərisindəki məzmunu mərkəzləşdirir və genişliyini müəyyən bir maksimuma qədər məhdudlaşdırır. "mt-3" sinifi isə bu bölmənin üstündə 3 vahid boşluq (margin-top) əlavə edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki məzmun mərkəzləşdirilmiş və genişliyi müəyyən bir maksimuma qədər məhdudlaşdırılmış olacaqdır və bu bölmənin üstündə 3 vahid boşluq olacaqdır.

#? 3) " <div class="row"> " - Burda neylədik? Bu kod, HTML-də bir sıra (row) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="row"" hissəsi isə bu bölmənin "bootstrap"un "row" sinifinə aid olduğunu göstərir. "row" sinifi, içərisindəki sütunların (columns) düzgün hizalanmasını təmin edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki sütunlar düzgün hizalanmış olacaqdır.

#? 4) " <div class="col-3"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-3"" hissəsi isə bu bölmənin "bootstrap"un "col-3" sinifinə aid olduğunu göstərir. "col-3" sinifi, bu sütunun genişliyinin 12 sütunlu bir ızgarada (grid) 3 sütun genişliyində olduğunu göstərir. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə, 12 sütunlu bir ızgarada 3 sütun genişliyində olacaqdır.

#? 5) " {% include 'partials/_categories.html' %} " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir şablonu daxil etmək (include) üçün istifadə olunur. "{% include 'partials/_categories.html' %}" hissəsi, "partials" adlı qovluğun içərisindəki "_categories.html" adlı şablonu cari şablona daxil edər. Yəni bu kodu əlavə etdikdən sonra "base.html" adlı şablonda "partials/_categories.html" adlı şablonun içərisindəki kodlar işlənəcək və nəticədə "base.html" adlı şablonda "partials/_categories.html" adlı şablonun içərisindəki kodlar görünəcəkdir.

#? 6) " </div> " - Burda neylədik? "class"ı "col-3" olan "div" elementini bağladıq.

#? 7) " <div class="col-9"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-9"" hissəsi isə bu bölmənin "bootstrap"un "col-9" sinifinə aid olduğunu göstərir. "col-9" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sisteminde 9 sütun genişliyində olduğunu göstərir. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə genişliyi 9 sütun olacaqdır.

#? 8) " <div class="card mb-3"> " - Burda neylədik? Bu kod, HTML-də bir kart (card) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card mb-3"" hissəsi isə bu bölmənin "bootstrap"un "card" sinifinə və "mb-3" sinfinə aid olduğunu göstərir. card sinfi bir kart komponenti yaratmaq üçün istifadə olunur və daxilindəki elementləri xüsusi bir stil (üslub) ilə göstərir. "mb-3" sinfi isə bu blokun (bölmənin) alt hissəsinə 3 vahidlik boşluq (margin-bottom) əlavə edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə xüsusi stilə malik bir kart görünəcək və bu kartın altında 3 vahidlik boşluq buraxılacaqdır.

#? 9) " <div class="row"> " - Burda neylədik? Bu kod, HTML-də bir sıra (row) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="row"" hissəsi isə bu bölmənin "bootstrap"un "row" sinifinə aid olduğunu göstərir. "row" sinifi, içərisindəki sütunların (columns) düzgün hizalanmasını təmin edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki sütunlar düzgün hizalanmış olacaqdır.

#? 10) " <div class="col-md-3"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-3"" hissəsi isə bu bölmənin "bootstrap"un "col-md-3" sinifinə aid olduğunu göstərir. "col-md-3" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 3 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 3 sütun olacaq şəkildə hizalanacaqdır.

#? 11) " <img src="{{ blog.image.url }}" class="img-fluid rounded-start" alt="{{ blog.title }}"> " - Burda neylədik? Bu kod, HTML-də bir şəkil (image) elementi yaratmaq üçün istifadə olunur. "img" teqi bir şəkil elementi yaratmaq üçün istifadə olunur. src atributu göstəriləcək şəklin URL-ni müəyyən edir və burada {{ blog.image.url }} ifadəsi Django-nun template (şablon) dilində "blog" obyektinin "image" sahəsinin (field) URL-ni ifadə edir. alt atributu şəkil yüklənmədikdə və ya əlçatan olmadıqda göstəriləcək alternatif mətni müəyyən edir və burada {{ blog.title }} ifadəsi "blog" obyektinin "title" sahəsini təmsil edir. class="img-fluid rounded-start" hissəsi isə bu şəklin Bootstrap-ın "img-fluid" klasına aid olduğunu göstərir, bu da şəklin responsiv (həssas) olmasını təmin edir və ekran ölçüsünə görə avtomatik olaraq miqyaslanmasını (uyğunlaşmasını) təmin edir. Ayrıca, "rounded-start" sinifi ise bu şəklin sol tərəfinin yuvarladılmış künclərə sahib olmasını təmin edər.

#? 12) " </div> " - Burda neylədik? "class"ı "col-md-3" olan "div" elementini bağladıq.

#? 13) " <div class="col-md-9"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-9"" hissəsi isə bu bölmənin "bootstrap"un "col-md-9" sinifinə aid olduğunu göstərir. "col-md-9" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 9 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 9 sütun olacaq şəkildə hizalanacaqdır.

#? 14) " <div class="card-body"> " - Burda neylədik? Bu kod, HTML-də bir kartın (card) içərisindəki məzmunu (content) yerləşdirmək üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card-body"" hissəsi isə bu bölmənin "bootstrap"un "card-body" sinifinə aid olduğunu göstərir. "card-body" sinifi, bir kartın içərisindəki məzmunu xüsusi bir stil (üslub) ilə göstərir və kartın əsas hissəsini təşkil edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdəki bu bölmə kartın içərisindəki məzmunu xüsusi bir stil ilə göstərəcəkdir.

#? 15) " <h5 class="card-title">{{ blog.title }}</h5> " - Burda neylədik? Bu kod, HTML-də bir başlıq (heading) elementi yaratmaq üçün istifadə olunur. <h5> teqi HTML-də bir başlıq səviyyəsini bildirir və burada card-title klasına sahib bir başlıq yaradılmışdır. {{ blog.title }} ifadəsi isə Django-nun şablon dilində (template language) bir dəyişəni təmsil edir və bu dəyişənin dəyəri blog.title olaraq qeyd olunmuşdur. Yəni, bu kodu əlavə etdikdən sonra veb səhifənizdə blog.title dəyişəninin dəyəri card-title klasına sahib bir başlıq kimi görüntülənəcəkdir.

#? 16) " <p class="card-text">{{ blog.description }}</p> " - Burda neylədik? Bu kod, HTML-də bir paragraf (paragraph) elementi  yaratmaq üçün istifadə olunur. "<p>"" teqi bir paraqraf yaratmaq üçün istifadə edilir. "class="card-text""" hissəsi isə bu paraqrafın Bootstrap-ın "card-text" klasına aid olduğunu göstərir, bu da paraqrafa kart daxilindəki mətn üçün xüsusi bir stil tətbiq edir. "{{ blog.description }}" hissəsi isə paraqrafın görünən mətnini təyin edir və burada "blog.description" dəyişənindəki açıqlama (təsvir) göstərilir. Yəni, bu kodu əlavə etdikdən sonra veb səhifənizdə "blog.description" dəyişənindəki açıqlamanı göstərən bir paraqraf olacaq və bu paraqraf "card-text" klasına aid olduğu üçün kart daxilindəki mətnə xüsusi bir stil tətbiq ediləcəkdir.

#? 17) " </div> " - Burda neylədik? "class"ı "card-body" olan "div" elementini bağladıq.

#? 18) " </div> " - Burda neylədik? "class"ı "col-md-9" olan "div" elementini bağladıq.

#? 19) " </div> " - Burda neylədik? "class"ı "row" olan "div" elementini bağladıq.

#? 20) " </div> " - Burda neylədik? "class"ı "card mb-3" olan "div" elementini bağladıq.

#? 21) " </div> " - Burda neylədik? "class"ı "col-9" olan "div" elementini bağladıq.

#? 22) " </div> " - Burda neylədik? "class"ı "row" olan "div" elementini bağladıq.

#? 23) " </div> " - Burda neylədik? "class"ı "container mt-3" olan "div" elementini bağladıq.

#? 24) " {% endblock %} " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir blokun (block) sonunu göstərir. "content" adlı blokun sonunu göstərmiş oluruq. Yəni bu kodu əlavə etdikdən sonra "index.html" adlı şablonda "content" adlı blokun sonunu göstərmiş oluruq.

#! "blog-details.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#* Belə yazdıqda biz "Tam Veb Proqramlaşdırma Kursu - Telimi", "Python kursu", "javascript kursu" və "jquery kursu"na aid olan şəkilləri yükləmiş olacayıq və bu şəkillərin yolları verilənlər bazasında qeyd edilmiş olacaqdır. Daha sonra "DB Browser (SQLite)" proqramında "myapp_blog" cədvəlində yüklədiyimiz şəkillərin yollarını görmüş olacayıq. Həmçinin səhifəmizdə olan "card"larda olan şəkillər də görünən hala gələcəkdir. Əlavə olaraq hər hansısa bir "card"ın "title" hissəsinə klik etdikdə açılan səhifədə də "card"ın şəkil hissəsi görünəcəkdir.









#! https://pillow.readthedocs.io/en/stable/installation/basic-installation.html - Pillow kitabxanasını quraşdırmaq üçün bu linkə daxil olub orada göstərilən təlimatlara əməl edə bilərsiniz. Bu təlimatlar, müxtəlif əməliyyat sistemləri üçün Pillow kitabxanasının necə quraşdırılacağını ətraflı şəkildə izah edir. Əgər Python və pip quraşdırılmışsa, adətən "pip install Pillow" komutunu terminalda işlədərək Pillow kitabxanasını quraşdıra bilərsiniz. Əgər əlavə asılılıqlar varsa, təlimatlarda bu barədə məlumat veriləcəkdir.


# *******************************


#& 34) Html Editor.

#? 1) Öncə Virtual mühiti keçid edək.

#^ 1) Virtual mühiti aktivləşdirdikdən sonra, ora keçmək üçün terminalda aşağıdakı əmri daxil edin:
#* my-env\Scripts\activate
#^ Bu əmr, "my-env" adlı virtual mühiti aktivləşdirəcəkdir və bu dəfə terminalda olduğumuz yerin qarşısında "(my-env)" yazısı görünəcəkdir. Yəni belə yazılacaqdır: "(my-env) PS D:\Y-Dərslər-2\1) PYTHON\37) Django - Web Proqramlaşdırma\26 - 329) Html Editor>". 
#^ 2) Əgər virtual mühiti deaktivləşdirmək istəsəniz, terminalda aşağıdakı əmri daxil edin:
#* deactivate
#^ 3) İndi isə virtual mühitə "ckeditor" adlı bir paket quraşdırmaq üçün terminalda aşağıdakı əmri daxil edin:
#* python -m pip install django-ckeditor
#^ Bu əmr, virtual mühitdə "django-ckeditor" adlı paketi quraşdıracaqdır. "django-ckeditor" paketi, Django layihələrində CKEditor adlı bir HTML redaktorunu istifadə etməyə imkan verir. Yəni bu əmr işlədildikdən sonra virtual mühitdə "django-ckeditor" adlı paket quraşdırılmış olacaqdır və bu paketi Django layihənizdə istifadə edə biləcəksiniz.


#? 2) "ckeditor" adlı paketi quraşdırdıqdan sonra, "myproject" adlı əsas qovluğun içərisində "myproject" qovluğunda yerləşən "settings.py" faylını açırıq və onun "INSTALLED_APPS" adlı siyahısına (adətən 33-cü sətrə düşür bu yer) "ckeditor" adlı paketi əlavə edirik. Yəni "INSTALLED_APPS" adlı siyahıya "ckeditor" adlı tətbiqi əlavə edirik. Bu, Django proyektinizin "ckeditor" adlı tətbiqi tanımasını və onunla əlaqəli funksionallığı istifadə etməsini təmin edir. Yəni "INSTALLED_APPS" siyahısında 'django.contrib.admin','django.contrib.auth','django.contrib.contenttypes','django.contrib.sessions','django.contrib.messages','django.contrib.staticfiles', kimi yazılar var. Bu yazıların altına 'ckeditor,' yazırıq. 
#? Yəni belə olacaqdır: INSTALLED_APPS = ['myapp', 'django.contrib.admin','django.contrib.auth','django.contrib.contenttypes','django.contrib.sessions','django.contrib.messages','django.contrib.staticfiles', 'ckeditor'] Bu, "INSTALLED_APPS" siyahısına "ckeditor" adlı paketi əlavə etdikdən sonra, Django proyektiniz "ckeditor" adlı tətbiqi tanıyacaq və onunla əlaqəli funksionallığı istifadə etməyə başlayacaqdır. Bu, CKEditor adlı HTML redaktorunu Django layihənizdə istifadə etməyə imkan verəcəkdir.


#? 3) "models.py" adlı faylın içərisində aşağıdakı kodu yazırıq.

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

#? 1) " from django.utils.text import slugify " - Burda neylədik? Bu kod, Django-nun "utils.text" modulundan "slugify" funksiyasını daxil etmək üçün istifadə olunur. "slugify" funksiyası, verilən bir mətnin slug formatına çevrilməsini təmin edir. Yəni bu kodu əlavə etdikdən sonra "slugify" funksiyasını istifadə edə biləcəyik və bu funksiya ilə mətnləri slug formatına çevirə biləcəyik.

#? 2) " from ckeditor.fields import RichTextField " - Burda neylədik? Bu kod, "ckeditor.fields" modulundan "RichTextField" adlı bir sahə (field) növünü daxil etmək üçün istifadə olunur. "RichTextField", CKEditor adlı HTML redaktorunu istifadə edərək zəngin mətn (rich text) sahəsi yaratmaq üçün istifadə olunur. Yəni bu kodu əlavə etdikdən sonra "RichTextField" adlı bir sahə növünü istifadə edə biləcəyik və bu sahə növü ilə zəngin mətn sahələri yarada biləcəyik.

#? 3) " class Blog(models.Model): " - Burda neylədik? Bu kod, Django-nun model (model) sinifini istifadə edərək bir "Blog" adlı model yaratmaq üçün istifadə olunur. "models.Model" sinifi, Django-nun model sinifidir və bu sinifi miras alaraq yeni bir model yaradırıq. Yəni bu kodu əlavə etdikdən sonra "Blog" adlı bir model yaradılmış olacaqdır.

#? 4) " title = models.CharField(max_length=200) " - Burda neylədik? Bu kod, "Blog" modelinə "title" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.CharField" sinifi,Django-nun simvol sahəsi (character field) klasıdır və bu klasdan istifadə edərək bir simvol sahəsi yaradırıq. "max_length=200" parametri isə bu simvol sahəsininin maksimum uzunluğunu 200 simvol olaraq təyin edir. Yəni bu kodu əlavə etdikdən sonra Blog modelinə title adlı bir simvol sahəsi əlavə olunmuş olacaq və bu sahənin maksimum uzunluğu 200 simvol təşkil edəcəkdir.

#? 5) " image = models.ImageField(upload_to="blogs") " - Burda neylədik? Bu kod, "Blog" modelinə "image" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.ImageField" sinifi, Django-nun şəkil sahəsi (image field) klasıdır və bu klasdan istifadə edərək bir şəkil sahəsi yaradırıq. "upload_to="blogs"" parametri isə bu sahəyə yüklənən şəkillərin "blogs" adlı bir qovluğa yüklənməsini təmin edər. Yəni bu kodu əlavə etdikten sonra Blog modelinə image adlı bir şəkil sahəsi əlavə edilmiş olacaq və bu sahəyə yüklənən şəkiller "blogs" adlı bir qovluğa yüklənəcəkdir.

#? 6) " description = RichTextField () " - Burda neylədik? Bu kod, "Blog" modelinə "description" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "RichTextField" sinifi, CKEditor adlı HTML redaktorunu istifadə edərək zəngin mətn (rich text) sahəsi yaratmaq üçün istifadə olunur. Yəni bu kodu əlavə etdikdən sonra Blog modelinə description adlı bir zəngin mətn sahəsi əlavə edilmiş olacaq və bu sahədə CKEditor adlı HTML redaktorunu istifadə edərək zəngin mətnlər yarada biləcəksiniz.

#? 7) " is_active = models.BooleanField(default=False) " - Burda neylədik? Bu kod, "Blog" modelinə "is_active" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.BooleanField" sinifi, Django-nun boolean sahəsi (boolean field) klasıdır və bu klasdan istifadə edərək bir boolean sahəsi yaradırıq. "default=False" parametri isə bu boolean sahəsininin varsayılan (default) dəyərini "False" olaraq təyin edər. Yəni bu kodu əlavə etdikdən sonra Blog modeline "is_active" adlı bir boolean sahəsi əlavə etmiş olacaq və bu sahənin varsayılan dəyəri "False" olacaqdır.

#? 8) " is_home = models.BooleanField(default=False) " - Burda neylədik? Bu kod, "Blog" modelinə "is_home" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.BooleanField" sinifi, Django-nun boolean sahəsi (boolean field) klasıdır və bu klasdan istifadə edərək bir boolean sahəsi yaradırıq. "default=False" parametri isə bu boolean sahəsininin varsayılan (default) dəyərini "False" olaraq təyin edər. Yəni bu kodu əlavə etdikdən sonra Blog modeline "is_home" adlı bir boolean sahəsi əlavə etmiş olacaq və bu sahənin varsayılan dəyəri "False" olacaqdır.

#? 9) " slug = models.SlugField(null=False, blank=True, unique=True, db_index=True, editable=False) " - Burda neylədik? Bu kod, "Blog" modelinə "slug" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.SlugField" sinifi, Django-nun slug sahəsi (slug field) klasıdır və bu klasdan istifadə edərək bir slug sahəsi yaradırıq. "null=False" parametri isə bu sahənin boş (null) ola bilməyəcəyini təyin edir. "blank=True" parametri isə bu sahənin formda boş buraxıla biləcəyini təyin edər. "unique=True" parametri isə bu sahənin unikal (təkrarsız) olmalı olduğunu bildirir. "db_index=True" parametri isə bu sahənin verilənlər bazasında indekslənməli olduğunu göstərir. "editable=False" parametri isə bu sahənin admin panelinde redaktə edilə bilməyəcəyini göstərir. Yəni bu kodu əlavə etdikdən sonra Blog modelinə slug adlı bir slug sahəsi əlavə edilmiş olacaq və bu sahənin boş olamayacağı, formda boş buraxıla biləcəyi, unikal olması, verilənlər bazasında indekslənməsi və admin panelində redaktə ediləməyəcəyi təyin edilmiş olacaqdır.

#? 10) " def __str__(self): " - Burda neylədik? Bu kod, Django-nun model sinifində "__str__" adlı bir metod (method) təyin etmək üçün istifadə olunur. "__str__" metodu, bir modelin nümunəsinin (instance) string (mətn) olaraq necə görsənəcəyini təyin edir. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri string olaraq "self.name" sahəsini göstərəcəkdir. Bu o deməkdir ki, "Category" modelinin nümunələri string olaraq "name" sahəsini göstərəcəkdir.

#? 11) " return f"{self.title}" " - Burda neylədik? Bu kod, "__str__" metodunun geri dönüş (return) dəyərini təyin etmək üçün istifadə olunur. "f"{self.title}"" ifadəsi, Python-un f-string formatlama (formatting) sintaksisidir və bu sintaksis ilə "self.title" sahəsinin dəyərini string olaraq geri döndürür. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri string olarak "title" sahəsinin dəyərini göstərəcəkdir.

#? 12) " def save(self, *args, **kwargs): " - Burda neylədik? Bu kod, Django-nun model sinifində "save" adlı bir metod (method) təyin etmək üçün istifadə olunur. "save" metodu, bir modelin nümunəsinin verilənlər bazasına qeyd edilməsi (saved) prosesini idarə edir. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri qeyd edilmədən öncə bu "save" metodu çalışacaq və bu metod içində göstərilən əməliyyatlar icra ediləcəkdir.

#? 13) " self.slug = slugify(self.title) " - Burda neylədik? Bu kod, "save" metodunun içərisində "self.slug" sahəsinin dəyərini təyin etmək üçün istifadə olunur. "slugify(self.title)" ifadəsi, "self.title" sahəsinin dəyərini slug formatına çevirir və bu dəyəri "self.slug" sahəsinə təyin edər. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri (obyektləri) yaddaşa verilməzdən (qeyd edilməzdən) əvvəl slug sahəsi title sahəsinin slug formatına çevrilmiş dəyərini alacaqdır.

#? 14) " super().save(*args, **kwargs) " - Burda neylədik? Bu kod, "save" metodunun içərisində Django-nun model sinifinin orijinal (original) "save" metodunu çağırmaq (call) üçün istifadə olunur. super() ifadəsi Django-nun model sinfinin orijinal save metodunu əldə etməyə imkan verir və bu metodu çağıraraq modelin nümunəsinin (obyektinin) verilənlər bazasına qeyd edilməsini təmin edir. *args və kwargs ifadələri isə bu metodu çağırarkən ötürülən bütün arqumentləri (arguments) və açar sözü arqumentlərini (keyword arguments) orijinal save metoduna ötürməyə yarayır. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri (obyektləri) yaddaşa verilməzdən əvvəl slug sahəsi title sahəsinin slug formatına çevrilmiş dəyərini alacaq və daha sonra modelin nümunəsi verilənlər bazasına qeyd ediləcəkdir.

#! "models.py" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.   


#? 4) "_blog.html" adlı faylın içərisində aşağıdakı kodları yazırıq.

# {% load static %}

# <div class="card mb-3">
#     <div class="row">
#         <div class="col-md-3">
#             <img src="{{ blog.image.url }}" alt="{{ blog.title }}" class="img-fluid">
#         </div>
#         <div class="col-md-9">
#             <div class="card-body">
#                 <a href="{% url 'blog details' blog.slug %}">
#                 {{ blog.title }}
#                 </a>
#                 <p class="card-text">{{blog.description|striptags}}</p>
#             </div>
#         </div>
#     </div>
# </div>

#? 1) " {% load static %} " - Burda neylədik? Bu kod, Django-nun statik fayllarını (static files) idarə etmək üçün istifadə olunan "static" adlı bir template tag kitabxanasını yükləyir. Bu, şablonunuzda statik faylları (məsələn, CSS, JavaScript, şəkillər) istifadə etmək üçün lazım olan bir addımdır.

#? 2) " <div class="card mb-3"> " - Burda neylədik? Bu kod, HTML-də bir kart (card) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card mb-3"" hissəsi isə bu bölmənin "bootstrap"un "card" sinifinə və "mb-3" sinfinə aid olduğunu göstərir. card sinfi bir kart komponenti yaratmaq üçün istifadə olunur və daxilindəki elementləri xüsusi bir stil (üslub) ilə göstərir. "mb-3" sinfi isə bu blokun (bölmənin) alt hissəsinə 3 vahidlik boşluq (margin-bottom) əlavə edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə xüsusi stilə malik bir kart görünəcək və bu kartın altında 3 vahidlik boşluq buraxılacaqdır.

#? 3) " <div class="row"> " - Burda neylədik? Bu kod, HTML-də bir sıra (row) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="row"" hissəsi isə bu bölmənin "bootstrap"un "row" sinifinə aid olduğunu göstərir. "row" sinifi, içərisindəki sütunların (columns) düzgün hizalanmasını təmin edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki sütunlar düzgün hizalanmış olacaqdır.

#? 4) " <div class="col-md-3"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-3"" hissəsi isə bu bölmənin "bootstrap"un "col-md-3" sinifinə aid olduğunu göstərir. "col-md-3" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 3 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 3 sütun olacaq şəkildə hizalanacaqdır.

#? 5) " <img src="{{ blog.image.url }}" alt="{{ blog.title }}" class="img-fluid"> " - Burda neylədik? Bu kod, HTML-də bir şəkil (image) elementi yaratmaq üçün istifadə olunur. "img" teqi bir şəkil elementi yaratmaq üçün istifadə olunur. src atributu göstəriləcək şəklin URL-ni müəyyən edir və burada {{ blog.image.url }} ifadəsi Django-nun template (şablon) dilində "blog" obyektinin "image" sahəsinin (field) URL-ni ifadə edir. alt atributu şəkil yüklənmədikdə və ya əlçatan olmadıqda göstəriləcək alternativ mətni müəyyən edir və burada {{ blog.title }} ifadəsi "blog" obyektinin "title" sahəsini təmsil edir. class="img-fluid" hissəsi isə bu şəklin Bootstrap-ın "img-fluid" klasına aid olduğunu göstərir, bu da şəklin responsiv (həssas) olmasını təmin edir və ekran ölçüsünə görə avtomatik olaraq miqyaslanmasını (uyğunlaşmasını) təmin edir. 

#? 5) " </div> " - Burda neylədik? "class"ı "col-md-3" olan "div" elementini bağladıq.

#? 6) " <div class="col-md-9"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-9"" hissəsi isə bu bölmənin "bootstrap"un "col-md-9" sinifinə aid olduğunu göstərir. "col-md-9" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 9 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 9 sütun olacaq şəkildə hizalanacaqdır.

#? 7) " <div class="card-body"> " - Burda neylədik? Bu kod, HTML-də bir kartın (card) içərisindəki məzmunu (content) yerləşdirmək üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card-body"" hissəsi isə bu bölmənin "bootstrap"un "card-body" sinifinə aid olduğunu göstərir. "card-body" sinifi, bir kartın içərisindəki məzmunu xüsusi bir stil (üslub) ilə göstərir və kartın əsas hissəsini təşkil edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdəki bu bölmə kartın içərisindəki məzmunu xüsusi bir stil ilə göstərəcəkdir.

#? 8) " <a href="{% url 'blog details' blog.slug %}">{{ blog.title }}</a> " - Burda neylədik? Bu kod, HTML-də bir keçid (link) elementi yaratmaq üçün istifadə olunur. "a" teqi bir keçid elementi yaratmaq üçün istifadə edilir. href atributu, keçidin yönləndiriləcəyi URL-i təyin edir və burada {% url 'blog details' blog.slug %} ifadəsindən istifadə edilərək, Django-nun URL yönləndirmə sistemi vasitəsilə "blog details" adlı URL nümunəsinə (pattern) blog.slug arqumenti ötürülməklə yaradılan URL qeyd olunmuşdur. {{ blog.title }} isə bu keçidin görünən mətnini müəyyən edir və burada blog.title dəyişənindəki başlıq (title) göstərilir. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdə {{ blog.title }} dəyişənindəki başlığı göstərən bir keçid (link) olacaq və bu keçidə kliklədikdə {% url 'blog details' blog.slug %} ifadəsi ilə yaradılan URL-ə yönləndiriləcəksiniz. Bu URL "blog details" adlı URL nümunəsinə blog.slug parametri ilə ötürülən dəyərə əsasən formalaşacaq və bu da adətən bir bloqun ətraflı (detal) səhifəsinə yönləndirəcəkdir.

#? 9) " <p class="card-text">{{blog.description|striptags}}</p> " - Burda neylədik? Bu kod, HTML-də bir paragraf (paragraph) elementi yaratmaq üçün istifadə olunur. "<p>"" teqi bir paraqraf yaratmaq üçün istifadə edilir. "class="card-text""" hissəsi isə bu paraqrafın Bootstrap-ın "card-text" klasına aid olduğunu göstərir, bu da paraqrafa kart daxilindəki mətn üçün xüsusi bir stil tətbiq edir. "{{blog.description|striptags}}" hissəsi isə paraqrafın görünən mətnini təyin edir və burada "blog.description" dəyişənindəki təsvirin (açıqlamanın) HTML teqlərini təmizləyərək göstərilməsini təmin edən striptags filterindən istifadə olunmuşdur. Yəni, bu kodu əlavə etdikdən sonra veb səhifənizdə blog.description dəyişənindəki təsvirin HTML teqləri təmizlənərək göstərildiyi bir paraqraf olacaq və bu paraqraf card-text klasına aid olduğu üçün kart daxilindəki mətnə özəl bir stil tətbiq ediləcəkdir.

#? 10) " </div> " - Burda neylədik? "class"ı "card-body" olan "div" elementini bağladıq.

#? 11) " </div> " - Burda neylədik? "class"ı "col-md-9" olan "div" elementini bağladıq.

#? 12) " </div> " - Burda neylədik? "class"ı "row" olan "div" elementini bağladıq.

#? 13) " </div> " - Burda neylədik? "class"ı "card mb-3" olan "div" elementini bağladıq.

#! "_blog.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 5) "blog-details.html" adlı faylın içərisində aşağıdakı kodları yazırıq.

# {% block content %}

# <div class="container mt-3">
#     <div class="row">

#         <div class="col-12">

#         <div class="card mb-3">
#             <div class="row">
#                 <div class="col-md-3">
#                     <img src="{{ blog.image.url }}" class="img-fluid rounded-start" alt="{{ blog.title }}">
#                 </div>
#                 <div class="col-md-9">
#                     <div class="card-body">
#                         <h5 class="card-title">
#                             {{ blog.title }}
#                         </h5>
#                         <p class="card-text">{{blog.description|safe}}</p>
#                     </div>
#                 </div>
#             </div>
#         </div>
#         </div>
#     </div>
# </div>

# {% endblock %}

#? 1) " {% block content %} " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir blokun (block) başlanğıcını göstərir. "content" adlı bir blok yaratırıq. Bu blok, alt şablonlarda doldurulacaq və fərqli məzmunlar göstərəcəkdir. Yəni bu kodu əlavə etdikdən sonra "index.html" adlı şablonda "content" adlı bir blokun başlanğıcını göstərmiş oluruq.

#? 2) " <div class="container mt-3"> " - Burda neylədik? Bu kod, HTML-də bir konteyner (container) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="container mt-3"" hissəsi isə bu bölmənin "bootstrap"un "container" sinifinə ve "mt-3" sinifinə aid olduğunu göstərir. "container" sinifi, içərisindəki məzmunu mərkəzləşdirir və genişliyini müəyyən bir maksimuma qədər məhdudlaşdırır. "mt-3" sinifi isə bu bölmənin üstündə 3 vahid boşluq (margin-top) əlavə edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki məzmun mərkəzləşdirilmiş və genişliyi müəyyən bir maksimuma qədər məhdudlaşdırılmış olacaqdır və bu bölmənin üstündə 3 vahid boşluq olacaqdır.

#? 3) " <div class="row"> " - Burda neylədik? Bu kod, HTML-də bir sıra (row) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="row"" hissəsi isə bu bölmənin "bootstrap"un "row" sinifinə aid olduğunu göstərir. "row" sinifi, içərisindəki sütunların (columns) düzgün hizalanmasını təmin edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki sütunlar düzgün hizalanmış olacaqdır.

#? 4) " <div class="col-12"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmak üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. class="col-12" hissəsi isə bu bölmənin Bootstrap-ın "col-12" klasına (sınfına) aid olduğunu göstərir. "col-12" klası bu bölmənin genişliyinin 12 sütunlu grid (tor) sistemində bütün genişliyi əhatə edəcək şəkildə olduğunu bildirir. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə bütün genişliyi tutacaq şəkildə nizamlanmış (hizalanmış) olacaqdır.

#? 5) " <div class="card mb-3"> " - Burda neylədik? Bu kod, HTML-də bir kart (card) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card mb-3"" hissəsi isə bu bölmənin "bootstrap"un "card" sinifinə və "mb-3" sinfinə aid olduğunu göstərir. card sinfi bir kart komponenti yaratmaq üçün istifadə olunur və daxilindəki elementləri xüsusi bir stil (üslub) ilə göstərir. "mb-3" sinfi isə bu blokun (bölmənin) alt hissəsinə 3 vahidlik boşluq (margin-bottom) əlavə edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə xüsusi stilə malik bir kart görünəcək və bu kartın altında 3 vahidlik boşluq buraxılacaqdır.

#? 6) " <div class="row"> " - Burda neylədik? Bu kod, HTML-də bir sıra (row) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="row"" hissəsi isə bu bölmənin "bootstrap"un "row" sinifinə aid olduğunu göstərir. "row" sinifi, içərisindəki sütunların (columns) düzgün hizalanmasını təmin edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki sütunlar düzgün hizalanmış olacaqdır.

#? 7) " <div class="col-md-3"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-3"" hissəsi isə bu bölmənin "bootstrap"un "col-md-3" sinifinə aid olduğunu göstərir. "col-md-3" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 3 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 3 sütun olacaq şəkildə hizalanacaqdır.

#? 8) " <img src="{{ blog.image.url }}" class="img-fluid rounded-start" alt="{{ blog.title }}"> " - Burda neylədik? Bu kod, HTML-də bir şəkil (image) elementi yaratmaq üçün istifadə olunur. "img" teqi bir şəkil elementi yaratmaq üçün istifadə olunur. src atributu göstəriləcək şəklin URL-ni müəyyən edir və burada {{ blog.image.url }} ifadəsi Django-nun template (şablon) dilində "blog" obyektinin "image" sahəsinin (field) URL-ni ifadə edir. alt atributu şəkil yüklənmədikdə və ya əlçatan olmadıqda göstəriləcək alternatif mətni müəyyən edir və burada {{ blog.title }} ifadəsi "blog" obyektinin "title" sahəsini təmsil edir. class="img-fluid rounded-start" hissəsi isə bu şəklin Bootstrap-ın "img-fluid" klasına aid olduğunu göstərir, bu da şəklin responsiv (həssas) olmasını təmin edir və ekran ölçüsünə görə avtomatik olaraq miqyaslanmasını (uyğunlaşmasını) təmin edir. Ayrıca, "rounded-start" sinifi ise bu şəklin sol tərəfinin yuvarladılmış künclərə sahib olmasını təmin edər.

#? 9) " </div> " - Burda neylədik? "class"ı "col-md-3" olan "div" elementini bağladıq.

#? 10) " <div class="col-md-9"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-9"" hissəsi isə bu bölmənin "bootstrap"un "col-md-9" sinifinə aid olduğunu göstərir. "col-md-9" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 9 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 9 sütun olacaq şəkildə hizalanacaqdır.

#? 11) " <div class="card-body"> " - Burda neylədik? Bu kod, HTML-də bir kartın (card) içərisindəki məzmunu (content) yerləşdirmək üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card-body"" hissəsi isə bu bölmənin "bootstrap"un "card-body" sinifinə aid olduğunu göstərir. "card-body" sinifi, bir kartın içərisindəki məzmunu xüsusi bir stil (üslub) ilə göstərir və kartın əsas hissəsini təşkil edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdəki bu bölmə kartın içərisindəki məzmunu xüsusi bir stil ilə göstərəcəkdir.

#? 12) " <h5 class="card-title">{{ blog.title }}</h5> " - Burda neylədik? Bu kod, HTML-də bir başlıq (heading) elementi yaratmaq üçün istifadə olunur. <h5> teqi HTML-də bir başlıq səviyyəsini bildirir və burada card-title klasına sahib bir başlıq yaradılmışdır. {{ blog.title }} ifadəsi isə Django-nun şablon dilində (template language) bir dəyişəni təmsil edir və bu dəyişənin dəyəri blog.title olaraq qeyd olunmuşdur. Yəni, bu kodu əlavə etdikdən sonra veb səhifənizdə blog.title dəyişəninin dəyəri card-title klasına sahib bir başlıq kimi görüntülənəcəkdir.

#? 13) " <p class="card-text">{{blog.description|safe}}</p> " - Burda neylədik? Bu kod, HTML-də bir paragraf (paragraph) elementi yaratmaq üçün istifadə olunur. <p> teqi bir paraqraf yaratmaq üçün istifadə olunur. class="card-text" hissəsi isə bu paraqrafın Bootstrap-ın "card-text" klasına aid olduğunu göstərir, bu da paraqrafa kart daxilindəki mətn üçün özəl bir stil tətbiq edir. {{ blog.description|safe }} hissəsi isə paraqrafın görünən mətnini müəyyən edir və burada "blog.description" dəyişənindəki təsvirin (açıqlamanın) HTML teqlərini təhlükəsiz (safe) olaraq işarələyib göstərilməsini təmin edir. Yəni, bu kodu əlavə etdikdən sonra veb səhifənizdə blog.description dəyişənindəki təsvirin HTML teqləri təhlükəsiz olaraq işarələnmiş şəkildə göstərildiyi bir paraqraf olacaq və bu paraqraf "card-text" klasına aid olduğu üçün kart daxilindəki mətnə özəl bir stil tətbiq ediləcəkdir.

#? 14) " </div> " - Burda neylədik? "class"ı "card-body" olan "div" elementini bağladıq.

#? 15) " </div> " - Burda neylədik? "class"ı "col-md-9" olan "div" elementini bağladıq.

#? 16) " </div> " - Burda neylədik? "class"ı "row" olan "div" elementini bağladıq.

#? 17) " </div> " - Burda neylədik? "class"ı "card mb-3" olan "div" elementini bağladıq.

#? 18) " </div> " - Burda neylədik? "class"ı "col-9" olan "div" elementini bağladıq.

#? 19) " </div> " - Burda neylədik? "class"ı "row" olan "div" elementini bağladıq.

#? 20) " </div> " - Burda neylədik? "class"ı "container mt-3" olan "div" elementini bağladıq.

#? 21) " {% endblock %} " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir blokun (block) sonunu göstərir. "content" adlı blokun sonunu göstərmiş oluruq. Yəni bu kodu əlavə etdikdən sonra "index.html" adlı şablonda "content" adlı blokun sonunu göstərmiş oluruq.

#! "blog-details.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 6) Yeni bir "migration" yaradaq.

#^ 56) Bunu yazdıqdan sonra yeni bir miqrasiya (migration) faylı yaradacağıq. Onun üçün terminalda aşağıdakı əmri yazırıq:
#* python manage.py makemigrations
#^ Bu əmri işlətdikdə "Migrations for 'myapp\migrations\0007_alter_blog_description_alter_blog_image.py", "~ Alter field description on blog", "~ Alter field image on blog" kimi mesaj görsənəcəkdir. Bu mesaj, Django-nun "myapp" adlı tətbiq üçün yeni bir miqrasiya faylı yaratdığını və bu miqrasiya faylında "Blog" modelindeki "description" sahəsinin və "image" sahəsinin dəyişdirildiyini göstərir. Yəni bu əmri işlətdikdən sonra "myapp\migrations" qovluğunda "0007_alter_blog_description_alter_blog_image.py" adlı yeni bir miqrasiya faylı yaradılmış olacaqdır və bu fayl "Blog" modelindeki "description" sahəsinin və "image" sahəsinin dəyişdirildiyini göstərəcəkdir.

#^ 57) Daha sonra bu miqrasiyanı tətbiq etmək üçün aşağıdakı əmri yazırıq:
#* python manage.py migrate
#^ Bu əmri işlətdikdə "Applying myapp.0007_alter_blog_description_alter_blog_image... OK" kimi mesaj görsənəcəkdir. Bu mesaj, Django-nun "myapp" adlı tətbiq üçün "0007_alter_blog_description_alter_blog_image" adlı miqrasiyanı tətbiq etdiyini və bu prosesin uğurla tamamlandığını göstərir. Yəni bu əmri işlətdikdən sonra "myapp" adlı tətbiq üçün "0007_alter_blog_description_alter_blog_image" adlı miqrasiya tətbiq edilmiş olacaqdır və bu prosesin uğurla tamamlandığını göstərəcəkdir. 
#^ 58) Bunları yazdıqdan sonra "admin" panelinə daxil olaraq "ckeditor" adlı bir sahənin necə göründüyünü görək.
#* http://127.0.0.1:8000/admin/
#^ Belə yazdıqdan sonra "Enter" düyməsinə kliklədikdə, "admin" panelinə daxil olacayıq və burada biz "Blog" və "Category" modellərinin görsənəcəyini görəcəyik. Bu o deməkdir ki, biz uğurla "Blog" və "Category" modellərini admin panelinə əlavə etmişik və bu modelləri idarə edə biləcəyik.
#^ 59) Daxil olduqdan sonra "Jquery kursu", "Python kursu", "Tam Veb Proqramlaşdırma Kursu - Telimi" və "Javascript kursu" adlı 4 ədəd "blog"lardan hər hansı birinə kliklədikdə, "description" sahəsinin "ckeditor" adlı bir sahə olduğunu görəcəyik. Bu o deməkdir ki, biz uğurla "description" sahəsini "ckeditor" adlı bir sahə olaraq təyin etmişik və bu sahəni admin panelində istifadə edə biləcəyik. Yəni bu kodu əlavə etdikdən sonra admin panelində "Blog" modelinin "description" sahəsi CKEditor adlı bir HTML redaktoru olaraq görünəcək və bu redaktor ilə zəngin mətinlər yarada biləcəksiniz.
#^ 60) Daha sonra "https://quliyev-coding.onrender.com/HTML/about_lessons.html" bu linkdən "JAVASCRİPT NƏDİR?" adlı bölmənin içərisindəki mətni kopyalayaraq "JavaScript kursu"na keçid edib onun "description" sahəsinə yapışdıraq və "Save" düyməsinə kliklədikdə, "JavaScript kursu"nun "description" sahəsinin içərisindəki mətni zəngin mətn (rich text) formatında görəcəyik. Bu o deməkdir ki, biz uğurla "description" sahəsinə zəngin mətn formatında bir məzmun əlavə etmişik və bu məzmunu admin panelində görmüş olacayıq. Yəni bu kodu əlavə etdikdən sonra admin panelində "JavaScript kursu" "description" sahəsi CKEditor adlı bir HTML redaktoru olaraq görünəcək və bu redaktor ile zəngin mətinlər yarada biləcəksiniz.
#^ 61) Yoxlamaq üçün "http://127.0.0.1:8000/user/" ünvanına yaxud da "http://127.0.0.1:8000/user/blogs" ünvanına daxil olduqda "JavaScript kursu"nun "description" sahəsinin içərisindəki mətni zəngin mətn (rich text) formatında görəcəyik. Bu o deməkdir ki, biz uğurla "description" sahəsinə əlavə etdiyimiz zəngin mətn formatındaki məzmunu veb səhifəsində görmüş olacayıq. Yəni bu kodu əlavə etdikdən sonra veb səhifəsində "JavaScript kursu"nun "description" sahəsi CKEditor adlı bir HTML redaktoru olaraq görünəcək və bu redaktor ilə zəngin mətinlər yarada biləcəksiniz.


#* Belə yazdıqdan sonra "admin" panelinə daxil olaraq "Blog" modelinin "description" sahəsinin CKEditor adlı bir HTML redaktoru olaraq göründüyünü görəcəyik. Yəni biz "http://127.0.0.1:8000/user/" ünvanına yaxud da "http://127.0.0.1:8000/user/blogs" ünvanına daxil olduqda "JavaScript kursu"nun "description" sahəsinin içərisindəki mətni zəngin mətn (rich text) formatında görəcəyik. Həmçinin hər hansısa bir "card"ın üzərinə klik etdikdə açılan "blog details" səhifəsində artıq "Proqramlaşdırma", "Veb Proqramlaşdırma", "Mobil Proqramlaşdırma" adlı 3 bölmənin olmadığını görəcəyik. Çünki biz onu "blog-details.html" adlı faylın içərisindəki kodlardan silmişik. 









#! https://docs.djangoproject.com/en/6.0/ref/templates/builtins/ - Bu linkə daxil olaraq Django-nun şablon (template) dilində istifadə olunan daxili (built-in) template teqləri və filtrlər haqqında məlumat əldə edə bilərsiniz. Bu resurs, Django şablonlarında istifadə edə biləcəyiniz müxtəlif teqlər və filtrlər haqqında detaylı təsvirlər (açıqlamalar) və imkanlar təqdim edir. Bu sayədə Django şablonlarınızı (templates) daha effektiv və çevik bir şəkildə qura bilərsiniz.


# *******************************


#& 35) Dinamik Kateqoriya Menyusu.

#? 1) "_categories.html" adlı faylın içində aşağıdakı kodları yazırıq.

# <div class="list-group">
#     {% for category in categories %}
#     <a class="list-group-item list-group-item-action" href="{% url 'blogs_by_category' category.slug %}">{{category.name|title}}
#     </a>
#     {% endfor %}
# </div>

#? 1) " <div class="list-group"> " - Burda neylədik? Bu kod, HTML-də bir siyahı qrupu (list group) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="list-group"" hissəsi isə bu bölmənin "bootstrap"un "list-group" sinifinə aid olduğunu göstərir. "list-group" sinifi, bir siyahı qrubu yaratmaq üçün istifadə edilir və içindəki elementləri müəyyən bir stil (üslub) ilə göstərir. Yəni, bu kodu əlavə etdikdən sonra veb-səhifənizdə xüsusi bir stilə malik siyahı qrupu (list group) görünəcəkdir.

#? 2) " {% for category in categories %} " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir döngünün (loop) başlanğıcını göstərir. "for" teqi, "categories" adlı bir dəyişəndəki hər bir "category" üçün döngü qurur. Yəni bu kodu əlavə etdikdən sonra "categories" adlı bir dəyişəndəki hər bir "category" üçün aşağıdakı kod bloğu təkrarlanacaqdır.

#? 3) " <a class="list-group-item list-group-item-action" href="{% url 'blogs_by_category' category.slug %}">{{category.name|title}} " - Burda neylədik? Bu kod, HTML-də bir bağlantı (link) elementi yaratmaq üçün istifadə olunur. "a" elementi bir keçid (link) yaratmaq üçün istifadə olunur. class="list-group-item list-group-item-action" hissəsi isə bu keçidin Bootstrap-ın "list-group-item" və "list-group-item-action" klaslarına aid olduğunu göstərir. "list-group-item" klası bir siyahı elementi (list item) yaratmaq üçün istifadə olunur və xüsusi bir stil təmin edir. "list-group-item-action" klası isə bu elementin kliklənə bilən (clickable) olduğunu bildirir və kursor ilə üzərinə gəlindikdə (hover) vizual bir effekt yaradır.

#? 4) " <a class="list-group-item list-group-item-action" href="#">Mobil Proqramlaşdırma</a>" - Burda neylədik? Bu kod, HTML-də bir bağlantı (link) elementi yaratmaq üçün istifadə olunur. "a" elementi, bir bağlantı yaratmaq üçün istifadə edilir. "class="list-group-item list-group-item-action"" hissəsi isə bu bağlantının "bootstrap"un "list-group-item" sinfinə və "list-group-item-action" sinfinə aid olduğunu göstərir. "list-group-item" sinfi siyahı elementi (list item) yaratmaq üçün istifadə olunur və xüsusi bir stil (üslub) təmin edir. "list-group-item-action" sinfi isə bu elementin kliklənə bilən (clickable) olduğunu bildirir və kursorla üzərinə gəldikdə (hover) vizual bir efekt yaradır. "href="#"" hissəsi isə bu keçidin (linkin) hara yönləndiriləcəyini təyin edir; burada "#"" işarəsinin istifadə edilməsi keçidin eyni səhifədə qalmasını təmin edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə xüsusi stilə malik və kliklənə bilən bir keçid görünəcəkdir.

#? 5) " {% endfor %} " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir döngünün (loop) sonunu göstərir. "for" teqi ilə başlayan döngünün sonunu göstərir və bu, "categories" adlı bir dəyişəndəki hər bir "category" üçün təkrarlanan kod bloğunun bitdiyini bildirir. Yəni bu kodu əlavə etdikdən sonra "categories" adlı bir dəyişəndəki hər bir "category" üçün təkrarlanan kod bloğunun sonunu göstərmiş oluruq.

#? 6) " </div> " - Burda neylədik? "class"ı "list-group" olan "div" elementini bağladıq.

#! "_categories.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 2) "views.py" adlı faylın içərisində aşağıdakı kodları yazırıq.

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

#? 1) " from django.http.response import HttpResponse " - Burda neylədik? Bu kod, Django-nun "HTTP" cavablarını (HTTP responses) idarə etmək üçün istifadə olunan "HttpResponse" sinifini import edir. "HttpResponse" sinifi, bir "HTTP" cavabı yaratmaq və göndərmək üçün istifadə olunur. Bu sinifi import edərək, Django tətbiqinizdə "HTTP" cavabları yaratmaq və göndərmək üçün bu sinifi istifadə edə bilərsiniz. Yəni, bu kodu əlavə etdikdən sonra Django tətbiqinizdə "HTTP" cavabları yaratmaq və göndərmək üçün "HttpResponse" sinifini istifadə edə biləcəksiniz.

#? 2) " from django.shortcuts import render " - Burda neylədik? Bu kod, Django-nun şablonları (templates) "render" etmək üçün istifadə olunan "render" funksiyasını import edir. "render" funksiyası, bir "HTTP" cavabı yaratmaq və göndərmək üçün istifadə olunur və çox vaxt bir şablonu (template) "render" etmək üçün istifadə edilir. Bu funksiyanı import edərək, Django tətbiqinizdə şablonları "render" etmək və "HTTP" cavabları (responses) yaratmaq üçün ondan istifadə edə bilərsiniz. Yəni, bu kodu əlavə etdikdən sonra Django tətbiqinizdə şablonları "render" etmək və "HTTP" cavabları formalaşdırmaq üçün "render" funksiyasından istifadə edə biləcəksiniz.

#? 3) " from myapp.models import Blog " - Burda neylədik? Bu kod, "myapp" adlı Django tətbiqinizin "models.py" adlı faylında yaradılmış olan "Blog" modelini import edir. "Blog" modeli, Django-nun "models" sistemində yaradılmış bir sinifdir və bu sinif, verilənlər bazasında bir cədvəl (table) kimi təmsil olunur. Bu modeli import edərək, Django tətbiqinizdə "Blog" modelini istifadə edə bilərsiniz. Yəni, bu kodu əlavə etdikdən sonra Django tətbiqinizdə "Blog" modelini istifadə edərək verilənlər bazasından məlumatları əldə edə və ya yeni məlumatlar əlavə edə biləcəksiniz.

#? 4) " from myapp.models import Category " - Burda neylədik? Bu kod, "myapp" adlı Django tətbiqinizin "models.py" adlı faylında yaradılmış olan "Category" modelini import edir. "Category" modeli, Django-nun "models" sistemində yaradılmış bir sinifdir və bu sinif, verilənlər bazasında bir cədvəl (table) kimi təmsil olunur. Bu modeli import edərək, Django tətbiqinizdə "Category" modelini istifadə edə bilərsiniz. Yəni, bu kodu əlavə etdikdən sonra Django tətbiqinizdə "Category" modelini istifadə edərək verilənlər bazasından məlumatları əldə edə və ya yeni məlumatlar əlavə edə biləcəksiniz.

#? 5) " def index(request): " - Burda neylədik? Bu kod, Python dilində bir funksiya (function) tanımlar. Bu funksiya, Django tətbiqinizdə bir görünüm (view) funksiyası olaraq istifadə ediləcəkdir. "def" açar sözü, bir funksiyanı təyin etmək (yaratmaq) üçün istifadə olunur. index isə bu funksiyanın adıdır və çox vaxt ana səhifə və ya başlanğıc səhifəsi üçün istifadə edilir. (request) hissəsi isə bu funksiyanın bir parametr qəbul etdiyini göstərir və bu parametr Django-nun HTTP sorğusunu (request) təmsil edir. Yəni, bu kodu əlavə etdikdən sonra index adlı bir funksiya təyin olunmuş olacaq və bu funksiya Django tətbiqinizdə bir view (görünüş) funksiyası kimi istifadə ediləcəkdir.

#? 6) " context = {"blogs": Blog.objects.filter(is_active=True, is_home=True), " - Burda neylədik? Bu kod, Python dilində bir dəyişən (variable) olan "context" adlı bir lüğət (dictionary) yaradır. Bu lüğət, "blogs" adlı bir açar (key) və ona aid olan bir dəyər (value) ehtiva edir. Bu dəyər, "Blog" modelinin "objects" menecerindən istifadə edilərək əldə edilmiş bir queryset-dir. "filter(is_active=True, is_home=True)" metodu, "Blog" modelindəki qeydləri filtreləyir və yalnız "is_active" sahəsi True olan və "is_home" sahəsi True olan qeydləri qaytarır. Yəni, bu kodu əlavə etdikdən sonra "context" adlı bir dəyişən yaranacaq və bu dəyişən içərisində "blogs" adlı açara aid olan dəyər, "Blog" modelindəki yalnız aktiv olan və ana səhifədə göstəriləcək qeydləri saxlayan bir queryset olacaqdır.

#? 7) " "categories": Category.objects.all() } " - Burda neylədik? Bu kod, Python dilində bir lüğət (dictionary) olan "context" adlı bir dəyişənin içərisində "categories" adlı bir açar (key) və ona aid olan bir dəyər (value) ehtiva edir. Bu dəyər, "Category" modelindeki bütün qeydləri əldə etmək üçün istifadə olunan "objects.all()" metodunun nəticəsidir. "Category.objects.all()" kodu, "Category" modelindeki bütün qeydləri seçer ve bu qeydləri ehtiva edən bir queryset döndürür. Yəni, bu kodu əlavə etdikdən sonra "context" adlı bir dəyişən yaranacaq və bu dəyişən içərisində "categories" adlı açara aid olan dəyər, "Category" modelindeki bütün qeydləri ehtiva edən bir queryset olacaqdır.

#? 8) " return render(request, "templates_myapp/index.html", context) " - Burda neylədik? Bu kod, Django-nun "render" funksiyasını istifadə edərək bir HTTP cavabı (response) yaratır və göndərir. "render" funksiyası üç parametr qəbul edir: request - Bu parametr, Django-nun HTTP sorğusunu (request) təmsil edir. "templates_myapp/index.html" - Bu parametr, "render" ediləcək şablonun (template) yolunu göstərir. Bu nümunədə, "templates_myapp" adlı bir qovluğun içərisindəki "index.html" adlı bir şablon "render" ediləcəkdir. context - Bu parametr, "render" ediləcək şablona göndəriləcək məlumatları ehtiva edən bir lüğətdir (dictionary). Bu nümunədə, "context" adlı bir dəyişən içərisində "index" məlumatlarını saxlayan bir lüğət var və bu lüğət "render" ediləcək şablona göndəriləcəkdir. Yəni, bu kodu əlavə etdikdən sonra "index" funksiyası çağırıldığında, "templates_myapp/index.html" adlı şablon "render" ediləcək və bu şablona "context" adlı lüğətdəki "index" məlumatları göndəriləcəkdir. Nəticə olaraq, istifadəçiyə bu məlumatlarla doldurulmuş bir veb səhifəsi göstəriləcəkdir.

#? 9) " def blogs(request): " - Burda neylədik? Bu kod, Python dilində bir funksiya (function) tanımlar. Bu funksiya, Django tətbiqinizdə bir görünüm (view) funksiyası olaraq istifadə ediləcəkdir. "def" açar sözü, bir funksiyanı təyin etmək (yaratmaq) üçün istifadə olunur. blogs isə bu funksiyanın adıdır və çox vaxt ana səhifə və ya başlanğıc səhifəsi üçün istifadə edilir. (request) hissəsi isə bu funksiyanın bir parametr qəbul etdiyini göstərir və bu parametr Django-nun HTTP sorğusunu (request) təmsil edir. Yəni, bu kodu əlavə etdikdən sonra blogs adlı bir funksiya təyin olunmuş olacaq və bu funksiya Django tətbiqinizdə bir view (görünüş) funksiyası kimi istifadə ediləcəkdir.

#? 10) " context = {"blogs": Blog.objects.filter(is_active=True), " - Burda neylədik? Bu kod, Python dilində bir dəyişən (variable) olan "context" adlı bir lüğət (dictionary) yaradır. Bu lüğət, "blogs" adlı bir açar (key) və ona aid olan bir dəyər (value) ehtiva edir. Bu dəyər, "Blog" modelinin "objects" menecerindən istifadə edilərək əldə edilmiş bir queryset-dir. "filter(is_active=True)" metodu, "Blog" modelindəki qeydləri filtreləyir və yalnız "is_active" sahəsi True olan qeydləri qaytarır. Yəni, bu kodu əlavə etdikdən sonra "context" adlı bir dəyişən yaranacaq və bu dəyişən içərisində "blogs" adlı açara aid olan dəyər, "Blog" modelindəki yalnız aktiv olan qeydləri saxlayan bir queryset olacaqdır.

#? 11) " "categories": Category.objects.all() } " - Burda neylədik? Bu kod, Python dilində bir lüğət (dictionary) olan "context" adlı bir dəyişənin içərisində "categories" adlı bir açar (key) və ona aid olan bir dəyər (value) ehtiva edir. Bu dəyər, "Category" modelindeki bütün qeydləri əldə etmək üçün istifadə olunan "objects.all()" metodunun nəticəsidir. "Category.objects.all()" kodu, "Category" modelindeki bütün qeydləri seçer ve bu qeydləri ehtiva edən bir queryset döndürür. Yəni, bu kodu əlavə etdikdən sonra "context" adlı bir dəyişən yaranacaq və bu dəyişən içərisində "categories" adlı açara aid olan dəyər, "Category" modelindeki bütün qeydləri ehtiva edən bir queryset olacaqdır.    
    
#? 12) " return render(request, "templates_myapp/blog.html", context) " - Burda neylədik? Bu kod, Django-nun "render" funksiyasını istifadə edərək bir HTTP cavabı (response) yaratır və göndərir. "render" funksiyası üç parametr qəbul edir: request - Bu parametr, Django-nun HTTP sorğusunu (request) təmsil edir. "templates_myapp/blog.html" - Bu parametr, "render" ediləcək şablonun (template) yolunu göstərir. Bu nümunədə, "templates_myapp" adlı bir qovluğun içərisindəki "blog.html" adlı bir şablon "render" ediləcəkdir. context - Bu parametr, "render" ediləcək şablona göndəriləcək məlumatları ehtiva edən bir lüğətdir (dictionary). Bu nümunədə, "context" adlı bir dəyişən içərisində "blog" məlumatlarını saxlayan bir lüğət var və bu lüğət "render" ediləcək şablona göndəriləcəkdir. Yəni, bu kodu əlavə etdikdən sonra "blog" funksiyası çağırıldığında, "templates_myapp/blog.html" adlı şablon "render" ediləcək və bu şablona "context" adlı lüğətdəki "blog" məlumatları göndəriləcəkdir. Nəticə olaraq, istifadəçiyə bu məlumatlarla doldurulmuş bir veb səhifəsi göstəriləcəkdir.

#? 13) " def blog_details(request, slug): " - Burda neylədik? Bu kod, Python dilində bir funksiya (function) tanımlar. Bu funksiya, Django tətbiqinizdə bir görünüm (view) funksiyası olaraq istifadə ediləcəkdir. "def" açar sözü, bir funksiyanı təyin etmək (yaratmaq) üçün istifadə olunur. blog_details isə bu funksiyanın adıdır və çox vaxt bir blogun detalları səhifəsi üçün istifadə edilir. (request, slug) hissəsi isə bu funksiyanın iki parametr qəbul etdiyini göstərir: request - Bu parametr, Django-nun HTTP sorğusunu (request) təmsil edir. slug - Bu parametr, URL-də bir slug dəyərinin olacağını göstərir ve bu slug dəyəri "views.blog_details" görünüşüne "slug" adlı bir arqument olaraq ötürüləcəkdir. Yəni, bu kodu əlavə etdikdən sonra blog_details adlı bir funksiya təyin olunmuş olacaq və bu funksiya Django tətbiqinizdə bir view (görünüş) funksiyası kimi istifadə ediləcəkdir.

#? 14) " blog = Blog.objects.get(slug=slug) " - Burda neylədik? Bu kod, "Blog" modelinin "objects" menecerindən istifadə edilərək bir blogu əldə etmək üçün istifadə olunur. "get(slug=slug)" metodu, "Blog" modelindəki qeydləri süzgəcdən keçirir və "slug" sahəsi "slug" adlı arqumentə bərabər olan qeydi qaytarır. Bu o deməkdir ki, bu kodu əlavə etdikdən sonra "blog" adlı bir dəyişən yaranacaq və bu dəyişən içərisində "Blog" modelindəki "slug" sahəsi "slug" adlı arqumentə bərabər olan bir blogun məlumatları saxlanacaqdır. Yəni, bu kodu əlavə etdikdən sonra "blog_details" funksiyası çağırıldığında, URL-dəki slug dəyərinə uyğun olan bir blogun məlumatları "blog" adlı bir dəyişəndə saxlanacaqdır.

#? 15) " return render(request, "templates_myapp/blog-details.html", { "blog": blog })" - Burda neylədik? Bu kod, Django-nun "render" funksiyasını istifadə edərək bir HTTP cavabı (response) yaratır və göndərir. "render" funksiyası üç parametr qəbul edir: request - Bu parametr, Django-nun HTTP sorğusunu (request) təmsil edir. "templates_myapp/blog-details.html" - Bu parametr, "render" ediləcək şablonun (template) yolunu göstərir. Bu nümunədə, "templates_myapp" adlı bir qovluğun içərisindəki "blog-details.html" adlı bir şablon "render" ediləcəkdir. { "blog": blog } - Bu parametr, "render" ediləcək şablona göndəriləcək məlumatları ehtiva edən bir lüğətdir (dictionary). Bu nümunədə, bir lüğət yaradılır və bu lüğətdə "blog" adlı açara aid olan dəyər, əvvəlki kodda əldə edilmiş olan "blog" adlı dəyişəndir. Yəni, bu kodu əlavə etdikdən sonra "blog_details" funksiyası çağırıldığında, "templates_myapp/blog-details.html" adlı şablon "render" ediləcək və bu şablona { "blog": blog } adlı lüğətdəki məlumatlar göndəriləcəkdir. Nəticə olaraq, istifadəçiyə bu məlumatlarla doldurulmuş bir veb səhifəsi göstəriləcəkdir.

#? 16) " def blogs_by_category(request, slug): " - Burda neylədik? Bu kod, Python dilində bir funksiya (function) tanımlar. Bu funksiya, Django tətbiqinizdə bir görünüm (view) funksiyası olaraq istifadə ediləcəkdir. "def" açar sözü, bir funksiyanı təyin etmək (yaratmaq) üçün istifadə olunur. blogs_by_category isə bu funksiyanın adıdır ve çox vaxt bir kateqoriyaya aid blogların siyahısını göstərmək üçün istifadə edilir. (request, slug) hissəsi isə bu funksiyanın iki parametr qəbul etdiyini göstərir: request - Bu parametr, Django-nun HTTP sorğusunu (request) təmsil edir. slug - Bu parametr, URL-də bir slug dəyərinin olacağını göstərir ve bu slug dəyəri "views.blogs_by_category" görünüşüne "slug" adlı bir arqument olaraq ötürüləcəkdir. Yəni, bu kodu əlavə etdikdən sonra blogs_by_category adlı bir funksiya təyin olunmuş olacaq və bu funksiya Django tətbiqinizdə bir view (görünüş) funksiyası kimi istifadə ediləcəkdir.

#? 17) " pass " - Burda neylədik? Bu kod, Python dilində bir yer tutucu (placeholder) olaraq istifadə olunur. "pass" açar sözü, bir kod bloğunun boş olduğunu göstərir ve bu bloğun daha sonra doldurulacağını bildirir. Bu o deməkdir ki, bu kodu əlavə etdikdən sonra "blogs_by_category" funksiyası təyin olunmuş olacaq, lakin bu funksiya hələlik heç bir əməliyyat (operation) yerinə yetirməyəcəkdir. Yəni, bu kodu əlavə etdikdən sonra "blogs_by_category" funksiyası çağırıldığında, heç bir əməliyyat yerinə yetirilməyəcək və bu funksiya boş bir şəkildə qalacaqdır.

#! "views.py" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 3) "myapp" qovluğunun içində olan "urls.py" adlı faylın içərisində aşağıdakı kodları yazırıq.

# from django.urls import path

# from . import views

# # http://127.0.0.1:8000/blogs => blogs

# urlpatterns = [
#     path('', views.index, name='home'),
#     path('index', views.index, name='home'),
#     path('blogs', views.blogs, name='blogs'),
#     path('category/<slug:slug>', views.blogs_by_category, name='blogs_by_category'), 
#     path('blogs/<slug:slug>', views.blog_details, name='blog details'),
# ]

#? 1) " from django.urls import path " - Burda neylədik? "path" adlı bir funksiyanı "django.urls" modulundan idxal etdik. Bu funksiya, URL-ləri müəyyən etmək və onlara uyğun görünüşləri (views) təyin etmək üçün istifadə olunur. "path" funksiyası, URL nümunələrini və onlara uyğun görünüşləri təyin etmək üçün istifadə olunur. Bu, Django proyektinizin URL-lərini idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir.

#? 2) " from . import views " - Burda neylədik? "views" adlı bir modulu cari qovluqdan (yəni "myapp" adlı tətbiqin içərisindən) idxal etdik. Bu modul, URL-lərə uyğun görünüşləri (views) təyin etmək üçün istifadə olunur. "views" modulu, Django proyektinizin görünüşlərini (views) ehtiva edir və bu görünüşlər, URL-lərə uyğun olaraq istifadəçilərə göstəriləcək səhifələri təyin edir. Bu, Django proyektinizin URL-lərini idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir.

#? 3) " urlpatterns = [path('', views.index, name='home')," - Burda neylədik? "urlpatterns" adlı bir siyahı (list) yaratdıq və bu siyahıya "path" funksiyasını istifadə edərək bir URL nümunəsi əlavə etdik. Bu nümunə, boş URL-i (yəni "http://127.0.0.1:8000/" URL-i) üçün "views.index" adlı bir görünüşü təyin edir və bu görünüşə "home" adını verir. Bu, Django proyektinizin URL-lərini idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. Bu nümunə, istifadəçilərin "http://127.0.0.1:8000/" URL-ə daxil olduqda "views.index" adlı görünüşün göstəriləcəyini təyin edir. "name='home'" hissəsi isə bu URL nümunəsinə "home" adını verir, bu da URL-ləri daha asan idarə etməyə və onlara istinad etməyə kömək edir.

#? 4) " path('index', views.index, name='home')," - Burda neylədik? "path" funksiyasını istifadə edərək bir URL nümunəsi əlavə etdik. Bu nümunə, "index" URL-i (yəni "http://127.0.0.1:8000/index" URL-i) üçün "views.index" adlı bir görünüşü təyin edir və bu görünüşə "home" adını verir. Bu, Django proyektinizin URL-lərini idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. Bu nümunə, istifadəçilərin "http://127.0.0.1:8000/index" URL-ə daxil olduqda "views.index" adlı görünüşün göstəriləcəyini təyin edir. "name='home'" hissəsi isə bu URL nümunəsinə "home" adını verir, bu da URL-ləri daha asan idarə etməyə və onlara istinad etməyə kömək edir.

#? 5) " path('blogs', views.blogs, name='blogs'), " - Burda neylədik? "path" funksiyasını istifadə edərək bir URL nümunəsi əlavə etdik. Bu nümunə, "blogs" URL-i (yəni "http://127.0.0.1:8000/blogs") üçün "views.blogs" adlı bir görünüşü təyin edir və bu görünüşə "blogs" adını verir. Bu, Django proyektinizin URL-lərini idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. Bu nümunə, istifadəçilərin "http://127.0.0.1:8000/blogs" URL-ə daxil olduqda "views.blogs" adlı görünüşün göstəriləcəyini təyin edir. "name='blogs'" hissəsi isə bu URL nümunəsinə "blogs" adını verir, bu da URL-ləri daha asan idarə etməyə və onlara istinad etməyə kömək edir.

#? 6) " path('category/<slug:slug>', views.blogs_by_category, name='blogs_by_category'), " - Burda neylədik? "path" funksiyasını istifadə edərək bir URL nümunəsi əlavə etdik. Bu nümunə, "category/<slug:slug>" URL-i (yəni "http://127.0.0.1:8000/category/1", "http://127.0.0.1:8000/category/5" və s.) üçün "views.blogs_by_category" adlı bir görünüşü təyin edir və bu görünüşə "blogs_by_category" adını verir. "<slug:slug>" hissəsi, URL-də bir slug dəyərinin olacağını göstərir ve bu slug dəyəri "views.blogs_by_category" görünüşune "slug" adlı bir arqument olaraq ötürüləcəkdir. Bu, Django proyektinizin URL-lərini idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. Bu nümunə, istifadəçilərin ""http://127.0.0.1:8000/category/1", "http://127.0.0.1:8000/category/5" və s. URL-lərinə daxil olduqda "views.blogs_by_category" adlı görünüşün göstəriləcəyini təyin edir. "name='blogs_by_category'" hissəsi isə bu URL nümunəsinə "blogs_by_category" adını verir, bu da URL-ləri daha asan idarə etməyə və onlara istinad etməyə kömək edir. 

#? 7) " path('blogs/<slug:slug>', views.blog_details, name='blog details'), " - Burda neylədik? "path" funksiyasını istifadə edərək bir URL nümunəsi əlavə etdik. Bu nümunə, "blogs/<slug:slug>" URL-i (yəni "http://127.0.0.1:8000/blogs/1", "http://127.0.0.1:8000/blogs/5" və s.) üçün "views.blog_details" adlı bir görünüşü təyin edir və bu görünüşə "blog details" adını verir. "<slug:slug>" hissəsi, URL-də bir slug dəyərinin olacağını göstərir ve bu slug dəyəri "views.blog_details" görünüşüne "slug" adlı bir arqument olaraq ötürüləcəkdir. Bu, Django proyektinizin URL-lərini idarə etməyə kömək edir və istifadəçilərin istədikləri səhifələrə yönləndirilməsini təmin edir. Bu nümunə, istifadəçilərin "http://127.0.0.1:8000/blogs/1", "http://127.0.0.1:8000/blogs/5" və s.) URL-lərinə daxil olduqda "views.blog_details" adlı görünüşün göstəriləcəyini təyin edir. "name='blog details'" hissəsi isə bu URL nümunəsinə "blog details" adını verir, bu da URL-ləri daha asan idarə etməyə və onlara istinad etməyə kömək edir. Bu nümunə, istifadəçilərin "http://127.0.0.1:8000/blogs/1", "http://127.0.0.1:8000/blogs/5" və s.) URL-lərinə daxil olduqda "views.blog_details" adlı görünüşün göstəriləcəyini təmin edir və bu görünüşə slug adlı bir arqument olaraq slug dəyərinin ötürülməsini təmin edir.

#! "urls.py" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#* Bu dərsimizdə isə biz "dinamik kateqoriya menyusu"nu necə yaradacağımızı öyrəndik. Yəni, biz "blog" səhifəsində sol tərəfdə bütün kateqoriyaların siyahısını görəcəyik və bu kateqoriyaların hər birində sözlərin baş hərfləri böyük olacaqdır. Yəni "Proqramlaşdırma", "Veb Proqramlaşdırma", "Mobil Proqramlaşdırma" kimi. Hal-hazırda bu kateqoriyaların üzərinə kliklədikdə heç bir əməliyyat yerinə yetirilməyəcəkdir. Yəni "HttpResponse" hələki işləməyəcək. Onu da gələn dərslərimizdə öyrənəcəyik.









#! https://docs.djangoproject.com/en/6.0/ref/templates/builtins/#title - Bu linkə daxil olaraq Django-nun şablon (template) dilində istifadə olunan "title" adlı bir filtr haqqında məlumat əldə edə bilərsiniz. "title" filtri, bir mətnin hər bir sözünün baş hərfini böyük edir. Bu, Django şablonlarında (templates) istifadə edilən bir filtrdir və mətnin görünüşünü dəyişdirmək üçün istifadə olunur. Bu sayədə, Django şablonlarınızda mətnləri daha estetik bir şəkildə göstərmək üçün "title" filtrindən istifadə edə bilərsiniz.


# *******************************


#& 36) Many To One Münasibət Tipi.

#? 1) "models.py" adlı faylın içində aşağıdakı kodları yazırıq.

# from django.utils.text import slugify

# from ckeditor.fields import RichTextField     

# class Category(models.Model):
#     name = models.CharField(max_length=150)
    
#     slug = models.SlugField(null=False, blank=True, unique=True, db_index=True, editable=False)
    
#     def save(self, *args, **kwargs):
#         self.slug = slugify(self.name)
#         super().save(*args, **kwargs)
        
    
#     def __str__(self):
#      return self.name   
 
# class Blog(models.Model):
#     title = models.CharField(max_length=200)
#     image = models.ImageField(upload_to="blogs")
#     description = RichTextField ()
#     is_active = models.BooleanField(default=False)
#     is_home = models.BooleanField(default=False)
#     slug = models.SlugField(null=False, blank=True, unique=True, db_index=True, editable=False) 
#     category = models.ForeignKey(Category, default=1, on_delete=models.CASCADE) # "ForeignKey" sahəsi əlavə etdik. 
    
#     def __str__(self):
#         return f"{self.title}"
    
#     def save(self, *args, **kwargs):
#         self.slug = slugify(self.title)
#         super().save(*args, **kwargs)   


#? 1) " from django.utils.text import slugify " - Burda neylədik? Bu kod, Django-nun "utils.text" modulundan "slugify" funksiyasını daxil etmək üçün istifadə olunur. "slugify" funksiyası, verilən bir mətnin slug formatına çevrilməsini təmin edir. Yəni bu kodu əlavə etdikdən sonra "slugify" funksiyasını istifadə edə biləcəyik və bu funksiya ilə mətnləri slug formatına çevirə biləcəyik.

#? 2) " from ckeditor.fields import RichTextField " - Burda neylədik? Bu kod, "ckeditor.fields" modulundan "RichTextField" adlı bir sahə (field) növünü daxil etmək üçün istifadə olunur. "RichTextField", CKEditor adlı HTML redaktorunu istifadə edərək zəngin mətn (rich text) sahəsi yaratmaq üçün istifadə olunur. Yəni bu kodu əlavə etdikdən sonra "RichTextField" adlı bir sahə növünü istifadə edə biləcəyik və bu sahə növü ilə zəngin mətn sahələri yarada biləcəyik.

#? 3) " class Category(models.Model): " - Burda neylədik? Bu kod, Django-nun model (model) sinifini istifadə edərək bir "Category" adlı model yaratmaq üçün istifadə olunur. "models.Model" sinifi, Django-nun model sinifidir və bu sinifi miras alaraq yeni bir model yaradırıq. Yəni bu kodu əlavə etdikdən sonra "Category" adlı bir model yaradılmış olacaqdır.

#? 4) " name = models.CharField(max_length=150) " - Burda neylədik? Bu kod, "Category" modelinə "name" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.CharField" sinifi, Django-nun simvol sahəsi (character field) klasıdır və bu klasdan istifadə edərək bir simvol sahəsi yaradırıq. "max_length=150" parametri isə bu simvol sahəsininin maksimum uzunluğunu 150 simvol olaraq təyin edir. Yəni bu kodu əlavə etdikdən sonra Category modeline name adlı bir simvol sahəsi əlavə olunmuş olacaq və bu sahənin maksimum uzunluğu 150 simvol təşkil edəcəkdir.

#? 5) " slug = models.SlugField(null=False, blank=True, unique=True, db_index=True, editable=False) " - Burda neylədik? Bu kod, "Category" modelinə "slug" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.SlugField" sinifi, Django-nun slug sahəsi (slug field) klasıdır və bu klasdan istifadə edərək bir slug sahəsi yaradırıq. "null=False" parametri isə bu sahənin boş (null) olamayacağını təyin edir. "blank=True" parametri isə bu sahənin formda boş buraxıla biləcəyini təyin edər. "unique=True" parametri isə bu sahənin unikal (təkrarsız) olmalı olduğunu bildirir. "db_index=True" parametri isə bu sahənin verilənlər bazasında indekslənməli olduğunu göstərir. "editable=False" parametri isə bu sahənin admin panelinde redaktə edilə bilməyəcəyini göstərir. Yəni bu kodu əlavə etdikdən sonra Category modeline slug adlı bir slug sahəsi əlavə edilmiş olacaq və bu sahənin boş olamayacağı, formda boş buraxıla biləcəyi, unikal olması, verilənler bazasında indekslənməsi və admin panelində redaktə ediləməyəcəyi təyin edilmiş olacaqdır.

#? 6) " def save(self, *args, **kwargs): " - Burda neylədik? Bu kod, Django-nun model sinifində "save" adlı bir metod (method) təyin etmək üçün istifadə olunur. "save" metodu, bir modelin nümunəsinin (instance) verilənlər bazasına qeyd edilməsi (saved) prosesini idarə edir. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri (obyektləri) yaddaşa verilmədən öncə bu "save" metodu çalışacaq və bu metod içində göstərilən əməliyyatlar icra ediləcəkdir.

#? 7) " self.slug = slugify(self.name) " - Burda neylədik? Bu kod, "save" metodunun içərisində "self.slug" sahəsinin dəyərini təyin etmək üçün istifadə olunur. "slugify(self.name)" ifadəsi, "self.name" sahəsinin dəyərini slug formatına çevirir və bu dəyəri "self.slug" sahəsinə təyin edər. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri (obyektləri) yaddaşa verilməzdən (qeyd edilməzdən) əvvəl slug sahəsi name sahəsinin slug formatına çevrilmiş dəyərini alacaqdır.

#? 8) " super().save(*args, **kwargs) " - Burda neylədik? Bu kod, "save" metodunun içərisində Django-nun model sinifinin orijinal (original) "save" metodunu çağırmaq (call) üçün istifadə olunur. super() ifadəsi Django-nun model sinfinin orijinal save metodunu əldə etməyə imkan verir və bu metodu çağıraraq modelin nümunəsinin (obyektinin) verilənlər bazasına qeyd edilmesini təmin edir. "*args" və "kwargs" ifadələri isə bu metodu çağırarkən ötürülən bütün arqumentleri (arguments) və açar sözü arqumentlerini (keyword arguments) orijinal save metoduna ötürməyə yarayır. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri (obyektleri) yaddaşa verilməzdən əvvəl slug sahəsi name sahəsinin slug formatına çevrilmiş dəyərini alacaq və daha sonra modelin nümunesi verilənler bazasına qeyd ediləcəkdir.

#? 9) " def __str__(self): " - Burda neylədik? Bu kod, Django-nun model sinifində "__str__" adlı bir metod (method) təyin etmək üçün istifadə olunur. "__str__" metodu, bir modelin nümunəsinin (instance) string (mətn) olaraq necə görsənəcəyini təyin edir. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri string olaraq "self.name" sahəsini göstərəcəkdir. Bu o deməkdir ki, "Category" modelinin nümunələri string olaraq "name" sahəsini göstərəcəkdir. 

#? 10) " return self.name " - Burda neylədik? Bu kod, "__str__" metodunun geri dönüş (return) dəyərini təyin etmək üçün istifadə olunur. "self.name" ifadəsi, "name" sahəsinin dəyərini geri döndürür. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri string olaraq "name" sahəsinin dəyərini göstərəcəkdir. 

#? 11) " class Blog(models.Model): " - Burda neylədik? Bu kod, Django-nun model (model) sinifini istifadə edərək bir "Blog" adlı model yaratmaq üçün istifadə olunur. "models.Model" sinifi, Django-nun model sinifidir və bu sinifi miras alaraq yeni bir model yaradırıq. Yəni bu kodu əlavə etdikdən sonra "Blog" adlı bir model yaradılmış olacaqdır.

#? 12) " title = models.CharField(max_length=200) " - Burda neylədik? Bu kod, "Blog" modelinə "title" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.CharField" sinifi,Django-nun simvol sahəsi (character field) klasıdır və bu klasdan istifadə edərək bir simvol sahəsi yaradırıq. "max_length=200" parametri isə bu simvol sahəsininin maksimum uzunluğunu 200 simvol olaraq təyin edir. Yəni bu kodu əlavə etdikdən sonra Blog modelinə title adlı bir simvol sahəsi əlavə olunmuş olacaq və bu sahənin maksimum uzunluğu 200 simvol təşkil edəcəkdir.

#? 13) " image = models.ImageField(upload_to="blogs") " - Burda neylədik? Bu kod, "Blog" modelinə "image" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.ImageField" sinifi, Django-nun şəkil sahəsi (image field) klasıdır və bu klasdan istifadə edərək bir şəkil sahəsi yaradırıq. "upload_to="blogs"" parametri isə bu sahəyə yüklənən şəkillərin "blogs" adlı bir qovluğa yüklənməsini təmin edər. Yəni bu kodu əlavə etdikten sonra Blog modelinə image adlı bir şəkil sahəsi əlavə edilmiş olacaq və bu sahəyə yüklənən şəkiller "blogs" adlı bir qovluğa yüklənəcəkdir.

#? 14) " description = RichTextField () " - Burda neylədik? Bu kod, "Blog" modelinə "description" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "RichTextField" sinifi, CKEditor adlı HTML redaktorunu istifadə edərək zəngin mətn (rich text) sahəsi yaratmaq üçün istifadə olunur. Yəni bu kodu əlavə etdikdən sonra Blog modelinə description adlı bir zəngin mətn sahəsi əlavə edilmiş olacaq və bu sahədə CKEditor adlı HTML redaktorunu istifadə edərək zəngin mətnlər yarada biləcəksiniz.

#? 15) " is_active = models.BooleanField(default=False) " - Burda neylədik? Bu kod, "Blog" modelinə "is_active" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.BooleanField" sinifi, Django-nun boolean sahəsi (boolean field) klasıdır və bu klasdan istifadə edərək bir boolean sahəsi yaradırıq. "default=False" parametri isə bu boolean sahəsininin varsayılan (default) dəyərini "False" olaraq təyin edər. Yəni bu kodu əlavə etdikdən sonra Blog modeline "is_active" adlı bir boolean sahəsi əlavə etmiş olacaq və bu sahənin varsayılan dəyəri "False" olacaqdır.

#? 16) " is_home = models.BooleanField(default=False) " - Burda neylədik? Bu kod, "Blog" modelinə "is_home" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.BooleanField" sinifi, Django-nun boolean sahəsi (boolean field) klasıdır və bu klasdan istifadə edərək bir boolean sahəsi yaradırıq. "default=False" parametri isə bu boolean sahəsininin varsayılan (default) dəyərini "False" olaraq təyin edər. Yəni bu kodu əlavə etdikdən sonra Blog modeline "is_home" adlı bir boolean sahəsi əlavə etmiş olacaq və bu sahənin varsayılan dəyəri "False" olacaqdır.

#? 17) " slug = models.SlugField(null=False, blank=True, unique=True, db_index=True, editable=False) " - Burda neylədik? Bu kod, "Blog" modelinə "slug" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.SlugField" sinifi, Django-nun slug sahəsi (slug field) klasıdır və bu klasdan istifadə edərək bir slug sahəsi yaradırıq. "null=False" parametri isə bu sahənin boş (null) ola bilməyəcəyini təyin edir. "blank=True" parametri isə bu sahənin formda boş buraxıla biləcəyini təyin edər. "unique=True" parametri isə bu sahənin unikal (təkrarsız) olmalı olduğunu bildirir. "db_index=True" parametri isə bu sahənin verilənlər bazasında indekslənməli olduğunu göstərir. "editable=False" parametri isə bu sahənin admin panelinde redaktə edilə bilməyəcəyini göstərir. Yəni bu kodu əlavə etdikdən sonra Blog modelinə slug adlı bir slug sahəsi əlavə edilmiş olacaq və bu sahənin boş olamayacağı, formda boş buraxıla biləcəyi, unikal olması, verilənlər bazasında indekslənməsi və admin panelində redaktə ediləməyəcəyi təyin edilmiş olacaqdır.

#? 18) " category = models.ForeignKey(Category, default=1, on_delete=models.CASCADE) " - Burda neylədik? Bu kod, "Blog" modelinə "category" adlı bir sahə (field) əlavə etmək üçün istifadə olunur. "models.ForeignKey" sinifi, Django-nun xarici açar sahəsi (foreign key field) klasıdır və bu klasdan istifadə edərək bir xarici açar sahəsi yaradırıq. "Category" parametri isə bu xarici açar sahəsinin "Category" modelinə istinad etdiyini göstərir. "default=1" parametri isə bu sahənin ilkin (varsayılan) dəyərini 1 olaraq təyin edir. "on_delete=models.CASCADE" parametri isə bu sahənin bağlı olduğu "Category" modelindəki bir qeydin silinməsi zamanı, həmin qeydə bağlı olan "Blog" qeydlərinin də silinməsini təmin edir. Yəni bu kodu əlavə etdikdən sonra Blog modelinə category adlı bir xarici açar (foreign key) sahəsi əlavə edilmiş olacaq və bu sahə Category modelinə istinad edəcəkdir. Həmçinin, bu sahənin ilkin dəyəri 1 olacaq və Category modelindəki bir qeyd silindiyi halda, həmin qeydə bağlı olan Blog qeydləri də silinəcəkdir.

#? 19) " def __str__(self): " - Burda neylədik? Bu kod, Django-nun model sinifində "__str__" adlı bir metod (method) təyin etmək üçün istifadə olunur. "__str__" metodu, bir modelin nümunəsinin (instance) string (mətn) olaraq necə görsənəcəyini təyin edir. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri string olaraq "self.name" sahəsini göstərəcəkdir. Bu o deməkdir ki, "Category" modelinin nümunələri string olaraq "name" sahəsini göstərəcəkdir.

#? 20) " return f"{self.title}" " - Burda neylədik? Bu kod, "__str__" metodunun geri dönüş (return) dəyərini təyin etmək üçün istifadə olunur. "f"{self.title}"" ifadəsi, Python-un f-string formatlama (formatting) sintaksisidir və bu sintaksis ilə "self.title" sahəsinin dəyərini string olaraq geri döndürür. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri string olarak "title" sahəsinin dəyərini göstərəcəkdir.

#? 21) " def save(self, *args, **kwargs): " - Burda neylədik? Bu kod, Django-nun model sinifində "save" adlı bir metod (method) təyin etmək üçün istifadə olunur. "save" metodu, bir modelin nümunəsinin verilənlər bazasına qeyd edilməsi (saved) prosesini idarə edir. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri qeyd edilmədən öncə bu "save" metodu çalışacaq və bu metod içində göstərilən əməliyyatlar icra ediləcəkdir.

#? 22) " self.slug = slugify(self.title) " - Burda neylədik? Bu kod, "save" metodunun içərisində "self.slug" sahəsinin dəyərini təyin etmək üçün istifadə olunur. "slugify(self.title)" ifadəsi, "self.title" sahəsinin dəyərini slug formatına çevirir və bu dəyəri "self.slug" sahəsinə təyin edər. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri (obyektləri) yaddaşa verilməzdən (qeyd edilməzdən) əvvəl slug sahəsi title sahəsinin slug formatına çevrilmiş dəyərini alacaqdır.

#? 23) " super().save(*args, **kwargs) " - Burda neylədik? Bu kod, "save" metodunun içərisində Django-nun model sinifinin orijinal (original) "save" metodunu çağırmaq (call) üçün istifadə olunur. super() ifadəsi Django-nun model sinfinin orijinal save metodunu əldə etməyə imkan verir və bu metodu çağıraraq modelin nümunəsinin (obyektinin) verilənlər bazasına qeyd edilməsini təmin edir. *args və kwargs ifadələri isə bu metodu çağırarkən ötürülən bütün arqumentləri (arguments) və açar sözü arqumentlərini (keyword arguments) orijinal save metoduna ötürməyə yarayır. Yəni bu kodu əlavə etdikdən sonra "Category" modelinin nümunələri (obyektləri) yaddaşa verilməzdən əvvəl slug sahəsi title sahəsinin slug formatına çevrilmiş dəyərini alacaq və daha sonra modelin nümunəsi verilənlər bazasına qeyd ediləcəkdir.

#! "models.py" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 2) Əgər "myapp_category"də "id"lər yalnışdırsa "DB Browser (SQLite)" proqramında onları düzəldək.

#^ 62) Daha sonra "DB Browser (SQLite)" proqramını açırıq.
#^ 63) "DB Browser (SQLite)" proqramında "Open Database" düyməsinə klikləyirik.
#^ 64) Açılan pəncərədə "myproject" adlı qovluğun içərisində "db.sqlite3" adlı bir fayl var. O faylı seçirik və "Open" düyməsinə klikləyirik.
#^ 65) "myapp_category" cədvəlində üzərinə gəlib sağ kliklədikdə "Browse Data" seçimini seçirik və bu cədvəldə "id", "name" və "slug" adlı sütunlar görsənəcəkdir. "id" sütunun altında 1-ci sütunun "id"sinə "1" yazırıq. Bu o deməkdir ki, "myapp_category" cədvəlindəki 1-ci qeydin (record) "id" dəyərini 1 olaraq təyin edirik. Daha sonra 2-ci qeydin "id" dəyərini 2 olaraq təyin edirik, 3-cü qeydin "id" dəyərini 3 olaraq təyin edirik.


#? 3) Yeni bir "migration" yaradaq.

#^ 66) Bunu yazdıqdan sonra yeni bir miqrasiya (migration) faylı yaradacağıq. Onun üçün terminalda aşağıdakı əmri yazırıq:
#* python manage.py makemigrations
#^ Bu əmri işlətdikdə "Migrations for 'myapp\migrations\0008_blog_category.py", "+ Add field category to blog" kimi mesaj görsənəcəkdir. Bu mesaj, Django-nun "myapp" adlı tətbiq üçün yeni bir miqrasiya faylı yaratdığını və bu miqrasiya faylında "Blog" modelinə "category" adlı bir sahə əlavə edildiyini göstərir. Yəni bu əmri işlətdikdən sonra "myapp\migrations\0008_blog_category.py" adlı yeni bir miqrasiya faylı yaradılacaq və bu faylda "Blog" modelinə "category" adlı bir sahə əlavə ediləcəkdir.
#^ 67) Daha sonra bu miqrasiyanı tətbiq etmək üçün aşağıdakı əmri yazırıq:
#* python manage.py migrate
#^ Bu əmri işlətdikdə "Applying myapp.0008_blog_category... OK" kimi mesaj görsənəcəkdir. Bu mesaj, Django-nun "myapp" adlı tətbiq üçün "Applying myapp.0008_blog_category... OK" adlı miqrasiyanı tətbiq etdiyini və bu prosesin uğurla tamamlandığını göstərir. Yəni bu əmri işlətdikdən sonra "myapp" adlı tətbiq üçün "Applying myapp.0008_blog_category... OK" adlı miqrasiya tətbiq edilmiş olacaqdır və bu prosesin uğurla tamamlandığını göstərəcəkdir. 


#? 4) Etdiklərimizə "DB Browser (SQLite)" proqramında baxaq.

#^ 68) Bunları yazdıqdan sonra "DB Browser (SQLite)" proqramını açırıq. Açıqdırsa əgər, ona geri dönürük və hər ehtimal "refesh" düyməsinə klikləyirik ki dəyişiklər qeyd olunmayıbsa qeyd olunsunlar.
#^ 69) "DB Browser (SQLite)" proqramında "Open Database" düyməsinə klikləyirik.
#^ 70) Açılan pəncərədə "myproject" adlı qovluğun içərisində "db.sqlite3" adlı bir fayl var. O faylı seçirik və "Open" düyməsinə klikləyirik.
#^ 71) "myapp_blog" cədvəlində üzərinə gəlib sağ kliklədikdə "Browse Data" seçimini seçirik və bu cədvəldə "id", "title", "image", "description", "is_active", "is_home", "slug", "image" və "category_id" kimi sütunların olduğunu görürük. "category_id" sütunun altında "NULL" yox  "1", "1", "1", "1" kimi dəyərlərin olduğunu görürük. Bu o deməkdir ki, "myapp_blog" cədvəlindəki qeydlərin (records) "category_id" sahəsinin dəyəri "NULL" deyil, "1" olaraq təyin edilmişdir. Yəni, "myapp_blog" cədvəlindəki qeydlərin "category_id" sahəsi düzgün bir şəkildə doldurulmuşdur və bu sahənin dəyəri "NULL" deyil, "1" olaraq təyin edilmişdir.


#? 5) Admin panelinə daxil olaraq "kurs"ları qruplaşdıraq.

#^ 72) Bunları yazdıqdan sonra "admin" panelinə daxil olaq. Bunun üçün terminalda aşağıdakı əmri yazırıq:
#* http://127.0.0.1:8000/admin/
#^ Belə yazdıqdan sonra "Enter" düyməsinə kliklədikdə, "admin" panelinə daxil olacayıq və burada biz "Blog" və "Category" modellərinin görsənəcəyini görəcəyik. 
#^ 73) "Blog" modelinin üzərinə kliklədikdə, "Jquery Kursu", "JavaScript Kursu", "Python Kursu", "Tam Veb Proqramlaşdırma Kursu - Telimi" kimi qeydlərin olduğunu bilirik.
#^ 74) İndi isə ilk qeydimiz olan "Jquery Kursu"nun üzərinə kliklədikdə, "Category" sahəsində "Proqramlaşdırma", "Veb Proqramlaşdırma", "Mobil Proqramlaşdırma" kimi kateqoriyaların olduğunu görürük. Bu o deməkdir ki, "Blog" modelinin "category" sahəsi düzgün bir şəkildə doldurulmuşdur və bu sahədə "Proqramlaşdırma", "Veb Proqramlaşdırma", "Mobil Proqramlaşdırma" kimi kateqoriyalar görsənir. Yəni, "Blog" modelinin "category" sahəsi düzgün bir şəkildə doldurulmuşdur və bu sahədə "Proqramlaşdırma", "Veb Proqramlaşdırma", "Mobil Proqramlaşdırma" kimi kateqoriyalar görsənir. "Jquery Kursu"nun "Category" sahəsində "Proqramlaşdırma" kateqoriyasının seçilmiş olduğunu görürük və onu dəyişmirik. Yəni "Jquery Kursu"nun "Category"si elə "Proqramlaşdırma" olaraq qalır. Daha sonra "Save" düyməsinə klikləyirik və bu qeydi yaddaşa veririk. Yəni "Jquery Kursu"nun "Category" sahəsində "Proqramlaşdırma" kateqoriyasının seçilmiş olduğunu görürük və onu dəyişmirik. Daha sonra "Save" düyməsinə klikləyirik və bu qeydi yaddaşa veririk.
#^ 75) Daha sonra ikinci qeyd olan "JavaScript Kursu"nun üzərinə kliklədikdə, "Category" sahəsində "Proqramlaşdırma", "Veb Proqramlaşdırma", "Mobil Proqramlaşdırma" kimi kateqoriyaların olduğunu görürük. Bu o deməkdir ki, "Blog" modelinin "category" sahəsi düzgün bir şəkildə doldurulmuşdur və bu sahədə "Proqramlaşdırma", "Veb Proqramlaşdırma", "Mobil Proqramlaşdırma" kimi kateqoriyalar görsənir. Yəni, "Blog" modelinin "category" sahəsi düzgün bir şəkildə doldurulmuşdur və bu sahədə "Proqramlaşdırma", "Veb Proqramlaşdırma", "Mobil Proqramlaşdırma" kimi kateqoriyalar görsənir. "JavaScript Kursu"nun "Category" sahəsində "Proqramlaşdırma" kateqoriasının seçilmiş olduğunu görürük və o sahəyə klik edirik açılan siyahı üzərindən "Veb Proqramlaşdırma" kateqoriasını seçirik. Yəni "JavaScript Kursu"nun "Category" sahəsində "Proqramlaşdırma" kateqoriasının seçilmiş olduğunu görürük və o sahəyə klik edirik açılan siyahı üzərindən "Veb Proqramlaşdırma" kateqoriasını seçirik. Daha sonra "Save" düyməsinə klikləyirik və bu qeydi yaddaşa veririk. Yəni "JavaScript Kursu"nun "Category" sahəsində "Proqramlaşdırma" kateqoriasının seçilmiş olduğunu görürük və o sahəyə klik edirik açılan siyahı üzərindən "Veb Proqramlaşdırma" kateqoriasını seçirik. Daha sonra "Save" düyməsinə klikləyirik və bu qeydi yaddaşa veririk.
#^ 76) Daha sonra üçüncü qeyd olan "Python Kursu"nun üzərinə kliklədikdə, "Category" sahəsində "Proqramlaşdırma", "Veb Proqramlaşdırma", "Mobil Proqramlaşdırma" kimi kateqoriyaların olduğunu görürük. Bu o deməkdir ki, "Blog" modelinin "category" sahəsi düzgün bir şəkildə doldurulmuşdur və bu sahədə "Proqramlaşdırma", "Veb Proqramlaşdırma", "Mobil Proqramlaşdırma" kimi kateqoriyalar görsənir. Yəni, "Blog" modelinin "category" sahəsi düzgün bir şəkildə doldurulmuşdur və bu sahədə "Proqramlaşdırma", "Veb Proqramlaşdırma", "Mobil Proqramlaşdırma" kimi kateqoriyalar görsənir. "Python Kursu"nun "Category" sahəsində "Proqramlaşdırma" kateqoriasının seçilmiş olduğunu görürük və o sahəyə klik edirik açılan siyahı üzərindən "Mobil Proqramlaşdırma" kateqoriasını seçirik. Yəni "Python Kursu"nun "Category" sahəsində "Proqramlaşdırma" kateqoriasının seçilmiş olduğunu görürük və o sahəyə klik edirik açılan siyahı üzərindən "Mobil Proqramlaşdırma" kateqoriasını seçirik. Daha sonra "Save" düyməsinə klikləyirik və bu qeydi yaddaşa veririk. Yəni "Python Kursu"nun "Category" sahəsində "Proqramlaşdırma" kateqoriasının seçilmiş olduğunu görürük və o sahəyə klik edirik açılan siyahı üzərindən "Mobil Proqramlaşdırma" kateqoriasını seçirik. Daha sonra "Save" düyməsinə klikləyirik və bu qeydi yaddaşa veririk.
#^ 77) Son olaraq "Tam Veb Proqramlaşdırma Kursu - Telimi" adlı qeydin üzərinə kliklədikdə, "Category" sahəsində "Proqramlaşdırma", "Veb Proqramlaşdırma", "Mobil Proqramlaşdırma" kimi kateqoriyaların olduğunu görürük. Bu o deməkdir ki, "Blog" modelinin "category" sahəsi düzgün bir şəkildə doldurulmuşdur və bu sahədə "Proqramlaşdırma", "Veb Proqramlaşdırma", "Mobil Proqramlaşdırma" kimi kateqoriyalar görsənir. Yəni, "Blog" modelinin "category" sahəsi düzgün bir şəkildə doldurulmuşdur və bu sahədə "Proqramlaşdırma", "Veb Proqramlaşdırma", "Mobil Proqramlaşdırma" kimi kateqoriyalar görsənir. "Tam Veb Proqramlaşdırma Kursu - Telimi" adlı qeydin "Category" sahəsində "Proqramlaşdırma" kateqoriasının seçilmiş olduğunu görürük və o sahəyə klik edirik açılan siyahı üzərindən "Veb Proqramlaşdırma" kateqoriasını seçirik. Yəni "Tam Veb Proqramlaşdırma Kursu - Telimi" adlı qeydin "Category" sahəsində "Proqramlaşdırma" kateqoriasının seçilmiş olduğunu görürük və o sahəyə klik edirik açılan siyahı üzərindən "Veb Proqramlaşdırma" kateqoriasını seçirik. Daha sonra "Save" düyməsinə klikləyirik və bu qeydi yaddaşa veririk. Yəni "Tam Veb Proqramlaşdırma Kursu - Telimi" adlı qeydin "Category" sahəsində "Proqramlaşdırma" kateqoriasının seçilmiş olduğunu görürük və o sahəyə klik edirik açılan siyahı üzərindən "Veb Proqramlaşdırma" kateqoriasını seçirik. Daha sonra "Save" düyməsinə klikləyirik və bu qeydi yaddaşa veririk.


#? 6) Daha sonra yenidən "DB Browser (SQLite)" proqramında etdiklərimizə baxaq.

#^ 78) Bunları yazdıqdan sonra "DB Browser (SQLite)" proqramını açırıq. Açıqdırsa əgər, ona geri dönürük və hər ehtimal "refesh" düyməsinə klikləyirik ki dəyişiklər qeyd olunmayıbsa qeyd olunsunlar.
#^ 79) "DB Browser (SQLite)" proqramında "Open Database" düyməsinə klikləyirik.
#^ 80) Açılan pəncərədə "myproject" adlı qovluğun içərisində "db.sqlite3" adlı bir fayl var. O faylı seçirik və "Open" düyməsinə klikləyirik.
#^ 81) "myapp_blog" cədvəlində üzərinə gəlib sağ kliklədikdə "Browse Data" seçimini seçirik və bu cədvəldə "id", "title", "image", "description", "is_active", "is_home", "slug", "image" və "category_id" kimi sütunların olduğunu görürük. "category_id" sütunun altında bu dəfə  "1", "1", "1", "1" kimi yox "2", "3", "2", "1" kimi dəyərlərin olduğunu görürük. Bu o deməkdir ki, "myapp_blog" cədvəlindəki qeydlərin (records) "category_id" sahəsinin dəyəri "1" deyil, "2", "3", "2", "1" kimi təyin edilmişdir. Yəni, "myapp_blog" cədvəlindəki qeydlərin "category_id" sahəsi düzgün bir şəkildə doldurulmuşdur və bu sahənin dəyəri "1" deyil, "2", "3", "2", "1" kimi təyin edilmişdir. Bu rəqəmlər bizim yuxarıda seçdiyimiz kateqoriyaların "id" dəyərləridir. Yəni birinci sütunda olan "Tam Veb Proqramlaşdırma Kursu - Telimi" adlı qeydin "category_id" sahəsinin dəyəri "2" olaraq təyin edilmişdir. Burda ki "2" rəqəmi yuxarıda "admin paneli"ndə etdiyimiz "Tam Veb Proqramlaşdırma Kursu - Telimi"nin "categoriya"sını açılan siyahıda 2-ci seçim olan "Veb Proqramlaşdırma" seçdiyimizə görədir. "Python kursu"nun "category_id" sahəsinin dəyəri "3" olaraq təyin edilmişdir. Burda ki "3" rəqəmi yuxarıda "admin paneli"ndə etdiyimiz "Python Kursu"nun "categoriya"sını açılan siyahıda 3-cü seçim olan "Mobil Proqramlaşdırma" seçdiyimizə görədir. "JavaScript Kursu"nun "category_id" sahəsinin dəyəri "2" olaraq təyin edilmişdir. Burda ki "2" rəqəmi yuxarıda "admin paneli"ndə etdiyimiz "JavaScript Kursu"nun "categoriya"sını açılan siyahıda 2-ci seçim olan "Veb Proqramlaşdırma" seçdiyimizə görədir. "Jquery Kursu"nun "category_id" sahəsinin dəyəri "1" olaraq təyin edilmişdir. Burda ki "1" rəqəmi yuxarıda "admin paneli"ndə etdiyimiz "Jquery Kursu"nun "categoriya"sını açılan siyahıda 1-ci seçim olan "Proqramlaşdırma" seçdiyimizə görədir.


#* Bu dərsimizdə isə biz "Many To One Münasibət Tipi"ni öyrəndik. Yəni bu dərsimizdə biz "Blog" modelinin "Category" modelinə "Many To One" münasibət tipi ilə bağlı olduğunu gördük. Bu o deməkdir ki, bir "Category" modelinin bir çox "Blog" modeli ilə əlaqəsi ola bilər, amma bir "Blog" modeli yalnız bir "Category" modeli ilə əlaqəli ola bilər. "Blog" modelinin "Category" modelinə "Many To One" münasibət tipi ilə bağlı olduğunu gördük. Həmçinin burda biz "kurs"ları qruplaşdırdıq. Yəni "Blog" modelinin "Category" modelinə "Many To One" münasibət tipi ilə bağlı olduğunu gördük və bu münasibət tipini istifadə edərək "kurs"ları qruplaşdırdıq.


# *******************************


#& 37) Kateqoriyaya Görə Blog Filtrləmə.

#? 1) "admin.py" adlı faylın içində aşağıdakı kodları yazırıq.

# from .models import Blog, Category

# class BlogAdmin(admin.ModelAdmin):
#     list_display = ("title", "is_active", "is_home", "slug")
#     list_editable = ("is_active", "is_home",) 
#     search_fields = ("title", "description",)
#     readonly_fields = ("slug",)
#     list_filter = ("category", "is_active", "is_home",)

# admin.site.register(Blog, BlogAdmin)

# admin.site.register(Category)

#? 1) " from .models import Blog, Category " - Burda neylədik? Bu kod, Django-nun şablon (template) dilində bir modelin (model) içərisindəki "Blog" və "Category" adlı modelləri cari fayla daxil etmək üçün istifadə olunur. "from .models" ifadəsi, cari faylın yerləşdiyi qovluğun içərisindəki "models.py" adlı fayldan məlumatları daxil etmək üçün istifadə olunur. "import Blog, Category" hissəsi isə "models.py" adlı faylda təyin edilmiş "Blog" və "Category" adlı modelləri cari fayla daxil edir. Yəni bu kodu əlavə etdikdən sonra "admin.py" adlı faylda "Blog" və "Category" adlı modelləri istifadə edə biləcəyik.

#? 2) " class BlogAdmin(admin.ModelAdmin): " - Burda neylədik? Bu kod, Django-nun admin panelində "Blog" modelini özəlləşdirmək üçün bir sinif (class) yaratmaq üçün istifadə olunur. "class BlogAdmin(admin.ModelAdmin):" ifadəsi, "BlogAdmin" adlı bir sinif yaradır və bu sinif "admin.ModelAdmin" sinifindən miras alır. Bu o deməkdir ki, "BlogAdmin" sinifi "admin.ModelAdmin" sinifinin bütün xüsusiyyətlərini və metodlarını əldə edir və biz bu sinifi istifadə edərək "Blog" modelini admin panelində özəlləşdirə bilərik. Yəni bu kodu əlavə etdikdən sonra "BlogAdmin" adlı bir sinif yaradılmış olacaqdır və bu sinifi istifadə edərək "Blog" modelini admin panelində özəlləşdirə biləcəyik.

#? 3) " list_display = ("title", "is_active", "is_home", "slug") " - Burda neylədik? Bu kod, Django-nun admin panelində "Blog" modelindəki qeydlərin siyahısında (list) hansı sahələrin görsənəcəyini təyin etmək üçün istifadə olunur. "list_display" atributu, admin panelinde siyahıda (list) hansı sahələrin görsənəcəyini təyin edir. Burada "title", "is_active", "is_home" və "slug" sahələri qeyd olunmuşdur, yəni admin panelində "Blog" modelindəki qeydlərin siyahısında bu sahələr görsənəcəkdir. Yəni bu kodu əlavə etdikdən sonra admin panelinde "Blog" modelindəki qeydlərin siyahısında "title", "is_active", "is_home" və "slug" sahələri görsənəcəkdir.

#? 4) " list_editable = ("is_active", "is_home",) " - Burda neylədik? Bu kod, Django-nun admin panelində "Blog" modelindəki qeydlərin hansı sahələrinin redaktə edilə biləcəyini təyin etmək üçün istifadə olunur. "list_editable" atributu, admin panelinde siyahıda (list) hansı sahələrin redaktə edilə bilən (dəyişdirilə bilən) olduğunu təyin edir. Burada is_active və is_home sahələri qeyd olunmuşdur, yəni admin panelində "Blog" modelindəki qeydlərin siyahısında bu sahələr birbaşa redaktə edilə biləcəkdir. Yəni bu kodu əlavə etdikdən sonra admin panelində "Blog" modelindəki qeydlərin siyahısında is_active və is_home sahələri birbaşa dəyişdirilə bilən olacaqdır.

#? 5) " search_fields = ("title", "description",) " - Burda neylədik? Bu kod, Django-nun admin panelində "Blog" modelindəki qeydlərin hansı sahələrinə görə axtarış edilə biləcəyini təyin etmək üçün istifadə olunur. "search_fields" atributu, admin panelində siyahıda (list) hansı sahələrə görə axtarış edilə biləcəyini təyin edir. Burada title və description sahələri qeyd olunmuşdur, yəni admin panelində "Blog" modelindəki qeydlərin siyahısında bu sahələrə görə axtarış etmək mümkün olacaqdır. Yəni bu kodu əlavə etdikdən sonra admin panelində "Blog" modelindəki qeydlərin siyahısında title və description sahələrinə görə axtarış edilə biləcəkdir.

#? 6) " readonly_fields = ("slug",) " - Burda neylədik? Bu kod, Django-nun admin panelində "Blog" modelindəki slug sahəsinin redaktə edilə bilən (dəyişdirilə bilən) olmadığını təyin etmək üçün istifadə olunur. readonly_fields atributu admin panelində hansı sahələrin yalnız oxuna bilən (read-only) olduğunu təyin edir. Burada slug sahəsi qeyd olunmuşdur, yəni admin panelində "Blog" modelindəki slug sahəsi redaktə edilə bilməyəcək və sadəcə oxunaqlı olacaqdır. Yəni bu kodu əlavə etdikdən sonra admin panelində "Blog" modelindəki slug sahəsi redaktə edilə bilməyəcək və sadəcə yalnız oxunabilən olacaqdır.

#? 7) " list_filter = ("category", "is_active", "is_home",) " - Burda neylədik? Bu kod, Django-nun admin panelində "Blog" modelindəki qeydlərin hansı sahələrə görə süzülə biləcəyini təyin etmək üçün istifadə olunur. "list_filter" atributu, admin panelinde siyahıda (list) hansı sahələrə görə süzülə biləcəyini təyin edər. Burada category, "is_active" və "is_home" sahəleri qeyd olunmuşdur, yəni admin panelinde "Blog" modelindəki qeydlərin siyahısında bu sahələrə görə süzülə biləcəkdir. Yəni bu kodu əlavə etdikdən sonra admin panelində "Blog" modelindəki qeydlərin siyahısında category, "is_active" və "is_home" sahələrinə görə süzülə biləcəkdir.

#? 8) " admin.site.register(Blog, BlogAdmin) " - Burda neylədik? Bu kod, Django-nun admin panelində "Blog" modelini "BlogAdmin" adlı özəlləşdirilmiş bir siniflə qeydiyyatdan keçirmək üçün istifadə olunur. "admin.site.register(Blog, BlogAdmin)" ifadəsi, "Blog" modelini admin panelində görünən və idarə olunan bir model halına gətirir və bu modeli "BlogAdmin" adlı siniflə özəlləşdirir. Yəni bu kodu əlavə etdikdən sonra admin panelinde "Blog" modeli görsənəcəkdir və bu modeli "BlogAdmin" adlı siniflə özəlləşdirilmiş şəkildə idarə edə biləcəyik.

#? 9) " admin.site.register(Category) " - Burda neylədik? Bu kod, Django-nun admin panelində "Category" modelini qeydiyyatdan keçirmək üçün istifadə olunur. "admin.site.register(Category)" ifadəsi, "Category" modelini admin panelində görünən və idarə olunan bir model halına gətirir. Yəni bu kodu əlavə etdikdən sonra admin panelinde "Category" modeli görsənəcəkdir və bu modeli idarə edə biləcəyik.

#! "admin.py" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 2) "views.py" adlı faylın içində aşağıdakı kodları yazırıq.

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
#     context = {
#         "blogs": Blog.objects.filter(is_active=True, category__slug=slug),
#         "categories": Category.objects.all()
#     }
#     return render(request, "templates_myapp/blog.html", context)  

#? 1) " from django.http.response import HttpResponse " - Burda neylədik? Bu kod, Django-nun "HTTP" cavablarını (HTTP responses) idarə etmək üçün istifadə olunan "HttpResponse" sinifini import edir. "HttpResponse" sinifi, bir "HTTP" cavabı yaratmaq və göndərmək üçün istifadə olunur. Bu sinifi import edərək, Django tətbiqinizdə "HTTP" cavabları yaratmaq və göndərmək üçün bu sinifi istifadə edə bilərsiniz. Yəni, bu kodu əlavə etdikdən sonra Django tətbiqinizdə "HTTP" cavabları yaratmaq və göndərmək üçün "HttpResponse" sinifini istifadə edə biləcəksiniz.

#? 2) " from django.shortcuts import render " - Burda neylədik? Bu kod, Django-nun şablonları (templates) "render" etmək üçün istifadə olunan "render" funksiyasını import edir. "render" funksiyası, bir "HTTP" cavabı yaratmaq və göndərmək üçün istifadə olunur və çox vaxt bir şablonu (template) "render" etmək üçün istifadə edilir. Bu funksiyanı import edərək, Django tətbiqinizdə şablonları "render" etmək və "HTTP" cavabları (responses) yaratmaq üçün ondan istifadə edə bilərsiniz. Yəni, bu kodu əlavə etdikdən sonra Django tətbiqinizdə şablonları "render" etmək və "HTTP" cavabları formalaşdırmaq üçün "render" funksiyasından istifadə edə biləcəksiniz.

#? 3) " from myapp.models import Blog " - Burda neylədik? Bu kod, "myapp" adlı Django tətbiqinizin "models.py" adlı faylında yaradılmış olan "Blog" modelini import edir. "Blog" modeli, Django-nun "models" sistemində yaradılmış bir sinifdir və bu sinif, verilənlər bazasında bir cədvəl (table) kimi təmsil olunur. Bu modeli import edərək, Django tətbiqinizdə "Blog" modelini istifadə edə bilərsiniz. Yəni, bu kodu əlavə etdikdən sonra Django tətbiqinizdə "Blog" modelini istifadə edərək verilənlər bazasından məlumatları əldə edə və ya yeni məlumatlar əlavə edə biləcəksiniz.

#? 4) " from myapp.models import Category " - Burda neylədik? Bu kod, "myapp" adlı Django tətbiqinizin "models.py" adlı faylında yaradılmış olan "Category" modelini import edir. "Category" modeli, Django-nun "models" sistemində yaradılmış bir sinifdir və bu sinif, verilənlər bazasında bir cədvəl (table) kimi təmsil olunur. Bu modeli import edərək, Django tətbiqinizdə "Category" modelini istifadə edə bilərsiniz. Yəni, bu kodu əlavə etdikdən sonra Django tətbiqinizdə "Category" modelini istifadə edərək verilənlər bazasından məlumatları əldə edə və ya yeni məlumatlar əlavə edə biləcəksiniz.

#? 5) " def index(request): " - Burda neylədik? Bu kod, Python dilində bir funksiya (function) tanımlar. Bu funksiya, Django tətbiqinizdə bir görünüm (view) funksiyası olaraq istifadə ediləcəkdir. "def" açar sözü, bir funksiyanı təyin etmək (yaratmaq) üçün istifadə olunur. index isə bu funksiyanın adıdır və çox vaxt ana səhifə və ya başlanğıc səhifəsi üçün istifadə edilir. (request) hissəsi isə bu funksiyanın bir parametr qəbul etdiyini göstərir və bu parametr Django-nun HTTP sorğusunu (request) təmsil edir. Yəni, bu kodu əlavə etdikdən sonra index adlı bir funksiya təyin olunmuş olacaq və bu funksiya Django tətbiqinizdə bir view (görünüş) funksiyası kimi istifadə ediləcəkdir.

#? 6) " context = {"blogs": Blog.objects.filter(is_active=True, is_home=True), " - Burda neylədik? Bu kod, Python dilində bir dəyişən (variable) olan "context" adlı bir lüğət (dictionary) yaradır. Bu lüğət, "blogs" adlı bir açar (key) və ona aid olan bir dəyər (value) ehtiva edir. Bu dəyər, "Blog" modelinin "objects" menecerindən istifadə edilərək əldə edilmiş bir queryset-dir. "filter(is_active=True, is_home=True)" metodu, "Blog" modelindəki qeydləri filtreləyir və yalnız "is_active" sahəsi True olan və "is_home" sahəsi True olan qeydləri qaytarır. Yəni, bu kodu əlavə etdikdən sonra "context" adlı bir dəyişən yaranacaq və bu dəyişən içərisində "blogs" adlı açara aid olan dəyər, "Blog" modelindəki yalnız aktiv olan və ana səhifədə göstəriləcək qeydləri saxlayan bir queryset olacaqdır.

#? 7) " "categories": Category.objects.all() } " - Burda neylədik? Bu kod, Python dilində bir lüğət (dictionary) olan "context" adlı bir dəyişənin içərisində "categories" adlı bir açar (key) və ona aid olan bir dəyər (value) ehtiva edir. Bu dəyər, "Category" modelindeki bütün qeydləri əldə etmək üçün istifadə olunan "objects.all()" metodunun nəticəsidir. "Category.objects.all()" kodu, "Category" modelindeki bütün qeydləri seçer ve bu qeydləri ehtiva edən bir queryset döndürür. Yəni, bu kodu əlavə etdikdən sonra "context" adlı bir dəyişən yaranacaq və bu dəyişən içərisində "categories" adlı açara aid olan dəyər, "Category" modelindeki bütün qeydləri ehtiva edən bir queryset olacaqdır.

#? 8) " return render(request, "templates_myapp/index.html", context) " - Burda neylədik? Bu kod, Django-nun "render" funksiyasını istifadə edərək bir HTTP cavabı (response) yaratır və göndərir. "render" funksiyası üç parametr qəbul edir: request - Bu parametr, Django-nun HTTP sorğusunu (request) təmsil edir. "templates_myapp/index.html" - Bu parametr, "render" ediləcək şablonun (template) yolunu göstərir. Bu nümunədə, "templates_myapp" adlı bir qovluğun içərisindəki "index.html" adlı bir şablon "render" ediləcəkdir. context - Bu parametr, "render" ediləcək şablona göndəriləcək məlumatları ehtiva edən bir lüğətdir (dictionary). Bu nümunədə, "context" adlı bir dəyişən içərisində "index" məlumatlarını saxlayan bir lüğət var və bu lüğət "render" ediləcək şablona göndəriləcəkdir. Yəni, bu kodu əlavə etdikdən sonra "index" funksiyası çağırıldığında, "templates_myapp/index.html" adlı şablon "render" ediləcək və bu şablona "context" adlı lüğətdəki "index" məlumatları göndəriləcəkdir. Nəticə olaraq, istifadəçiyə bu məlumatlarla doldurulmuş bir veb səhifəsi göstəriləcəkdir.

#? 9) " def blogs(request): " - Burda neylədik? Bu kod, Python dilində bir funksiya (function) tanımlar. Bu funksiya, Django tətbiqinizdə bir görünüm (view) funksiyası olaraq istifadə ediləcəkdir. "def" açar sözü, bir funksiyanı təyin etmək (yaratmaq) üçün istifadə olunur. blogs isə bu funksiyanın adıdır və çox vaxt ana səhifə və ya başlanğıc səhifəsi üçün istifadə edilir. (request) hissəsi isə bu funksiyanın bir parametr qəbul etdiyini göstərir və bu parametr Django-nun HTTP sorğusunu (request) təmsil edir. Yəni, bu kodu əlavə etdikdən sonra blogs adlı bir funksiya təyin olunmuş olacaq və bu funksiya Django tətbiqinizdə bir view (görünüş) funksiyası kimi istifadə ediləcəkdir.

#? 10) " context = {"blogs": Blog.objects.filter(is_active=True), " - Burda neylədik? Bu kod, Python dilində bir dəyişən (variable) olan "context" adlı bir lüğət (dictionary) yaradır. Bu lüğət, "blogs" adlı bir açar (key) və ona aid olan bir dəyər (value) ehtiva edir. Bu dəyər, "Blog" modelinin "objects" menecerindən istifadə edilərək əldə edilmiş bir queryset-dir. "filter(is_active=True)" metodu, "Blog" modelindəki qeydləri filtreləyir və yalnız "is_active" sahəsi True olan qeydləri qaytarır. Yəni, bu kodu əlavə etdikdən sonra "context" adlı bir dəyişən yaranacaq və bu dəyişən içərisində "blogs" adlı açara aid olan dəyər, "Blog" modelindəki yalnız aktiv olan qeydləri saxlayan bir queryset olacaqdır.

#? 11) " "categories": Category.objects.all() } " - Burda neylədik? Bu kod, Python dilində bir lüğət (dictionary) olan "context" adlı bir dəyişənin içərisində "categories" adlı bir açar (key) və ona aid olan bir dəyər (value) ehtiva edir. Bu dəyər, "Category" modelindeki bütün qeydləri əldə etmək üçün istifadə olunan "objects.all()" metodunun nəticəsidir. "Category.objects.all()" kodu, "Category" modelindeki bütün qeydləri seçer ve bu qeydləri ehtiva edən bir queryset döndürür. Yəni, bu kodu əlavə etdikdən sonra "context" adlı bir dəyişən yaranacaq və bu dəyişən içərisində "categories" adlı açara aid olan dəyər, "Category" modelindeki bütün qeydləri ehtiva edən bir queryset olacaqdır.    
    
#? 12) " return render(request, "templates_myapp/blog.html", context) " - Burda neylədik? Bu kod, Django-nun "render" funksiyasını istifadə edərək bir HTTP cavabı (response) yaratır və göndərir. "render" funksiyası üç parametr qəbul edir: request - Bu parametr, Django-nun HTTP sorğusunu (request) təmsil edir. "templates_myapp/blog.html" - Bu parametr, "render" ediləcək şablonun (template) yolunu göstərir. Bu nümunədə, "templates_myapp" adlı bir qovluğun içərisindəki "blog.html" adlı bir şablon "render" ediləcəkdir. context - Bu parametr, "render" ediləcək şablona göndəriləcək məlumatları ehtiva edən bir lüğətdir (dictionary). Bu nümunədə, "context" adlı bir dəyişən içərisində "blog" məlumatlarını saxlayan bir lüğət var və bu lüğət "render" ediləcək şablona göndəriləcəkdir. Yəni, bu kodu əlavə etdikdən sonra "blog" funksiyası çağırıldığında, "templates_myapp/blog.html" adlı şablon "render" ediləcək və bu şablona "context" adlı lüğətdəki "blog" məlumatları göndəriləcəkdir. Nəticə olaraq, istifadəçiyə bu məlumatlarla doldurulmuş bir veb səhifəsi göstəriləcəkdir.

#? 13) " def blog_details(request, slug): " - Burda neylədik? Bu kod, Python dilində bir funksiya (function) tanımlar. Bu funksiya, Django tətbiqinizdə bir görünüm (view) funksiyası olaraq istifadə ediləcəkdir. "def" açar sözü, bir funksiyanı təyin etmək (yaratmaq) üçün istifadə olunur. blog_details isə bu funksiyanın adıdır və çox vaxt bir blogun detalları səhifəsi üçün istifadə edilir. (request, slug) hissəsi isə bu funksiyanın iki parametr qəbul etdiyini göstərir: request - Bu parametr, Django-nun HTTP sorğusunu (request) təmsil edir. slug - Bu parametr, URL-də bir slug dəyərinin olacağını göstərir ve bu slug dəyəri "views.blog_details" görünüşüne "slug" adlı bir arqument olaraq ötürüləcəkdir. Yəni, bu kodu əlavə etdikdən sonra blog_details adlı bir funksiya təyin olunmuş olacaq və bu funksiya Django tətbiqinizdə bir view (görünüş) funksiyası kimi istifadə ediləcəkdir.

#? 14) " blog = Blog.objects.get(slug=slug) " - Burda neylədik? Bu kod, "Blog" modelinin "objects" menecerindən istifadə edilərək bir blogu əldə etmək üçün istifadə olunur. "get(slug=slug)" metodu, "Blog" modelindəki qeydləri süzgəcdən keçirir və "slug" sahəsi "slug" adlı arqumentə bərabər olan qeydi qaytarır. Bu o deməkdir ki, bu kodu əlavə etdikdən sonra "blog" adlı bir dəyişən yaranacaq və bu dəyişən içərisində "Blog" modelindəki "slug" sahəsi "slug" adlı arqumentə bərabər olan bir blogun məlumatları saxlanacaqdır. Yəni, bu kodu əlavə etdikdən sonra "blog_details" funksiyası çağırıldığında, URL-dəki slug dəyərinə uyğun olan bir blogun məlumatları "blog" adlı bir dəyişəndə saxlanacaqdır.

#? 15) " return render(request, "templates_myapp/blog-details.html", { "blog": blog })" - Burda neylədik? Bu kod, Django-nun "render" funksiyasını istifadə edərək bir HTTP cavabı (response) yaratır və göndərir. "render" funksiyası üç parametr qəbul edir: request - Bu parametr, Django-nun HTTP sorğusunu (request) təmsil edir. "templates_myapp/blog-details.html" - Bu parametr, "render" ediləcək şablonun (template) yolunu göstərir. Bu nümunədə, "templates_myapp" adlı bir qovluğun içərisindəki "blog-details.html" adlı bir şablon "render" ediləcəkdir. { "blog": blog } - Bu parametr, "render" ediləcək şablona göndəriləcək məlumatları ehtiva edən bir lüğətdir (dictionary). Bu nümunədə, bir lüğət yaradılır və bu lüğətdə "blog" adlı açara aid olan dəyər, əvvəlki kodda əldə edilmiş olan "blog" adlı dəyişəndir. Yəni, bu kodu əlavə etdikdən sonra "blog_details" funksiyası çağırıldığında, "templates_myapp/blog-details.html" adlı şablon "render" ediləcək və bu şablona { "blog": blog } adlı lüğətdəki məlumatlar göndəriləcəkdir. Nəticə olaraq, istifadəçiyə bu məlumatlarla doldurulmuş bir veb səhifəsi göstəriləcəkdir.

#? 16) " def blogs_by_category(request, slug): " - Burda neylədik? Bu kod, Python dilində bir funksiya (function) tanımlar. Bu funksiya, Django tətbiqinizdə bir görünüm (view) funksiyası olaraq istifadə ediləcəkdir. "def" açar sözü, bir funksiyanı təyin etmək (yaratmaq) üçün istifadə olunur. blogs_by_category isə bu funksiyanın adıdır ve çox vaxt bir kateqoriyaya aid blogların siyahısını göstərmək üçün istifadə edilir. (request, slug) hissəsi isə bu funksiyanın iki parametr qəbul etdiyini göstərir: request - Bu parametr, Django-nun HTTP sorğusunu (request) təmsil edir. slug - Bu parametr, URL-də bir slug dəyərinin olacağını göstərir ve bu slug dəyəri "views.blogs_by_category" görünüşüne "slug" adlı bir arqument olaraq ötürüləcəkdir. Yəni, bu kodu əlavə etdikdən sonra blogs_by_category adlı bir funksiya təyin olunmuş olacaq və bu funksiya Django tətbiqinizdə bir view (görünüş) funksiyası kimi istifadə ediləcəkdir.

#? 17) " context = {"blogs": Blog.objects.filter(is_active=True, category__slug=slug), " - Burda neylədik? Bu kod, Python dilində bir dəyişən (variable) olan "context" adlı bir lüğət (dictionary) yaradır. Bu lüğət, "blogs" adlı bir açar (key) və ona aid olan bir dəyər (value) ehtiva edir. Bu dəyər, "Blog" modelinin "objects" menecerindən istifadə edilərək əldə edilmiş bir "queryset"dir. "filter(is_active=True, category__slug=slug)" metodu, "Blog" modelindəki qeydləri filtrləyir və yalnız "is_active" sahəsi True olan və "category" sahəsinin "slug" alt sahəsi "slug" adlı arqumentə bərabər olan qeydləri qaytarır. Yəni, bu kodu əlavə etdikdən sonra "context" adlı bir dəyişən yaranacaq və bu dəyişən içərisində "blogs" adlı açara aid olan dəyər, "Blog" modelindəki yalnız aktiv olan və müəyyən bir kateqoriyaya aid olan qeydləri saxlayan bir "queryset" olacaqdır. 

#? 18) " "categories": Category.objects.all() } " - Burda neylədik? Bu kod, Python dilində bir lüğət (dictionary) olan "context" adlı bir dəyişənin içərisində "categories" adlı bir açar (key) və ona aid olan bir dəyər (value) ehtiva edir. Bu dəyər, "Category" modelindeki bütün qeydləri əldə etmək üçün istifadə olunan "objects.all()" metodunun nəticəsidir. "Category.objects.all()" kodu, "Category" modelindeki bütün qeydləri seçer ve bu qeydləri ehtiva edən bir queryset döndürür. Yəni, bu kodu əlavə etdikdən sonra "context" adlı bir dəyişən yaranacaq və bu dəyişən içərisində "categories" adlı açara aid olan dəyər, "Category" modelindeki bütün qeydləri ehtiva edən bir queryset olacaqdır.

#? 19) " return render(request, "templates_myapp/blog.html", context) " - Burda neylədik? Bu kod, Django-nun "render" funksiyasını istifadə edərək bir HTTP cavabı (response) yaratır və göndərir. "render" funksiyası üç parametr qəbul edir: request - Bu parametr, Django-nun HTTP sorğusunu (request) təmsil edir. "templates_myapp/blog.html" - Bu parametr, "render" ediləcək şablonun (template) yolunu göstərir. Bu nümunədə, "templates_myapp" adlı bir qovluğun içərisindəki "blog.html" adlı bir şablon "render" ediləcəkdir. context - Bu parametr, "render" ediləcək şablona göndəriləcək məlumatları ehtiva edən bir lüğətdir (dictionary). Bu nümunədə, "context" adlı bir dəyişən içərisində "blog" məlumatlarını saxlayan bir lüğət var və bu lüğət "render" ediləcək şablona göndəriləcəkdir. Yəni, bu kodu əlavə etdikdən sonra "blog" funksiyası çağırıldığında, "templates_myapp/blog.html" adlı şablon "render" ediləcək və bu şablona "context" adlı lüğətdəki "blog" məlumatları göndəriləcəkdir. Nəticə olaraq, istifadəçiyə bu məlumatlarla doldurulmuş bir veb səhifəsi göstəriləcəkdir.

#! "views.py" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 3) "blog.html" adlı faylın içində aşağıdakı kodları yazırıq.

#                 {% if blogs|length > 0 %}

#                 {% for blog in blogs %}
#                     {% if blog.is_active %}
#                        {% include 'templates_myapp/partials/_blog.html' %}
#                     {% endif %}
#                 {% endfor %}

#             {% else %}

#             <div class="alert alert-warning">
#                 Bu kateqoriyada blog tapılmadı.
#             </div>
#             {% endif %}

#? 1) " {% if blogs|length > 0 %} " - Burda neylədik? Bu kod, Django-nun şablon dilində (template language) bir şərt (condition) ifadəsi başlatır. "if" teqi, bir şərti yoxlamaq ve bu şərt doğru (true) olduqda müəyyən bir kod bloğunu işlətmək üçün istifadə olunur. "blogs|length > 0" hissəsi, "blogs" adlı bir dəyişənin uzunluğunu (length) yoxlayır ve bu uzunluğun sıfırdan büyük olub olmadığını kontrol eder. Yani, bu kodu əlavə etdikdən sonra veb-səhifənizdə "blogs" adlı dəyişənin uzunluğu sıfırdan büyük olduğunda aşağıdakı kod bloğu işlədiləcəkdir.

#? 2) " {% for blog in blogs %} " - Burda neylədik? Bu kod, Django-nun şablon dilində (template language) bir döngü (loop) başlatır. "for" teqi, bir siyahı (list) və ya digər təkrarlana bilən (iterable) obyekt üzərində döngü qurmaq üçün istifadə olunur. "blog in blogs" hissəsi, "blogs" adlı bir siyahının içərisindəki hər bir elementi "blog" adlı bir dəyişənə təyin edir və döngünün hər iterasiyasında bu dəyişənə yeni bir element təyin edilir. Yəni, bu kodu əlavə etdikdən sonra veb-səhifənizdə "blogs" adlı siyahının içərisindəki hər bir element üçün döngü qurulacaq və hər iterasiyada "blog" adlı dəyişənə yeni bir element təyin ediləcəkdir.

#? 3) " {% if blog.is_active %} " - Burda neylədik? Bu kod, Django-nun şablon dilində (template language) bir şərt (condition) ifadəsi başlatır. "if" teqi, bir şərti yoxlamaq və bu şərt doğru (true) olduqda müəyyən bir kod bloğunu işlətmək üçün istifadə olunur. "blog.is_active" hissesi, "blog" adlı bir dəyişənin "is_active" adlı bir atributunu yoxlayır. Bu şərt, "blog"un aktiv olduğunu ("is_active") yoxlayır. Yəni, bu kodu əlavə etdikdən sonra veb-səhifənizdə hər bir "blog" elementi üçün bu şərt yoxlanacak ve yalnız bu şərt doğru olduğunda aşağıdaki kod bloğu işlədiləcəkdir.

#? 4) " {% include 'templates_myapp/partials/_blog.html' %} " - Burda neylədik? Bu kod, Django-nun şablon dilində (template language) bir şablonu (template) daxil etmək (include) üçün istifadə olunur. "include" teqi, başqa bir şablonu cari şablona daxil etmək üçün istifadə edilir. "templates_myapp/partials/_blog.html" hissesi, daxil ediləcək şablonun yolunu göstərir. Bu nümunədə, "templates_myapp" adlı bir qovluğun içərisindəki "partials" adlı bir alt qovluğun içərisindəki "_blog.html" adlı bir şablon daxil ediləcəkdir. Yəni, bu kodu əlavə etdikdən sonra veb-səhifənizdə "templates_myapp/partials/_blog.html" adlı şablonun məzmunu cari şablona daxil ediləcəkdir. Bu, kodunuzu daha modular və təkrar istifadə edilə bilən hala gətirir.

#? 5) " {% endif %} " - Burda neylədik? Bu kod, Django-nun şablon dilində (template language) bir şərt (condition) ifadəsinin sonunu təyin edir. "endif" teqi, bir "if" şərtinin bitdiyini göstərir. Yəni, bu kodu əlavə etdikdən sonra veb-səhifənizdəki "if" şərti burada sona çatır və bundan sonra gələn kod bloğu artıq bu şərtin içərisində olmayacaqdır.

#? 6) " {% endfor %} " - Burda neylədik? Bu kod, Django-nun şablon dilində (template language) bir döngü (loop) ifadəsinin sonunu təyin edir. "endfor" teqi, bir "for" döngüsünün bitdiyini göstərir. Yəni, bu kodu əlavə etdikdən sonra veb-səhifənizdəki "for" döngüsü burada sona çatır və bundan sonra gələn kod bloğu artıq bu döngünün içərisində olmayacaqdır.

#? 7) " {% else %} " - Burda neylədik? Bu kod, Django-nun şablon dilində (template language) bir şərt (condition) ifadəsində "else" hissəsini təyin edir. "else" teqi, bir "if" şərtinin doğru olmadığı (false) zaman işlədiləcək kod bloğunu göstərir. Yəni, bu kodu əlavə etdikdən sonra veb-səhifənizdəki "if" şərti doğru olmadığında, "else" teqindən sonra gələn kod bloğu işlədiləcəkdir.

#? 8) " <div class="alert alert-warning"> Bu kateqoriyada blog tapılmadı. </div> " - Burda neylədik? Bu kod, HTML dilində bir div elementini təyin edir. Bu div elementi, Bootstrap CSS framework'ünün "alert" və "alert-warning" siniflərini istifadə edərək bir xəbərdarlıq (warning) mesajı göstərmək üçün istifadə olunur. İçərisindəki mətn "Bu kateqoriyada blog tapılmadı." mesajını göstərir. Yəni, bu kodu əlavə etdikdən sonra veb-səhifənizdə bu div elementi görünəcək və içərisində "Bu kateqoriyada blog tapılmadı." mesajını göstərəcəkdir.

#? 9) " {% endif %} " - Burda neylədik? Bu kod, Django-nun şablon dilində (template language) bir şərt (condition) ifadəsinin sonunu təyin edir. "endif" teqi, bir "if" şərtinin bitdiyini göstərir. Yəni, bu kodu əlavə etdikdən sonra veb-səhifənizdəki "if" şərti burada sona çatır və bundan sonra gələn kod bloğu artıq bu şərtin içərisində olmayacaqdır.

#! "blog.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#? 4) "_blog.html" adlı faylın içində aşağıdakı kodları yazırıq.

# <div class="card mb-3">
#     <div class="row">
#         <div class="col-md-3">
#             <img src="{{ blog.image.url }}" alt="{{ blog.title }}" class="img-fluid">
#         </div>
#         <div class="col-md-9">
#             <div class="card-body">
#                 <a href="{% url 'blog details' blog.slug %}">
#                 {{ blog.title }}
#                 </a>
#                 <p class="card-text">{{blog.description|safe}}</p>
#             </div>
#         </div>
#     </div>
# </div>

#? 1) " {% load static %} " - Burda neylədik? Bu kod, Django-nun statik fayllarını (static files) idarə etmək üçün istifadə olunan "static" adlı bir template tag kitabxanasını yükləyir. Bu, şablonunuzda statik faylları (məsələn, CSS, JavaScript, şəkillər) istifadə etmək üçün lazım olan bir addımdır.

#? 2) " <div class="card mb-3"> " - Burda neylədik? Bu kod, HTML-də bir kart (card) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card mb-3"" hissəsi isə bu bölmənin "bootstrap"un "card" sinifinə və "mb-3" sinfinə aid olduğunu göstərir. card sinfi bir kart komponenti yaratmaq üçün istifadə olunur və daxilindəki elementləri xüsusi bir stil (üslub) ilə göstərir. "mb-3" sinfi isə bu blokun (bölmənin) alt hissəsinə 3 vahidlik boşluq (margin-bottom) əlavə edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdə xüsusi stilə malik bir kart görünəcək və bu kartın altında 3 vahidlik boşluq buraxılacaqdır.

#? 3) " <div class="row"> " - Burda neylədik? Bu kod, HTML-də bir sıra (row) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="row"" hissəsi isə bu bölmənin "bootstrap"un "row" sinifinə aid olduğunu göstərir. "row" sinifi, içərisindəki sütunların (columns) düzgün hizalanmasını təmin edər. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdəki sütunlar düzgün hizalanmış olacaqdır.

#? 4) " <div class="col-md-3"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-3"" hissəsi isə bu bölmənin "bootstrap"un "col-md-3" sinifinə aid olduğunu göstərir. "col-md-3" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 3 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 3 sütun olacaq şəkildə hizalanacaqdır.

#? 5) " <img src="{{ blog.image.url }}" alt="{{ blog.title }}" class="img-fluid"> " - Burda neylədik? Bu kod, HTML-də bir şəkil (image) elementi yaratmaq üçün istifadə olunur. "img" teqi bir şəkil elementi yaratmaq üçün istifadə olunur. src atributu göstəriləcək şəklin URL-ni müəyyən edir və burada {{ blog.image.url }} ifadəsi Django-nun template (şablon) dilində "blog" obyektinin "image" sahəsinin (field) URL-ni ifadə edir. alt atributu şəkil yüklənmədikdə və ya əlçatan olmadıqda göstəriləcək alternativ mətni müəyyən edir və burada {{ blog.title }} ifadəsi "blog" obyektinin "title" sahəsini təmsil edir. class="img-fluid" hissəsi isə bu şəklin Bootstrap-ın "img-fluid" klasına aid olduğunu göstərir, bu da şəklin responsiv (həssas) olmasını təmin edir və ekran ölçüsünə görə avtomatik olaraq miqyaslanmasını (uyğunlaşmasını) təmin edir. 

#? 5) " </div> " - Burda neylədik? "class"ı "col-md-3" olan "div" elementini bağladıq.

#? 6) " <div class="col-md-9"> " - Burda neylədik? Bu kod, HTML-də bir sütun (column) elementi yaratmaq üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="col-md-9"" hissəsi isə bu bölmənin "bootstrap"un "col-md-9" sinifinə aid olduğunu göstərir. "col-md-9" sinifi, bu bölmənin genişliyinin 12 sütunlu bir grid sistemində orta boy ekranlarda (medium devices) 9 sütun genişliyində olduğunu göstərir. Yani bu kodu əlavə etdikdən sonra veb səhifənizdəki bu bölmə orta boy ekranlarda genişliyi 9 sütun olacaq şəkildə hizalanacaqdır.

#? 7) " <div class="card-body"> " - Burda neylədik? Bu kod, HTML-də bir kartın (card) içərisindəki məzmunu (content) yerləşdirmək üçün istifadə olunur. "div" elementi, bir bölmə (section) yaratmaq üçün istifadə olunur. "class="card-body"" hissəsi isə bu bölmənin "bootstrap"un "card-body" sinifinə aid olduğunu göstərir. "card-body" sinifi, bir kartın içərisindəki məzmunu xüsusi bir stil (üslub) ilə göstərir və kartın əsas hissəsini təşkil edir. Yəni, biz bu kodu əlavə etdikdən sonra veb-səhifənizdəki bu bölmə kartın içərisindəki məzmunu xüsusi bir stil ilə göstərəcəkdir.

#? 8) " <a href="{% url 'blog details' blog.slug %}">{{ blog.title }}</a> " - Burda neylədik? Bu kod, HTML-də bir keçid (link) elementi yaratmaq üçün istifadə olunur. "a" teqi bir keçid elementi yaratmaq üçün istifadə edilir. href atributu, keçidin yönləndiriləcəyi URL-i təyin edir və burada {% url 'blog details' blog.slug %} ifadəsindən istifadə edilərək, Django-nun URL yönləndirmə sistemi vasitəsilə "blog details" adlı URL nümunəsinə (pattern) blog.slug arqumenti ötürülməklə yaradılan URL qeyd olunmuşdur. {{ blog.title }} isə bu keçidin görünən mətnini müəyyən edir və burada blog.title dəyişənindəki başlıq (title) göstərilir. Yəni bu kodu əlavə etdikdən sonra veb səhifənizdə {{ blog.title }} dəyişənindəki başlığı göstərən bir keçid (link) olacaq və bu keçidə kliklədikdə {% url 'blog details' blog.slug %} ifadəsi ilə yaradılan URL-ə yönləndiriləcəksiniz. Bu URL "blog details" adlı URL nümunəsinə blog.slug parametri ilə ötürülən dəyərə əsasən formalaşacaq və bu da adətən bir bloqun ətraflı (detal) səhifəsinə yönləndirəcəkdir.

#? 9) " <p class="card-text">{{blog.description|safe}}</p> " - Burda neylədik? Bu kod, HTML-də bir paraqraf (paragraph) elementi yaratmaq üçün istifadə olunur. "p" teqi bir paraqraf elementi yaratmaq üçün istifadə edilir. class="card-text" hissəsi isə bu paraqrafın Bootstrap-ın "card-text" klasına aid olduğunu göstərir, bu da paraqrafın kart içərisindəki məzmunu xüsusi bir stil ilə göstərməsini təmin edir. {{blog.description|safe}} ise bu paraqrafın içərisində göstəriləcək mətnin "blog" adlı bir dəyişənin "description" sahəsindən alınacağını və |safe filteri vasitəsilə HTML məzmununun təhlükəsiz olduğunu bildirir. Yəni bu kodu əlavə etdikdən sonra, veb səhifənizdəki {{ blog.description|safe }} dəyişənindəki mətn HTML məzmunu olaraq təhlükəsiz qəbul edilərək render olunacaq (göstəriləcək) və bu paraqraf kart daxilindəki məzmunu xüsusi bir stil ilə nümayiş etdirəcəkdir.

#? 10) " </div> " - Burda neylədik? "class"ı "card-body" olan "div" elementini bağladıq.

#? 11) " </div> " - Burda neylədik? "class"ı "col-md-9" olan "div" elementini bağladıq.

#? 12) " </div> " - Burda neylədik? "class"ı "row" olan "div" elementini bağladıq.

#? 13) " </div> " - Burda neylədik? "class"ı "card mb-3" olan "div" elementini bağladıq.

#! "_blog.html" adlı faylın içərisindəki kodların açılışın yazdıqda xəta verib işləmədiyinə görə bura əlavə etdim.


#^ 82) Bunları yazdıqdan sonra "admin" panelinə daxil olaq. Bunun üçün terminalda aşağıdakı əmri yazırıq:
#* http://127.0.0.1:8000/admin/
#^ Belə yazdıqdan sonra "Enter" düyməsinə kliklədikdə, "admin" panelinə daxil olacayıq və burada biz "Blog" və "Category" modellərinin görsənəcəyini görəcəyik. 
#^ 83) "Blog" modelinin üzərinə kliklədikdə, "Jquery Kursu", "JavaScript Kursu", "Python Kursu", "Tam Veb Proqramlaşdırma Kursu - Telimi" kimi qeydlərin olduğunu bilirik və sağ tərəfdə "FILTER" bölməsi olmuş olacaq. "FILTER" bölməsində "Show counts", "⬇️ By category", "All", "Proqramlaşdırma", "Veb Proqramlaşdırma", "Mobil Proqramlaşdırma", "⬇️ By is active", "All", "Yes", "No", "⬇️ By is home", "All", "Yes", "No" kimi seçimlər olacaq. 
#^ 84) "Proqramlaşdırma" seçimini kliklədikdə, yalnız "Proqramlaşdırma" kateqoriyasına aid olan qeydlərin görsənəcəyini görəcəyik. Yəni "Jquery kursu" görünəcək. "Veb Proqramlaşdırma" seçimini kliklədikdə, yalnız "Veb Proqramlaşdırma" kateqoriyasına aid olan qeydlərin görsənəcəyini görəcəyik. Yəni "JavaScript kursu" və "Tam Veb Proqramlaşdırma Kursu - Telimi" kursu görünəcək. "Mobil Proqramlaşdırma" seçimini kliklədikdə, yalnız "Mobil Proqramlaşdırma" kateqoriyasına aid olan qeydlərin görsənəcəyini görəcəyik. Yəni "Python kursu" görünəcək.
#^ 85) "⬇️ By is active"in altındakı "All" seçimi seçdikdə bütün kurslar görünəcəkdir. Yəni "Jquery kursu", "JavaScript kursu", "Python kursu" və "Tam Veb Proqramlaşdırma Kursu - Telimi" görsənəcəkdir. "Yes" seçimini kliklədikdə, yalnız "is_active" sahəsi "True" olan qeydlərin görsənəcəyini görəcəyik. Yəni "Jquery kursu", "JavaScript kursu" və "Python kursu", görsənəcəyini görəcəyik. "Tam Veb Proqramlaşdırma Kursu - Telimi" o zaman görünməyəcək. Çünki onun "is_active" hissəsi seçili deyil. Daha sonra "No" seçimini kliklədikdə, yalnız "is_active" sahəsi "False" olan qeydlərin görsənəcəyini görəcəyik. Yəni "Tam Veb Proqramlaşdırma Kursu - Telimi" görsənəcəkdir. "Jquery kursu", "JavaScript kursu" və "Python kursu" o zaman görünməyəcək. Çünki onların "is_active" hissəsi seçilidir.
#^ 86) "⬇️ By is home"in altındakı "All" seçimi seçdikdə bütün kurslar görünəcəkdir. Yəni "Jquery kursu", "JavaScript kursu", "Python kursu" və "Tam Veb Proqramlaşdırma Kursu - Telimi" görsənəcəkdir. "Yes" seçimini kliklədikdə, yalnız "is_home" sahəsi "True" olan qeydlərin görsənəcəyini görəcəyik. Yəni "JavaScript kursu" və "Tam Veb Proqramlaşdırma Kursu - Telimi", görsənəcəyini görəcəyik. "Jquery kursu" və "Python kursu" o zaman görünməyəcək. Çünki onların "is_home" hissəsi seçili deyil. Daha sonra "No" seçimini kliklədikdə, yalnız "is_home" sahəsi "False" olan qeydlərin görsənəcəyini görəcəyik. Yəni "Jquery kursu" və "Python kursu" görsənəcəkdir. "JavaScript kursu" və "Tam Veb Proqramlaşdırma Kursu - Telimi" o zaman görünməyəcək. Çünki onların "is_home" hissəsi seçilidir.

#^ 87) Son olaraq "Jquery kursu"nun üzərinə kliklədikdə, "Category" sahəsində "Proqramlaşdırma", "Veb Proqramlaşdırma", "Mobil Proqramlaşdırma" kimi kateqoriyaların olduğunu görürük və biz "Jquery kursu"nun "Proqramlaşdırma" kateqoriyasına aid etmişdik. İndi isə onu "Veb Proqramlaşdırma" kateqoriyasına aid edək ki, "Proqramlaşdırma"ya klik etdikdə orda heç bir "card" yəni "kurs" məlumatı olmasın və biz yaratdığımız "Bu kateqoriyada blog tapılmadı." mesajını görək. Onun üçün "Jquery kursu"nun üzərinə klikləyirik və "Category" sahəsində "Proqramlaşdırma", "Veb Proqramlaşdırma", "Mobil Proqramlaşdırma" kimi kateqoriyaların olduğunu görürük. Bu o deməkdir ki, "Blog" modelinin "category" sahəsi düzgün bir şəkildə doldurulmuşdur və bu sahədə "Proqramlaşdırma", "Veb Proqramlaşdırma", "Mobil Proqramlaşdırma" kimi kateqoriyalar görsənir. Yəni, "Blog" modelinin "category" sahəsi düzgün bir şəkildə doldurulmuşdur və bu sahədə "Proqramlaşdırma", "Veb Proqramlaşdırma", "Mobil Proqramlaşdırma" kimi kateqoriyalar görsənir. "Jquery Kursu"nun "Category" sahəsində "Proqramlaşdırma" kateqoriyasının seçilmiş olduğunu görürük və biz o sahəyə klik edirik açılan siyahı üzərindən "Veb Proqramlaşdırma" kateqoriasını seçirik. Daha sonra "Save" düyməsinə klikləyirik və bu qeydi yaddaşa veririk. Yəni "Jquery kursu"nu "Proqramlaşdırma" kateqoriyasından "Veb Proqramlaşdırma" kateqoriyasına aid edirik. Bunu etdikdən sonra "Jquery kursu"nun "Category" sahəsində "Veb Proqramlaşdırma" kateqoriasının seçilmiş olduğunu görürük. İndi isə "Proqramlaşdırma" kateqoriyasına klik edirik və orada heç bir "card" yəni "kurs" məlumatı olmadığını görürük və biz yaratdığımız "Bu kateqoriyada blog tapılmadı." mesajını görürük. Bu o deməkdir ki, "Jquery kursu"nu "Proqramlaşdırma" kateqoriyasından "Veb Proqramlaşdırma" kateqoriasına aid etdikdən sonra, "Proqramlaşdırma" kateqoriyasına aid olan heç bir kurs qalmamışdır və bu səbəbdən "Bu kateqoriyada blog tapılmadı." mesajı görünür.


#* Bu dərsimizdə isə biz "Kateqoriyaya görə blog filtrləmə" etdik. Yəni kursları "Proqramlaşdırma", "Veb Proqramlaşdırma", "Mobil Proqramlaşdırma" kimi kateqoriyalara ayırdıq və istifadəçilər bu kateqoriyalara kliklədikdə yalnız o kateqoriyaya aid olan kursların görünməsini təmin etdik. Əgər o kateqoriyada heç bir kurs yoxdursa, biz "Bu kateqoriyada blog tapılmadı." mesajını göstərdik. Yəni "Proqramlaşdırma" kateqoriyasına klik etdikdə "Bu kateqoriyada blog tapılmadı." mesajını göstərdik. Çünki o kateqoriyada heç bir kurs qalmamışdı. "Veb Proqramlaşdırma" kateqoriyasına klik etdikdə yalnız "Veb Proqramlaşdırma" kateqoriyasına aid olan kursların görünməsini təmin etdik. Yəni "JavaScript kursu" və "Jquery Kursu"nun görünməsini təmin etdik. "Mobil Proqramlaşdırma" kateqoriyasına klik etdikdə yalnız "Mobil Proqramlaşdırma" kateqoriyasına aid olan kursların görünməsini təmin etdik. Yəni "Python kursu"nun görünməsini təmin etdik. "Tam Veb Proqramlaşdırma Kursu - Telimi" kursu "is_active" sahəsi "False" olduğu üçün "Veb Proqramlaşdırma" kateqoriyasına aid olsa da səhifədə görünməyəcəkdir.