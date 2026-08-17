from django.http import HttpResponse


def home(request):
    return HttpResponse("""
        <h1>JIIT Web Portal</h1>
        <h2>Welcome to JIIT Web Portal</h2>
        <p>Student and Subject Management System</p>
        <p>Developed using Django</p>
    """)