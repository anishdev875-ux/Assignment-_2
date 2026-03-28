from django.shortcuts import render

# Generic view function
def render_page(request, template_name):
    return render(request, template_name)


# Individual views (clean mapping)
def resume(request):
    return render_page(request, 'resume.html')

def image_gallery(request):
    return render_page(request, 'image_gallery.html')

def student_report(request):
    return render_page(request, 'student_report.html')

def weekly_schedule(request):
    return render_page(request, 'weely_schedule.html')

def favorite_movies(request):
    return render_page(request, 'favorite_movies.html')

def hobbies(request):
    return render_page(request, 'hobbies.html')

def css_styling(request):
    return render_page(request, 'css_styling.html')

def styled_table(request):
    return render_page(request, 'styled_table.html')

def hover_effect(request):
    return render_page(request, 'hover_effect.html')

def div_layout(request):
    return render_page(request, 'div_layout.html')